"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    This program evaluates K-Nearest Neighbors and logistic regression
    models using training, validation, and testing datasets. It compares
    model performance and creates plots of model behavior.

Assignment Information:
    Assignment:     9.1.3 tp3 Team 3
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
    have to list that person as a contributor as well.

Academic Integrity Statement:
    I have not used source code obtained from any unauthorized
    source, either modified or unmodified; nor have I provided
    another student access to my code.  The project I am
    submitting is my own original work.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


label_candidates = ["ClassId", "class_id", "label", "Label", "class", "Class", "target"]


def scale_features(df, feature_columns):
    #Standardize features.
    for col in feature_columns:
        mean = df[col].mean()
        std = df[col].std()
        if std == 0:
            df[col] = 0.0
        else:
            df[col] = (df[col] - mean) / std


def load_dataset(file_path, feature_cols, label_col, shuffle=True, seed=42):
    #Load and scale the dataset.
    df = pd.read_csv(file_path)
    scale_features(df, feature_cols)
    x = df[feature_cols].to_numpy(dtype=float)
    y = df[label_col].to_numpy(dtype=int)
    if shuffle:
        np.random.seed(seed)
        indices = np.random.permutation(len(y))
        x = x[indices]
        y = y[indices]
    return x, y


def train_val_test_split(x, y, train_ratio=0.8, val_ratio=0.1, test_ratio=0.1):
    #Split data into three sets.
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
    #Return accuracy and error rate.
    if len(predicted_labels) != len(true_labels):
        raise ValueError("Predicted and true label arrays must have equal lengths.")
    if len(true_labels) == 0:
        return 0.0, 0.0
    accuracy = np.sum(predicted_labels == true_labels) / len(true_labels)
    error = 1.0 - accuracy
    return float(accuracy), float(error)


def find_label_column(columns):
    #Find the label column.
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


def knn_single_prediction(new_example, X_train, y_train, k):
    #Predict using the k nearest neighbors.
    if k < 1 or k > len(X_train):
        raise ValueError("k must be between 1 and the training set size.")
    distances = np.linalg.norm(X_train - new_example, axis=1)
    nearest_indices = np.argsort(distances)[:k]
    nearest_labels = y_train[nearest_indices]
    labels, counts = np.unique(nearest_labels, return_counts=True)
    return labels[np.argmax(counts)]


def predict_labels_knn(X_new, X_train, y_train, k):
    #Predict labels for all examples.
    predictions = []
    for example in X_new:
        predictions.append(knn_single_prediction(example, X_train, y_train, k))
    return np.array(predictions, dtype=int)


def evaluate_knn_model(k_values, X_train, y_train, X_val, y_val):
    #Evaluate KNN for each k value.
    metrics = {
        "acc": {"train_acc": [], "val_acc": []},
        "error": {"train_error": [], "val_error": []}
    }

    for k in k_values:
        train_predictions = predict_labels_knn(X_train, X_train, y_train, k)
        val_predictions = predict_labels_knn(X_val, X_train, y_train, k)

        train_accuracy, train_error = calculate_metrics(train_predictions, y_train)
        val_accuracy, val_error = calculate_metrics(val_predictions, y_val)

        metrics["acc"]["train_acc"].append(train_accuracy)
        metrics["acc"]["val_acc"].append(val_accuracy)
        metrics["error"]["train_error"].append(train_error)
        metrics["error"]["val_error"].append(val_error)

    return metrics


def plot_knn_performance(metrics, k_values):
    #Plot KNN accuracy and error rates.
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))

    axes[0].plot(k_values, metrics["acc"]["train_acc"], marker="o", label="Training Accuracy")
    axes[0].plot(k_values, metrics["acc"]["val_acc"], marker="o", label="Validation Accuracy")
    axes[0].set_title("Accuracy vs. Number of Neighbors (k)")
    axes[0].set_xlabel("k (Number of Neighbors)")
    axes[0].set_ylabel("Accuracy")
    axes[0].set_ylim(0, 1)
    axes[0].grid(True)
    axes[0].legend()

    axes[1].plot(k_values, metrics["error"]["train_error"], marker="o", label="Training Error Rate")
    axes[1].plot(k_values, metrics["error"]["val_error"], marker="o", label="Validation Error Rate")
    axes[1].set_title("Error Rate vs. Number of Neighbors (k)")
    axes[1].set_xlabel("k (Number of Neighbors)")
    axes[1].set_ylabel("Error Rate")
    axes[1].set_ylim(0, 1)
    axes[1].grid(True)
    axes[1].legend()

    plt.tight_layout()
    plt.savefig("train_val.png")
    plt.close(fig)


def select_best_k(k_values, metrics):
    #Select k with the highest validation accuracy.
    best_index = max(
        range(len(k_values)),
        key=lambda i: (metrics["acc"]["val_acc"][i], -k_values[i])
    )
    return int(k_values[best_index])


def evaluate_knn_test_set(X_test, y_test, X_train, y_train, best_k):
    #Evaluate KNN on the test set.
    test_predictions = predict_labels_knn(X_test, X_train, y_train, best_k)
    test_accuracy, test_error = calculate_metrics(test_predictions, y_test)
    return test_accuracy, test_error


def calculate_sigmoid(z):
    #Calculate sigmoid probabilities.
    z = np.clip(z, -10, 10)
    result = 1 / (1 + np.exp(-z))
    return result


def predict_proba(X, w, b):
    #Calculate predicted probabilities.
    z = np.dot(X, w) + b
    probabilities = calculate_sigmoid(z)
    return probabilities


def predict_labels(X, w, b, threshold=0.5):
    #Convert probabilities into labels.
    probabilities = predict_proba(X, w, b)
    predicted_labels = (probabilities >= threshold).astype(int)
    return predicted_labels


def compute_loss_and_grads(X, y, w, b):
    #Calculate loss and gradients.
    m = len(y)
    probabilities = predict_proba(X, w, b)
    probabilities = np.clip(probabilities, 1e-10, 1 - 1e-10)
    loss = -np.mean(y * np.log(probabilities) + (1 - y) * np.log(1 - probabilities))
    error = probabilities - y
    dw = (1 / m) * np.dot(X.T, error)
    db = (1 / m) * np.sum(error)
    return loss, dw, db


def train_logistic_regression(X_train, y_train, X_val, y_val, learning_rate, num_iterations):
    #Train logistic regression with gradient descent.
    n_features = X_train.shape[1]
    w = np.random.randn(n_features) * 0.01
    b = 0.0

    loss_history = []
    val_loss_history = []

    best_val_loss = float("inf")
    w_best = w.copy()
    b_best = b

    for i in range(num_iterations):
        loss, dw, db = compute_loss_and_grads(X_train, y_train, w, b)
        w = w - learning_rate * dw
        b = b - learning_rate * db

        loss_history.append(loss)

        val_loss, _, _ = compute_loss_and_grads(X_val, y_val, w, b)
        val_loss_history.append(val_loss)

        if val_loss < best_val_loss:
            best_val_loss = val_loss
            w_best = w.copy()
            b_best = b

        if i % 100 == 0:
            print(f"Iteration {i}, Train Loss: {loss:.4f}, Val Loss: {val_loss:.4f}")

    return w_best, b_best, loss_history, val_loss_history


def evaluate_logistic_regression(X, y, w, b):
    #Evaluate logistic regression predictions.
    predicted_labels = predict_labels(X, w, b)
    accuracy, error_rate = calculate_metrics(predicted_labels, y)
    return accuracy, error_rate


def evaluate_logistic_model(X_train, y_train, X_val, y_val, X_test, y_test, w, b):
    #Evaluate all three datasets.
    train_accuracy, train_error = evaluate_logistic_regression(X_train, y_train, w, b)
    val_accuracy, val_error = evaluate_logistic_regression(X_val, y_val, w, b)
    test_accuracy, test_error = evaluate_logistic_regression(X_test, y_test, w, b)

    metrics = {
        "train": {"accuracy": train_accuracy, "error": train_error},
        "val": {"accuracy": val_accuracy, "error": val_error},
        "test": {"accuracy": test_accuracy, "error": test_error}
    }
    return metrics


def plot_logistic_training(loss_history, val_loss_history):
    #Plot training and validation loss.
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(loss_history, label="Training Loss")
    ax.plot(val_loss_history, label="Validation Loss")
    ax.set_title("Logistic Regression Training and Validation Loss")
    ax.set_xlabel("Iteration")
    ax.set_ylabel("Loss")
    ax.grid(True)
    ax.legend()
    plt.tight_layout()
    plt.savefig("training_progress.png")
    plt.close(fig)


def main():
    #Get dataset path and shuffle choice.
    file_path = input("Enter the path to the feature dataset: ").strip()
    shuffle_answer = input("Shuffle the dataset? (yes/no): ").strip().lower()

    while shuffle_answer not in ("yes", "no"):
        shuffle_answer = input("Please enter yes or no: ").strip().lower()

    seed = int(input("Enter a seed for loading the dataset: "))

    np.random.seed(seed)

    #Load data and identify its label.
    df = pd.read_csv(file_path)
    label_col = find_label_column(list(df.columns))

    feature_cols = [column for column in df.columns if column != label_col and pd.api.types.is_numeric_dtype(df[column])]

    if len(feature_cols) == 0:
        raise ValueError("No numeric feature columns were found in the dataset.")

    X, y = load_dataset(file_path, feature_cols, label_col, shuffle=(shuffle_answer == "yes"), seed=seed)

    #Split into training, validation, and test sets.
    X_train, y_train, X_val, y_val, X_test, y_test = train_val_test_split(X, y)

    print()
    print("Data loaded and split into")
    print()
    print(f"Training set:   size: {len(y_train)}")
    print(f"Validation set:   size: {len(y_val)}")
    print(f"Test set:   size: {len(y_test)}")

    #Evaluate and plot KNN performance.
    k_values = [1, 3, 5, 7, 9, 15, 31, 53]
    metrics = evaluate_knn_model(k_values, X_train, y_train, X_val, y_val)
    plot_knn_performance(metrics, k_values)

    print()
    print("KNN Validation Curve Summary")
    for i, k in enumerate(k_values):
        print(f"k = {k}: train accuracy = {metrics['acc']['train_acc'][i]:.4f}, validation accuracy = {metrics['acc']['val_acc'][i]:.4f}")

    #Select the best k using validation accuracy.
    best_k = select_best_k(k_values, metrics)
    print()
    print(f"Based on the plots, the best k appears to be: {best_k}")

    knn_test_accuracy, knn_test_error = evaluate_knn_test_set(
        X_test, y_test, X_train, y_train, best_k
    )

    print()
    print("--- Final KNN Model Performance ---")
    print(f"Test Set Accuracy: {knn_test_accuracy:.4f}")
    print(f"Test Set Error Rate: {knn_test_error:.4f}")

    learning_rate = 0.01
    num_iterations = 5000

    print()
    print(f"Training logistic regression model with learning rate = {learning_rate} and num_iterations = {num_iterations}...")
    print()

    #Train and evaluate logistic regression.
    w_best, b_best, loss_history, val_loss_history = train_logistic_regression(
        X_train, y_train, X_val, y_val, learning_rate, num_iterations
    )

    logistic_metrics = evaluate_logistic_model(
        X_train, y_train, X_val, y_val, X_test, y_test, w_best, b_best
    )

    plot_logistic_training(loss_history, val_loss_history)

    print()
    print("Final Logistic Regression Evaluation:")
    print("--------------------------------------------------")
    print(f"Training Set - Accuracy: {logistic_metrics['train']['accuracy']:.4f} ({logistic_metrics['train']['accuracy'] * 100:.2f}%), Error Rate: {logistic_metrics['train']['error']:.4f} ({logistic_metrics['train']['error'] * 100:.2f}%)")
    print(f"Validation Set - Accuracy: {logistic_metrics['val']['accuracy']:.4f} ({logistic_metrics['val']['accuracy'] * 100:.2f}%), Error Rate: {logistic_metrics['val']['error']:.4f} ({logistic_metrics['val']['error'] * 100:.2f}%)")
    print(f"Test Set - Accuracy: {logistic_metrics['test']['accuracy']:.4f} ({logistic_metrics['test']['accuracy'] * 100:.2f}%), Error Rate: {logistic_metrics['test']['error']:.4f} ({logistic_metrics['test']['error'] * 100:.2f}%)")

    #Compare both models.
    print()
    print("Model Summary")
    print(f"Best KNN validation accuracy: {metrics['acc']['val_acc'][k_values.index(best_k)]:.4f}")
    print(f"Logistic regression validation accuracy: {logistic_metrics['val']['accuracy']:.4f}")
    print(f"KNN test accuracy: {knn_test_accuracy:.4f}")
    print(f"Logistic regression test accuracy: {logistic_metrics['test']['accuracy']:.4f}")


if __name__ == "__main__":
    main()