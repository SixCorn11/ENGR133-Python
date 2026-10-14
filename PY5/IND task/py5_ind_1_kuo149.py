"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    Digital processing of images in python.

Assignment Information:
    Assignment:     py5 ind 1
    Team ID:        SC1-01
    Author:         Nathaniel Kuo, Kuo149@purdue.edu
    Date:           10/07/2026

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

from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path 
#alksd;fjal;skdjflak;sdjflkasdjflkasdjflkasjdflkasdjflkasdjflkasdjflkasdjflkasdjflkasdujfoiaewuoiaweuoiaewuroiewuroiewuroiewquroiqewuroieqwuroipqwueroiqweuroieuroewiuroiqweuroiqweuropiweuroqipweurpqoweuroiwqe

def load_image(path):
    img = Image.open(path)
    img_array = np.array(img)
    if img_array.dtype != np.uint8:
        raise ValueError("The image datatype is not unsigned 8-bit integer")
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

def calculate_luminance(lin_img):
    if lin_img.ndim !=3:
        return np.mean(lin_img)
    else:
        R = lin_img[:, :, 0]
        G = lin_img[:, :, 1]
        B = lin_img[:, :, 2]
        luminance = 0.2126 * R + 0.7152 * G + 0.0722 * B
        return np.mean(luminance)

def plot_pixel_intensity(lin_img):
    fig, axes = plt.subplots(1, 2)
    if lin_img.ndim == 3:
        axes[0].imshow(lin_img)
        
        colors = ['Red', 'Green', 'Blue']
        for ch in range(3):
            val = lin_img[:, :, ch].flatten() * 255.0
            axes[1].hist(val, bins=256, color = colors[ch], alpha = 0.5)
        axes[1].set_title('RGB Intensity Histogram')
    else:
        axes[0].imshow(lin_img, cmap='gray', vmin=0, vmax=1)
    
        val = lin_img.flatten() * 255.0
        axes[1].hist(val, bins=256, color = 'gray', alpha = 0.5)
        axes[1].set_title('Grayscale Intensity Histogram')
    
    axes[0].set_title("Linearized image")
    axes[0].axis('off')
    axes[1].set_xlabel("Pixel Value (0-255)")
    axes[1].set_ylabel("Quantity")

    plt.show()

def main():
    path = Path('images')
    files = [f for f in path.iterdir() if f.suffix.lower() in ('.jpg', '.jpeg', '.png')]
    
    while True:
        print("Available images:")
        for i, f in enumerate(files, start = 1):
            print(f"{i}. {f.name}")
        image = input("Select an image (q to quit): ")
        if image == 'q':
            break
        if not image.isdigit() or int(image) < 1 or int(image) > len(files):
            print("Invalid choice, please try again.")
            print()
            continue
        img_array = load_image(str(files[int(image) - 1]))
        linearized = linearize_image(img_array)
        lum = calculate_luminance(linearized)
        print(f"The average luminance of the image: {lum:.3f}")
        print()
        plot_pixel_intensity(linearized)
        
if __name__ == "__main__":
    main()
