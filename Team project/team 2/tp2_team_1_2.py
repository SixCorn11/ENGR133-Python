"""
Course Number: ENGR 13300

Semester: Fall 2026

Description:
    This program extracts color and shape features from traffic sign images
    and saves the results in a CSV dataset.

Assignment Information:
    Assignment:     8.2.2 tp2 Team 2
    Team ID:        SC1 - 01
    Author:         Kevin Purnomo, kpurnomo@purdue.edu
    Date:           10/22/2026

Contributors:
    Kevin Purnomo, kpurnomo@purdue.edu
    Ty Lazar, tlazar@purdue.edu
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

import math
import os

import cv2
import numpy as np
import pandas as pd
from PIL import Image, ImageOps


# Load an image from a file and convert it to linear RGB values from 0 to 1
# (copied from py5 team 2)
def load_img(path):
    # Load an image from a file
    img = Image.open(path)

    # Palette images can't be used directly as pixel values
    if img.mode == "P":
        img = img.convert("RGBA" if "transparency" in img.info else "RGB")
    arr = np.array(img)

    # Normalize integer pixel values to 0.0 to 1.0
    if np.issubdtype(arr.dtype, np.integer):
        arr = arr.astype(np.float64) / np.iinfo(arr.dtype).max
    else:
        arr = arr.astype(np.float64)
        # Normalize image
        if arr.max() > 1.0:
            arr = arr / 255.0

    # Fix the channel count based on the shape
    if arr.ndim == 3:
        if arr.shape[2] == 4:
            arr = arr[:, :, :3]
        elif arr.shape[2] == 2:
            arr = arr[:, :, 0]
        elif arr.shape[2] == 1:
            arr = arr[:, :, 0]
    arr = np.clip(arr, 0.0, 1.0)

    # Remove sRGB gamma encoding
    linear = np.where(
        arr <= 0.04045,
        arr / 12.92,
        ((arr + 0.055) / 1.055) ** 2.4,
    )
    return linear


# Convert an RGB image to grayscale
# (copied from py5 team 2)
def rgb_to_grayscale(img):
    weights = np.array([0.2126, 0.7152, 0.0722])
    return np.dot(img[:, :, :3], weights)


# Resize an image to a new size
# (copied from py5 team 3)
def resize_image(original_image_array, new_size):
    # Convert the NumPy array into a Pillow image
    img = Image.fromarray(original_image_array)
    # Resize the image using bilinear interpolation
    resized_img = img.resize(new_size, resample=Image.Resampling.BILINEAR)
    # Convert the resized image back into a NumPy array
    return np.array(resized_img)


# Pad an image to the target size
# (copied from py5 team 3)
def pad_image(resized_img_array, target_size):
    target_width, target_height = target_size
    resized_img = Image.fromarray(resized_img_array)

    if resized_img.mode != "L":
        padded_img = ImageOps.pad(
            resized_img, (target_width, target_height),
            Image.Resampling.BILINEAR, (0, 0, 0))
    else:
        padded_img = ImageOps.pad(
            resized_img, (target_width, target_height),
            Image.Resampling.BILINEAR, 0)

    # Convert the padded image back to a NumPy array
    return np.array(padded_img)


# Convert one RGB pixel to HSV values scaled to the range 0-255
# (copied from tp1 team 1)
def rgb_to_hsv(R, G, B):
    # Normalize RGB values
    R_prime = R / 255
    G_prime = G / 255
    B_prime = B / 255

    # Find maximum, minimum, and difference
    C_max = max(R_prime, G_prime, B_prime)
    C_min = min(R_prime, G_prime, B_prime)
    delta = C_max - C_min

    # Calculate hue
    if delta == 0:
        H_prime = 0.0
    elif C_max == R_prime:
        H_prime = (60 * (G_prime - B_prime) / delta + 360) % 360
    elif C_max == G_prime:
        H_prime = (60 * (B_prime - R_prime) / delta + 120) % 360
    else:
        H_prime = (60 * (R_prime - G_prime) / delta + 240) % 360

    # Calculate saturation
    if C_max == 0:
        S_prime = 0.0
    else:
        S_prime = delta / C_max

    # Calculate value
    V_prime = C_max

    # Scale HSV values to range 0 to 255
    H = H_prime * 255 / 360
    S = S_prime * 255
    V = V_prime * 255
    return H, S, V


# Convert a whole RGB image to HSV
# (copied from tp1 team 1)
def convert_to_hsv(rgb_image):
    height = rgb_image.shape[0]
    width = rgb_image.shape[1]

    # Create empty HSV image
    hsv_image = np.zeros((height, width, 3), dtype=float)

    # Convert each pixel
    for row in range(height):
        for column in range(width):
            R = rgb_image[row, column, 0]
            G = rgb_image[row, column, 1]
            B = rgb_image[row, column, 2]
            H, S, V = rgb_to_hsv(R, G, B)
            hsv_image[row, column, 0] = H
            hsv_image[row, column, 1] = S
            hsv_image[row, column, 2] = V

    # Convert final image to uint8
    hsv_image = (hsv_image + 1e-9).astype(np.uint8)
    return hsv_image


# Create a Gaussian kernel with a given standard deviation (sigma)
# (copied from tp1 team 3)
def create_gaussian_kernel(sigma):
    radius = math.ceil(3 * sigma)

    # Create a 2D Gaussian kernel
    kernel_size = 2 * radius + 1
    kernel = np.zeros((kernel_size, kernel_size), dtype=float)

    # Fill the kernel with Gaussian values
    for row in range(kernel_size):
        for col in range(kernel_size):
            x = col - radius
            y = row - radius
            kernel[row, col] = (1.0 / (2 * math.pi * sigma ** 2)) * \
                math.exp(-(x ** 2 + y ** 2) / (2 * sigma ** 2))

    # Normalize so the sum is 1.0
    kernel = kernel / np.sum(kernel)
    return kernel


# Apply a Gaussian filter to an image using the specified sigma
# (copied from tp1 team 3)
def gaussian_filter(image, sigma):
    kernel = create_gaussian_kernel(sigma)
    kernel_size = kernel.shape[0]

    # Pad the image to handle borders
    pad_size = (kernel_size - 1) // 2
    padded = np.pad(image, pad_size, mode="constant", constant_values=0)

    # Separate output
    output = np.zeros(image.shape, dtype=float)
    rows, cols = image.shape

    # Apply the kernel to each pixel in the image using nested for loops
    for i in range(rows):
        for j in range(cols):
            window = padded[i:i + kernel_size, j:j + kernel_size]
            output[i, j] = np.sum(window * kernel)

    # Return the same data type as the input image
    if np.issubdtype(image.dtype, np.integer):
        info = np.iinfo(image.dtype)
        output = np.clip(np.floor(output), info.min, info.max)
    return output.astype(image.dtype)


# Apply a Sobel filter to detect edges and return a black and white edge image
# (copied from tp2 team 1)
def sobel_filter(image):
    # Initialize the Sobel x and y kernels
    sobel_x = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=float)
    sobel_y = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]], dtype=float)

    # Convert the image to float
    data_array = np.array(image, dtype=float)

    # Create arrays for the gradients
    x_gradient = np.zeros(data_array.shape, dtype=float)
    y_gradient = np.zeros(data_array.shape, dtype=float)

    # Pad the image with zeros
    padded_image = np.pad(data_array, 1, mode="constant", constant_values=0)

    # Apply both Sobel kernels
    for row in range(data_array.shape[0]):
        for col in range(data_array.shape[1]):
            section = padded_image[row:row + 3, col:col + 3]
            x_gradient[row, col] = np.sum(section * sobel_x)
            y_gradient[row, col] = np.sum(section * sobel_y)

    # Combine the x and y gradients
    gradient_magnitude = np.sqrt(x_gradient ** 2 + y_gradient ** 2)

    # Limit the values to 255
    gradient_magnitude = np.clip(gradient_magnitude, 0, 255)

    # Apply the threshold
    threshold = 50
    edge_image = np.zeros(gradient_magnitude.shape, dtype=np.uint8)
    for row in range(gradient_magnitude.shape[0]):
        for col in range(gradient_magnitude.shape[1]):
            if gradient_magnitude[row, col] >= threshold:
                edge_image[row, col] = 255
            else:
                edge_image[row, col] = 0
    return edge_image


def detect_circle(gray_img):
    """Detects if a large circle is present. Returns 1 if found, 0 otherwise."""
    # Hough Circles works best on a grayscale, slightly blurred image
    blurred_img = gaussian_filter(gray_img, sigma=1.5)

    # Detect circles
    circles = cv2.HoughCircles(
        blurred_img,
        cv2.HOUGH_GRADIENT,
        dp=1.2,         # Inverse ratio of accumulator resolution
        minDist=50,     # Minimum distance between centers of detected circles
        param1=100,     # Upper threshold for the internal Canny edge detector
        param2=30,      # Threshold for center detection
        minRadius=20,   # Minimum circle radius to detect
        maxRadius=50    # Maximum circle radius to detect
    )

    return 1 if circles is not None else 0


def detect_triangle(gray_img):
    """Detects if a triangle is present. Returns 1 if found, 0 otherwise."""
    blurred = gaussian_filter(gray_img, sigma=1.0)
    edges = sobel_filter(blurred)
    contours, _ = cv2.findContours(
        edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for contour in contours:
        epsilon = 0.04 * cv2.arcLength(contour, True)
        approx = cv2.approxPolyDP(contour, epsilon, True)
        if len(approx) == 3 and cv2.contourArea(approx) > 625:
            return 1
    return 0


def count_lines(gray_img):
    """Counts the number of lines in an image using Hough Line Transform."""
    # Edge detection via Sobel filtering is a prerequisite for Hough Lines
    edges = sobel_filter(gray_img)

    # Detect lines using the edge map
    lines = cv2.HoughLinesP(
        edges, 1, np.pi / 180, threshold=50, minLineLength=30, maxLineGap=10)

    return 0 if lines is None else len(lines)


# Extract the nine features from a resized and padded RGB image
def extract_features(img_array):
    # Convert the RGB image to HSV
    hsv_img = convert_to_hsv(img_array)

    # Get the mean and standard deviation of each HSV channel
    hue_mean = np.mean(hsv_img[:, :, 0])
    hue_std = np.std(hsv_img[:, :, 0])
    saturation_mean = np.mean(hsv_img[:, :, 1])
    saturation_std = np.std(hsv_img[:, :, 1])
    value_mean = np.mean(hsv_img[:, :, 2])
    value_std = np.std(hsv_img[:, :, 2])

    # Convert the RGB image to grayscale for the shape features
    gray_img = rgb_to_grayscale(img_array)
    # OpenCV needs a uint8 image
    gray_img = gray_img.astype(np.uint8)
    number_lines = count_lines(gray_img)
    has_circle = detect_circle(gray_img)
    has_triangle = detect_triangle(gray_img)

    # Return the nine features in order
    return [hue_mean, hue_std, saturation_mean, saturation_std, value_mean,
            value_std, number_lines, has_circle, has_triangle]


def main():
    # Get the inputs from the user
    dataset_folder = input("Enter the name of the dataset folder: ")
    metadata_file = input("Enter the name of the metadata file: ")
    output_file = input("Enter the name of output csv features file: ")

    # Load the metadata CSV file into a dataframe
    metadata_path = metadata_file
    if not os.path.isfile(metadata_path):
        metadata_path = os.path.join(dataset_folder, metadata_file)

    metadata_df = pd.read_csv(metadata_path)

    # Print the head of the dataframe
    print("\nTraining Metadata DataFrame:")
    print(metadata_df.head())

    # Column names for the new dataframe
    feature_columns = ["hue_mean", "hue_std", "saturation_mean",
                       "saturation_std", "value_mean", "value_std",
                       "number_lines", "has_circle", "has_triangle"]
    rows = []

    # Process each row of the dataframe
    for index, row in metadata_df.iterrows():
        # Get the image path from the dataframe
        image_path = row["Path"]
        full_image_path = os.path.join(dataset_folder, image_path)

        # Load the image
        img_array = load_img(full_image_path)

        # Rescale the array to uint8 in the range 0-255
        img_array = (img_array * 255).astype(np.uint8)

        # Set the target size
        target_width = 100
        target_height = 100

        # Get the original image height and width
        original_height, original_width = img_array.shape[:2]

        # Calculate the original and target aspect ratios
        original_ratio = original_width / original_height
        target_ratio = target_width / target_height

        # Calculate the new dimensions while maintaining aspect ratio
        if original_ratio >= target_ratio:
            new_width = target_width
            new_height = int(target_width / original_ratio)
        else:
            new_height = target_height
            new_width = int(target_height * original_ratio)

        # Resize and pad the image to 100x100
        resized_img_array = resize_image(img_array, (new_width, new_height))
        padded_img_array = pad_image(
            resized_img_array, (target_width, target_height))

        # Extract the nine features
        features = extract_features(padded_img_array)

        # Store the features with the image path and class id
        rows.append(features + [image_path, row["ClassId"]])

    # Make the new dataframe
    feature_df = pd.DataFrame(
        rows, columns=feature_columns + ["Path", "ClassId"])
    feature_df[feature_columns] = feature_df[feature_columns].astype(float)

    # Save the new dataframe as a CSV file
    feature_df.to_csv(output_file, index=False)
    print(f"\nFeatures have been extracted and saved to {output_file}")

    # Print the shape and the head of the final dataset
    print(f"\nFeature Dataset Shape: {feature_df.shape}")
    print("\nFeature Dataset Head:")
    print(feature_df.head())

    # Ask for the path of a specific image
    selected_path = input(
        "\nEnter the Path of the image you want to display the features for: ")

    # Print the features for that image
    selected_features = feature_df[feature_df["Path"] == selected_path]
    print(f"\nFeatures for {selected_path}:")
    print(selected_features)


if __name__ == "__main__":
    main()