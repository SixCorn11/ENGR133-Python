"""

Course Number: ENGR 13300

Semester: Fall 2026


Description:

    This program will define an image kernel and apply a sliding window operation to it.


Assignment Information:

    Assignment:     7.2.2 tp1 team 2

    Team ID:        SC1 - 01

    Author:         Kevin Purnomo, kpurnomo@purdue.edu

    Date:           10/15/2026


Contributors:

    Ty Lazar, tlazar@purdue.edu, Suhas Pendru, spendru@purdue.edu, Nathaniel Kuo, kuo149@purdue.edu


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

from PIL import Image, ImageOps



def create_mean_kernel(kernel_size):

    # Check that the kernel size is positive and odd

    if kernel_size <= 0 or kernel_size % 2 == 0:

        raise ValueError("Kernel size must be a positive odd integer.")

    # Create a kernel with equal values

    mean_value = 1 / (kernel_size * kernel_size)

    kernel = np.full((kernel_size, kernel_size), mean_value, dtype=float)

    return kernel



def pad_image(image, pad_width):

    # Calculate the target dimensions

    height, width = image.shape

    target_size = (width + 2 * pad_width, height + 2 * pad_width)

    # Convert the image to 8-bit pixel values

    image_uint8 = np.clip(image, 0, 255).astype(np.uint8)

    # Convert the array to a Pillow image

    pil_image = Image.fromarray(image_uint8)

    # Resize and pad using bilinear resampling

    padded_image = ImageOps.pad(pil_image, target_size, method=Image.Resampling.BILINEAR, color=0)

    # Return the result as floating-point values

    return np.array(padded_image, dtype=float)



def apply_kernel(image, kernel):

    # Get image and kernel dimensions

    img_height, img_width = image.shape

    kernel_size = kernel.shape[0]

    pad_size = kernel_size // 2

    # Pad the image

    padded_image = pad_image(image, pad_size)

    # Create the output image

    output_image = np.zeros(image.shape, dtype=float)

    # Apply the kernel at each pixel

    for i in range(img_height):

        for j in range(img_width):

            region = padded_image[i:i + kernel_size, j:j + kernel_size]

            output_image[i, j] = np.sum(region * kernel)

    return output_image



def main():

    # Get the kernel size

    kernel_size = int(input("Enter kernel size: "))

    # Create the demo image

    image = np.zeros((5, 5), dtype=float)

    image[2, 2] = 255

    # Create and apply the mean kernel

    kernel = create_mean_kernel(kernel_size)

    processed_image = apply_kernel(image, kernel)

    # Display the results

    print(f"Kernel size: {kernel_size}x{kernel_size}")

    print(f"Kernel sum: {np.sum(kernel):.6f}")

    print("Kernel:")

    print(np.array2string(kernel, precision=6, suppress_small=True))

    print("Filtered image:")

    print(np.array2string(processed_image, precision=6, suppress_small=True))



if __name__ == "__main__":

    main()
