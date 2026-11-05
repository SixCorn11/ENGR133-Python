"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    This program implements logistic regression to classify traffic
    signs using gradient descent and evaluates the model.

Assignment Information:
    Assignment:     9.1.2 tp3 Team 2
    Team ID:        SC1 - 01
    Author:         Kevin Purnomo, kpurnomo@purdue.edu
    Date:           11/2/2026

Contributors:
    Kevin Purnomo, kpurnomo@purdue.edu
    Ty Lazar, tlazar@purdue.edu
    Nathaniel Kuo, kuo149@purdue.edu
    Suhas Pendru, spendru@purdue.edu

    My contributor(s) helped me:
    [ ] understand the assignment expectations without
        telling me how they will approach it.
    [ ] understand different ways to think about a solution
        without helping me plan my solution.
    [ ] think through the meaning of a specific error or
        bug present in my code without looking at my code.
    Note that if you helped somebody else with their code, you
    have to list that person as a contributor here as well.

Academic Integrity Statement:
    I have not used source code obtained from any unauthorized
    source, either modified or unmodified; nor have I provided
    another student access to my code.  The project I am
    submitting is my own original work.
"""

import numpy as np
import pandas as pd


label_candidates = ["ClassId", "class_id", "label", "Label", "class", "Class", "target"]


def scale_features(df, feature_columns):
    # Standardize the given columns using the mean and standard deviation.
    for col in feature_columns:
        mean = df[col].mean()
        std = df[col].std()
        if std == 0:
            # If the column is constant, set all scaled values to zero.
            df[col] = 0.0
        else:
            df[col] = (df[col] - mean) / std


def load_dataset(file_path, feature_cols, label_col, shuffle=True, seed=42):
    # load csv and scale features
    df = pd.read_csv(file_path)
    scale_features(df, feature_cols)
    # separate x and y
    x = df[feature_cols].to_numpy(dtype=float)
    y = df[label_col].to_numpy(dtype=int)
    # shuffle
    if shuffle:
        np.random.seed(seed)
        indices = np.random.permutation(len(y))
        x = x[indices]
        y = y[indices]
    return x, y


def train_val_test_split(x, y, train_ratio=0.8, val_ratio=0.1, test_ratio=0.1):
    # split rows into train, val, and test
    if not np.isclose(train_ratio + val_ratio + test_ratio, 1.0):
        raise ValueError("Training, validation, and test ratios must sum to 1.0.")
    if len(x) != len(y):
        raise ValueError("X and y must have the same number of rows.")
    n = len(y)
    n_train = int(n * train_ratio)
    n_val = int(n * val_ratio)
    x_train, y_train = x[:n_train], y[:n_train]
    x_val, y_val = x[n_train:n_train + n_val], y[n_train:n_train + n_val]
    x_test, y_test = x[n_train + n_val:], y[n_train + n_val:]
    return x_train, y_train, x_val, y_val, x_test, y_test


def calculate_metrics(predicted_labels, true_labels):
    # return (accuracy, error rate).
    if len(predicted_labels) != len(true_labels):
        raise ValueError("Predicted and true label arrays must have equal lengths.")
    if len(true_labels) == 0:
        return 0.0, 0.0
    accuracy = np.sum(predicted_labels == true_labels) / len(true_labels)
    error = 1.0 - accuracy
    return float(accuracy), float(error)


def find_label_column(columns):
    # find a common label column name, or ask the user to type its name
    for candidate in label_candidates:
        if candidate in columns:
            return candidate
    print("\nCould not automatically identify the label column.")
    print("Available columns:")
    for column in columns:
        print(" ", column)
    while True:
        choice = input("Enter the exact name of the label column: ").strip()
        if choice in columns:
            return choice
        print("Column not found. Try again.")


def calculate_sigmoid(z):

    #apply sigmoid function
    z = np.clip(z, -10, 10)
    result = 1 / (1 + np.exp(-z))
    return result


def predict_proba(X, w, b):

    #calculate the predicted probabilities
    z = np.dot(X, w) + b
    probabilities = calculate_sigmoid(z)
    return probabilities


def predict_labels(X, w, b, threshold=0.5):

    #convert probabilities into predicted labels
    probabilities = predict_proba(X, w, b)
    predicted_labels = (probabilities >= threshold).astype(int)
    return predicted_labels


def compute_loss_and_grads(X, y, w, b):

    #calculate the number of examples
    m = len(y)

    #calculate predicted probabilities
    probabilities = predict_proba(X, w, b)

    #clip probabilities to avoid log of zero
    probabilities = np.clip(probabilities, 1e-10, 1 - 1e-10)

    #calculate binary cross-entropy loss
    loss = -np.mean(y * np.log(probabilities) + (1 - y) * np.log(1 - probabilities))

    #calculate gradients
    error = probabilities - y
    dw = (1 / m) * np.dot(X.T, error)
    db = (1 / m) * np.sum(error)
    return loss, dw, db


def train_logistic_regression(X_train, y_train, X_val, y_val, learning_rate, num_iterations):

    #initialize weights and bias
    n_features = X_train.shape[1]
    w = np.random.randn(n_features) * 0.01
    b = 0.0

    #initialize loss histories
    loss_history = []
    val_loss_history = []

    #initialize best validation parameters
    best_val_loss = float("inf")
    w_best = w.copy()
    b_best = b

    #train the model
    for i in range(num_iterations):

        #calculate training loss and gradients
        loss, dw, db = compute_loss_and_grads(X_train, y_train, w, b)

        #update weights and bias
        w = w - learning_rate * dw
        b = b - learning_rate * db

        loss_history.append(loss)

        #calculate validation loss
        val_loss, _, _ = compute_loss_and_grads(X_val, y_val, w, b)
        val_loss_history.append(val_loss)

        #save parameters with the lowest validation loss
        if val_loss < best_val_loss:
            best_val_loss = val_loss
            w_best = w.copy()
            b_best = b

        #display training progress every 100 iterations
        if i % 100 == 0:
            print(f"Iteration {i}, Train Loss: {loss:.4f}, Val Loss: {val_loss:.4f}")

    return w_best, b_best, loss_history, val_loss_history


def evaluate_logistic_regression(X, y, w, b):

    #predict labels and calculate evaluation metrics
    predicted_labels = predict_labels(X, w, b)
    accuracy, error_rate = calculate_metrics(predicted_labels, y)
    return accuracy, error_rate


def main():

    #get dataset path and shuffle information
    file_path = input("Enter the path to the feature dataset: ").strip()
    shuffle_answer = input("Shuffle the dataset? (yes/no): ").strip().lower()

    while shuffle_answer not in ("yes", "no"):
        shuffle_answer = input("Please enter yes or no: ").strip().lower()

    seed = int(input("Enter a seed for loading the dataset: "))

    #set random seed for reproducibility
    np.random.seed(seed)

    #read dataset and identify label column
    df = pd.read_csv(file_path)
    label_col = find_label_column(list(df.columns))

    #select numerical feature columns
    feature_cols = [column for column in df.columns if column != label_col and pd.api.types.is_numeric_dtype(df[column])]

    if len(feature_cols) == 0:
        raise ValueError("No numeric feature columns were found in the dataset.")

    #load and scale dataset
    X, y = load_dataset(file_path, feature_cols, label_col, shuffle=(shuffle_answer == "yes"), seed=seed)

    print()
    print(f"Features shape: {X.shape}")
    print(f"Labels shape: {y.shape}")

    #split dataset into training, validation, and testing sets
    X_train, y_train, X_val, y_val, X_test, y_test = train_val_test_split(X, y)

    print()
    print("Data loaded and split into")
    print()

    print("Training set:")
    print(f"  size: {len(y_train)}")
    print("Validation set:")
    print(f"  size: {len(y_val)}")
    print("Test set:")
    print(f"  size: {len(y_test)}")

    #set training parameters
    learning_rate = 0.01
    num_iterations = 5000

    print()
    print(f"Training logistic regression model with learning rate = {learning_rate} and num_iterations = {num_iterations}...")
    print()

    #train logistic regression model
    w_best, b_best, loss_history, val_loss_history = train_logistic_regression(X_train, y_train, X_val, y_val, learning_rate, num_iterations)

    #evaluate the model on all three datasets
    train_accuracy, train_error = evaluate_logistic_regression(X_train, y_train, w_best, b_best)
    val_accuracy, val_error = evaluate_logistic_regression(X_val, y_val, w_best, b_best)
    test_accuracy, test_error = evaluate_logistic_regression(X_test, y_test, w_best, b_best)

    #calculate final training loss
    final_training_loss = loss_history[-1]

    #display model evaluation
    print()
    print("Final Model Evaluation with the best parameters:")
    print("--------------------------------------------------")
    print(f"Training Set - Accuracy: {train_accuracy * 100:.2f}%, Error Rate: {train_error * 100:.2f}%")
    print(f"Validation Set - Accuracy: {val_accuracy * 100:.2f}%, Error Rate: {val_error * 100:.2f}%")
    print(f"Test Set - Accuracy: {test_accuracy * 100:.2f}%, Error Rate: {test_error * 100:.2f}%")

    #display final parameters
    print()
    print("Final Parameters:")
    print(f"Weights shape: {w_best.shape}")
    print(f"Bias: {b_best:.6f}")
    print(f"Final training loss: {final_training_loss:.6f}")

    #display feature importance
    print()
    print("Feature Importance (absolute weight values):")
    for i in range(len(w_best)):
        print(f"Feature {i}: {abs(w_best[i]):.6f}")


if __name__ == "__main__":
    main()
