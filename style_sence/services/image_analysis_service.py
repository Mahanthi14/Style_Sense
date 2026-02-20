from models.vision_model import detect_dominant_color

def analyze_image(image_file):
    color = detect_dominant_color(image_file)
    return color