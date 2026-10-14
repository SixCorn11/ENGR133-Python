"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    Matching the color of a target image to a reference image using color transfer.

Assignment Information:
    Assignment:     py5 ind 2
    Team ID:        SC1-01
    Author:         Nathaniel Kuo, kuo149@purdue.edu
    Date:           10/14/2026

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

import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
from matplotlib.patches import Rectangle
#ldsfladfljdflajdflk;ajdflajdfl;kajfd;lsadjfl;kasdjf;lkasdjfl;ksadjf;laksdjfl;aksdjfla;sdkjfa;slkdfjalksdfjalksdfujopiwequtopiqewuckqumeiuqwenynjhgcfdbhncghnsgcbjdhgntghnbghnbtjghjntymghntjghtnjghtjnghntjfghtjnfghftnjbrhgtnjfbghftjnbhgtfnjbghnfbjthgfntjbrhgjtfnhgjtnfhgjnftbghnfjtbmghjtnfghjtnfghtjfnghjtynfhgjtnghtjnghjtnyfghjtynghjtyghtjnghjtnghtjghtjghytjgthyjgthyjhgyjtgtyhjgyhtjyhtgjyhgjtuyghtjyhtgjytghjytghjyhtgjytghjgythjfgyhtjgtyhjtyghjytghjtgyhjfghtyjgtyhjtgyhjfythgjuyhtjgutyghjfthgyjfghtyfjhtgyjftghyjfhtyjghygjtfuthygjuja;sdlfjalksdjfl;kasdjf
def load_img(path):
    """Load an image and return a float array in [0, 1] with sRGB gamma removed."""
    img = Image.open(path)

    # Palette images can't be used directly as pixel values
    if img.mode == "P":
        img = img.convert("RGBA" if "transparency" in img.info else "RGB")

    arr = np.array(img)

    # Normalize pixel values to [0.0, 1.0]
    if np.issubdtype(arr.dtype, np.integer):
        arr = arr.astype(np.float64) / np.iinfo(arr.dtype).max
    else:
        arr = arr.astype(np.float64)
        if arr.max() > 1.0:
            arr = arr / 255.0

    # Fix the channel count based on the shape
    if arr.ndim == 3:
        if arr.shape[2] == 4:      # RGBA -> RGB (drop alpha)
            arr = arr[:, :, :3]
        elif arr.shape[2] in (1, 2):  # grayscale (+ alpha) -> single channel
            arr = arr[:, :, 0]

    arr = np.clip(arr, 0.0, 1.0)

    # Remove sRGB gamma encoding (linearize)
    linear = np.where(
        arr <= 0.04045,
        arr / 12.92,
        ((arr + 0.055) / 1.055) ** 2.4,
    )

    return linear

def rgb_to_grayscale(img):
    weights = np.array([0.2126, 0.7152, 0.0722])
    return np.dot(img[:, :, :3], weights)

def ssd(scene_gray, template_gray):
    """Return the output map of R values (smaller = closer match)."""
    H, W = scene_gray.shape
    h, w = template_gray.shape

    R = np.zeros((H - h + 1, W - w + 1))

    for y in range(H - h + 1):          
        for x in range(W - w + 1):     
            patch = scene_gray[y:y + h, x:x + w]
            R[y, x] = np.sum((patch - template_gray) ** 2)

    return R

def draw_rectangle(scene_color, template_color, R):
    h, w = template_color.shape[0], template_color.shape[1]
    y, x = np.unravel_index(np.argmin(R), R.shape)
    plt.imshow(scene_color)
    plt.gca().add_patch(Rectangle((x, y), width=w, height=h, edgecolor='red', facecolor='none', lw=2))
    plt.show()
    return x, y


def main():
    scene_path = input("Enter the path of the scene image you want to load: ")
    template_path = input("Enter the path of the template image you want to load: ")

    # color versions (for display)
    scene_color = np.array(Image.open(scene_path))
    template_color = np.array(Image.open(template_path))

    # grayscale versions (for matching)
    scene_gray = rgb_to_grayscale(load_img(scene_path))
    template_gray = rgb_to_grayscale(load_img(template_path))

    R = ssd(scene_gray, template_gray)
    x, y = draw_rectangle(scene_color, template_color, R)

    print(f"The template is located at ({int(x)}, {int(y)})")


if __name__ == "__main__":
    main()
