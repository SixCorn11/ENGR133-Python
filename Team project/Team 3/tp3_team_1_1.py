"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    Build a K-Nearest Neighbors (KNN) classifier by loading a CSV dataset file that you created previously, splitting it into training, validation, and testing sets, and tuning the model hyperparameters using the validation dataset.

Assignment Information:
    Assignment:     tp3 team 1
    Team ID:        SC1 - 01
    Author:         Ty Lazar, tlazar@purdue.edu
    Date:           10/29/2026

Contributors:
    Kevin Purnomo, kpurnomo@purdue.edu
    Suhas Pendru, spendru@purdue.edu
    Nathaniel Kuo, kuo149@purdue.edu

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


def knn_single_prediction(new_example, X_train, y_train, k):
    # predict one label by majority vote among the k nearest training rows.
    if k < 1 or k > len(X_train):
        raise ValueError("k must be between 1 and the training set size.")
    # compute Euclidean distance from this example to every training example.
    distances = np.linalg.norm(X_train - new_example, axis=1)
    # get the indices of the k smallest distances.
    nearest_indices = np.argsort(distances)[:k]
    nearest_labels = y_train[nearest_indices]
    # find the most common label among the nearest neighbors.
    labels, counts = np.unique(nearest_labels, return_counts=True)
    return labels[np.argmax(counts)]


def predict_labels_knn(X_new, X_train, y_train, k):
    # predict labels for every row in X_new.
    predictions = []
    for example in X_new:
        predictions.append(knn_single_prediction(example, X_train, y_train, k))
    return np.array(predictions, dtype=int)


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


def main():
    # get input, load and split data, and evaluate KNN on each set
    file_path = input("Enter the path to the feature dataset: ").strip()
    shuffle_answer = input("Shuffle the dataset? (yes/no): ").strip().lower()
    while shuffle_answer not in ("yes", "no"):
        shuffle_answer = input("Please enter yes or no: ").strip().lower()
    seed = int(input("Enter a seed for loading the dataset: "))
    k = int(input("Enter the value of k to use for KNN: "))
    # Read the dataset so we can check the actual data types.
    df = pd.read_csv(file_path)
    # Find the column containing the correct class labels.
    label_col = find_label_column(list(df.columns))
    # Use only numeric columns as features.
    # Exclude the label column and any text columns, such as filenames.
    feature_cols = [column for column in df.columns if column != label_col and pd.api.types.is_numeric_dtype(df[column])]
    # Make sure at least one usable feature was found.
    if len(feature_cols) == 0:
        raise ValueError("No numeric feature columns were found in the dataset.")
    X, y = load_dataset(file_path, feature_cols, label_col, shuffle=(shuffle_answer == "yes"), seed=seed)
    X_train, y_train, X_val, y_val, X_test, y_test = train_val_test_split(X, y)
    print("\nData loaded and split into\n")
    print("Training set:")
    print(f"  size: {len(y_train)}")
    print("Validation set:")
    print(f"  size: {len(y_val)}")
    print("Test set:")
    print(f"  size: {len(y_test)}")
    if k < 1 or k > len(y_train):
        raise ValueError(f"k must be between 1 and {len(y_train)}.")
    # Evaluate the model on the training set.
    print(f"\nEvaluating KNN model on Training set with k = {k}...\n")
    predictions = predict_labels_knn(X_train, X_train, y_train, k)
    accuracy, error = calculate_metrics(predictions, y_train)
    print("--- Model Performance on Training Set ---")
    print(f"Training Set Accuracy: {accuracy:.4f}")
    print(f"Training Set Error Rate: {error:.4f}")
    # Evaluate the model on the validation set.
    print(f"\nEvaluating KNN model on validation set with k = {k}...\n")
    predictions = predict_labels_knn(X_val, X_train, y_train, k)
    accuracy, error = calculate_metrics(predictions, y_val)
    print("--- Model Performance on Validation Set ---")
    print(f"Validation Set Accuracy: {accuracy:.4f}")
    print(f"Validation Set Error Rate: {error:.4f}")
    # Evaluate the model on the test set.
    print(f"\nEvaluating KNN model on test set with k = {k}...\n")
    predictions = predict_labels_knn(X_test, X_train, y_train, k)
    accuracy, error = calculate_metrics(predictions, y_test)
    print("--- Model Performance on Test Set ---")
    print(f"Test Set Accuracy: {accuracy:.4f}")
    print(f"Test Set Error Rate: {error:.4f}")


if __name__ == "__main__":
    main()
