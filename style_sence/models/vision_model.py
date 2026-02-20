from PIL import Image
import numpy as np

def detect_dominant_color(image_file):
    try:
        image = Image.open(image_file)
        image = image.resize((100, 100))
        image_array = np.array(image)

        avg_color = image_array.mean(axis=(0, 1))
        r, g, b = avg_color

        if r > g and r > b:
            return "Red tone"
        elif g > r and g > b:
            return "Green tone"
        elif b > r and b > g:
            return "Blue tone"
        else:
            return "Neutral tone"

    except:
        return "Unknown color"