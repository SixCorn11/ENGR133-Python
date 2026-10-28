"""

Course Number: ENGR 13300

Semester: Fall 2026


Description:

    This program uses sobel x and y kernels to detect edges and converts the result into a black and white image.


Assignment Information:

    Assignment:     tp2 team 1

    Team ID:        SC1 - 01

    Author:         Ty Lazar, tlazar@purdue.edu

    Date:           10/22/2026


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

import matplotlib.pyplot as plt

import matplotlib.image as mpimg



def load_img(image_path):

    image = mpimg.imread(image_path)

    # Remove alpha channel if the image has one

    if image.ndim == 3 and image.shape[2] > 3:

        image = image[:, :, :3]

    # Convert image values from 0-1 to 0-255 if needed

    if np.issubdtype(image.dtype, np.floating) and np.max(image) <= 1.0:

        image = image * 255.0

    return image



def rgb_to_grayscale(image):

    if image.ndim == 2:

        return np.clip(image, 0, 255).astype(np.uint8)

    red = image[:, :, 0]

    green = image[:, :, 1]

    blue = image[:, :, 2]

    grayscale = (0.299 * red + 0.587 * green + 0.114 * blue)

    return np.clip(grayscale, 0, 255).astype(np.uint8)



def gaussian_kernel(sigma):

    if sigma <= 0:

        raise ValueError("Sigma must be greater than zero.")

    size = int(6 * sigma + 1)

    # Make sure the kernel size is odd

    if size % 2 == 0:

        size += 1

    center = size // 2

    kernel = np.zeros((size, size), dtype=float)

    for row in range(size):

        for col in range(size):

            x = col - center

            y = row - center

            kernel[row, col] = np.exp(-(x ** 2 + y ** 2) / (2 * sigma ** 2))

    # Normalize the kernel

    kernel = kernel / np.sum(kernel)

    return kernel



def apply_kernel(image, kernel):

    data_array = np.array(image, dtype=float)

    kernel_array = np.array(kernel, dtype=float)

    # Amount of padding needed

    pad = kernel_array.shape[0] // 2

    # Pad the image with zeros

    padded_image = np.pad(data_array, pad, mode="constant", constant_values=0)

    output = np.zeros(data_array.shape, dtype=float)

    # Move the kernel across each pixel

    for row in range(data_array.shape[0]):

        for col in range(data_array.shape[1]):

            section = padded_image[row:row + kernel_array.shape[0], col:col + kernel_array.shape[1]]

            output[row, col] = np.sum(section * kernel_array)

    return output



def gaussian_filter(image, sigma):

    kernel = gaussian_kernel(sigma)

    blurred_image = apply_kernel(image, kernel)

    blurred_image = np.clip(blurred_image, 0, 255)

    return blurred_image.astype(np.uint8)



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



def main():

    # Ask for the image filename

    image_path = input("Enter the path to the image file: ")

    # Load and process the image

    image = load_img(image_path)

    grayscale_image = rgb_to_grayscale(image)

    blurred_image = gaussian_filter(grayscale_image, 1)

    edge_image = sobel_filter(blurred_image)

    # Create the output filename

    if "." in image_path:

        output_path = image_path.rsplit(".", 1)[0] + "_edge.png"

    else:

        output_path = image_path + "_edge.png"

    # Save the edge image

    plt.imsave(output_path, edge_image, cmap="gray", vmin=0, vmax=255)

    # Display the edge image

    plt.imshow(edge_image, cmap="gray", vmin=0, vmax=255)

    plt.axis("off")

    plt.show()



if __name__ == "__main__":

    main()


