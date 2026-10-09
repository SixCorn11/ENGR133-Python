"""
Course Number: ENGR 13300
Semester: e.g. Fall 2026

Description:
    Replace this line with a description of your program.

Assignment Information:
    Assignment:     py5 team 1
    Team ID:        SC1-01
    Author:         Nathaniel Kuo, kuo149@purdue.edu
    Date:           10/05/2026

Contributors:
    Name, login@purdue [repeat for each]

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
#lkadjflkasjdfklasjdflkajflkadsjflkjlkajdflkadjflkasdjflkasdjflaksjf;alskdjfal;skdjf;liasdjfoasidufjhipoxcyviuoyeqipuwyrhpikhdvkjlahdfkjlahfkjalsdhflakjsdhfakjlsdhfasjkdhfkjhkjhfakjhfakjhfkjahfkjahfkjlahfkljasfhkjlahfkljashfkajsdhfaskljfhaksjfhaskjfhaksljfhaskjfhaksjlfhakjshkjaskjasdfhklajsdfhkalsjd

import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

def compare_saved_images(img_array):
    # Convert the linearized image array back into integers in [0,255]
    img_array = (img_array * 255).astype(np.uint8)

    # Select the gray color mapping if img_array is grayscale
    cmap_select = None
    if len(img_array.shape) == 2 or (len(img_array.shape)==3 and img_array.shape[2] == 1):
        cmap_select = "gray"

    # Display and save the img_array using Matplotlib
    plt.imshow(img_array, cmap=cmap_select)
    plt.axis("off")

    # Save the figure with a bordering box of 0 (i.e., no bounding box)
    plt.savefig("image_from_figure.png", bbox_inches="tight", pad_inches=0)
    plt.close()

    # Save the img_array using a PIL Image object
    im = Image.fromarray(img_array)
    im.save("image_from_PIL_object.png")

    return

def normalize_image(img_array):
    return img_array / 255.0

def linearize_image(img_array):
    lin_img = img_array.copy()
    if img_array.ndim == 3:
        height, width, channels = lin_img.shape
        for i in range(height):
            for j in range(width):
                for ch in range(channels):
                    c = img_array[i, j, ch]
                    if c <= 0.04045:
                        lin_img[i, j, ch] = c / 12.92
                    else:
                        lin_img[i, j, ch] = ((c + 0.055) / 1.055) ** 2.4
        return lin_img
    else:
        height, width = lin_img.shape
        for i in range(height):
            for j in range(width):
                c = img_array[i, j]
                if c <= 0.04045:
                    lin_img[i, j] = c / 12.92
                else:
                    lin_img[i, j] = ((c + 0.055) / 1.055) ** 2.4
        return lin_img
    

def mean_channel(lin_img, channel):
    if lin_img.ndim != 3:
        return 0
    else:
        height, width, channels = lin_img.shape
        total = 0.0
        for i in range(height):
            for j in range(width):
                total += lin_img[i, j, channel]
        return total / (height * width)

def main():
    filename = input("Enter the filename of the image: ")
    img = Image.open(filename)
    img_array = np.array(img)
    normalized_img = normalize_image(img_array)
    linearized_img = linearize_image(normalized_img)
    mean_channel_0 = mean_channel(linearized_img, 0)
    mean_channel_1 = mean_channel(linearized_img, 1)
    mean_channel_2 = mean_channel(linearized_img, 2)
    print(f"Image: {filename}")
    print(f"Red Channel Mean: {mean_channel_0:.2f}")
    print(f"Green Channel Mean: {mean_channel_1:.2f}")
    print(f"Blue Channel Mean: {mean_channel_2:.2f}")

if __name__ == "__main__":
    main()
