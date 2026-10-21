"""

Course Number: ENGR 13300

Semester: Fall 2026


Description:

    Replace this line with a description of your program.


Assignment Information:

    Assignment: 7.2.3 tp1 Team 3

    Team ID:        SC1 - 01

    Author:         Suhas Pendru, spendru@purdue.edu

    Date:           10/20/2026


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

#all imports

import os

import math

import numpy as np

import matplotlib.pyplot as plt

import matplotlib.image as mpimg


# load an image from a file and convert it to uint8 if necessary

def load_img(filename, folder="ref_images"):

    path = os.path.join(folder, filename)

    img = mpimg.imread(path)

    if img.dtype != np.uint8:

        img = np.round(img * 255).astype(np.uint8)

    return img


# convert an RGB image to grayscale using the luminosity method

def rgb_to_grayscale(img):

    if img.ndim == 2:

        return img.copy()

    r, g, b = img[:, :, 0], img[:, :, 1], img[:, :, 2]

# compute the grayscale value using the luminosity formula

    gray = 0.299 * r + 0.587 * g + 0.114 * b

    return np.round(gray).astype(np.uint8)


# create a Gaussian kernel with a given standard deviation (sigma)

def create_gaussian_kernel(sigma):

    radius = math.ceil(3 * sigma)

# create a 2D Gaussian kernel

    kernel_size = 2 * radius + 1

    kernel = np.zeros((kernel_size, kernel_size), dtype=float)

# fill the kernel with Gaussian values

    for row in range(kernel_size):

        for col in range(kernel_size):

            x = col - radius

            y = row - radius

            kernel[row, col] = (1.0 / (2 * math.pi * sigma ** 2)) * \
                math.exp(-(x ** 2 + y ** 2) / (2 * sigma ** 2))

# normalize so the sum is 1.0

    kernel = kernel / np.sum(kernel)

    return kernel


# apply a Gaussian filter to an image using the specified sigma

def gaussian_filter(image, sigma):

    kernel = create_gaussian_kernel(sigma)

    kernel_size = kernel.shape[0]

# pad the image to handle borders

    pad_size = (kernel_size - 1) // 2

    padded = np.pad(image, pad_size, mode="constant", constant_values=0)

# separate output

    output = np.zeros(image.shape, dtype=float)

    rows, cols = image.shape

# apply the kernel to each pixel in the image using nested for loops

    for i in range(rows):

        for j in range(cols):

            window = padded[i:i + kernel_size, j:j + kernel_size]

            output[i, j] = np.sum(window * kernel)

# Return the same data type as the input image (uint8 for 0-255 images)

    if np.issubdtype(image.dtype, np.integer):

        info = np.iinfo(image.dtype)

        output = np.clip(np.floor(output), info.min, info.max)

    return output.astype(image.dtype)


# main function to execute the image processing steps

def main():

# set the standard deviation for the Gaussian filter

    sigma = 1

    filename = input("Enter the path to the image file: ")

    img = load_img(filename)

# convert the image to grayscale and apply the Gaussian filter

    gray = rgb_to_grayscale(img)

    blurred = gaussian_filter(gray, sigma)

# display the original and blurred images side by side

    plt.figure()

    plt.imshow(blurred, cmap="gray", vmin=0, vmax=255)

    plt.axis("off")

    plt.title("Gaussian Blur (sigma = 1)")

# save the blurred image to a new file with "_smooth" appended to the original filename

    base = os.path.splitext(os.path.basename(filename))[0]

    out_name = base + "_smooth.png"

    plt.imsave(out_name, blurred, cmap="gray", vmin=0, vmax=255)

    plt.show()


# execute the main function when the script is run directly

if __name__ == "__main__":

    main()
