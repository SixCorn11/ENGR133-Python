"""

Course Number: ENGR 13300

Semester: Fall 2026


Description:

   A code that converts RGB images to HSV


Assignment Information:

    Assignment:     tp1 team 1

    Team ID:        SC1 - 01

    Author:         Ty Lazar, tlazar@purdue.edu

    Date:           10/15/2026


Contributors:

    Nate Kuo, kuo149@purdue.edu

    Kevin Purnomo, kpurnomo@purdue.edu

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

from PIL import Image, ImageOps

import matplotlib.pyplot as plt



def load_img(image_path):

    # load image and convert from sRGB to linear RGB

    image = Image.open(image_path)

    # Convert color images to RGB

    if image.mode != "L":

        image = image.convert("RGB")

    # Convert image to NumPy array

    image_array = np.array(image, dtype=float)

    # Normalize to range 0 to 1

    image_array = image_array / 255.0

    # Convert sRGB values to linear RGB

    image_array = np.where(image_array <= 0.04045, image_array / 12.92, ((image_array + 0.055) / 1.055) ** 2.4)

    return image_array



def resize_image(original_image, new_size):

    # resize image

    image = Image.fromarray(original_image)

    resized_image = image.resize(new_size, resample=Image.Resampling.BILINEAR)

    return np.array(resized_image)



def pad_image(resized_img, target_size):

    # pad image

    image = Image.fromarray(resized_img)

    if resized_img.ndim == 2:

        fill_color = 0

    else:

        fill_color = (0, 0, 0)

    padded_image = ImageOps.pad(image, target_size, color=fill_color)

    return np.array(padded_image)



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



def main():

    # Ask for image path

    image_path = input("Enter the path of the RGB image you want to convert to hsv: ")

    # Load image

    rgb_image = load_img(image_path)

    # Convert to uint8

    rgb_image = (rgb_image * 255).astype(np.uint8)

    # Convert grayscale images to 3 channels

    if rgb_image.ndim == 2:

        rgb_image = np.stack((rgb_image, rgb_image, rgb_image), axis=2)

    # Resize image to 100 x 100

    rgb_image = resize_image(rgb_image, (100, 100))

    # Pad image to 100 x 100

    rgb_image = pad_image(rgb_image, (100, 100))

    # Ask for pixel coords

    coordinates = input("Enter the coordinates of the pixel you want inspect: ")

    row, column = coordinates.split(",")

    row = int(row.strip())

    column = int(column.strip())

    # Get RGB values

    R = rgb_image[row, column, 0]

    G = rgb_image[row, column, 1]

    B = rgb_image[row, column, 2]

    print(f"RGB values of the ({row}, {column}) pixel: "f"R={R}, G={G}, B={B}")

    print(f"Converting {image_path} to HSV...")

    # Convert image to HSV

    hsv_image = convert_to_hsv(rgb_image)

    # Get HSV values

    H = hsv_image[row, column, 0]

    S = hsv_image[row, column, 1]

    V = hsv_image[row, column, 2]

    print(f"HSV values of the ({row}, {column}) pixel: "f"H={H}, S={S}, V={V}")

    # Display HSV image

    plt.imshow(hsv_image)

    plt.axis("off")

    plt.show()



if __name__ == "__main__":

    main()
