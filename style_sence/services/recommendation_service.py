from models.llm_model import generate_text_recommendation
from models.image_generation_model import generate_image
def generate_recommendation(gender, body_shape, occasion):

    # Generate text from Groq
    text_result = generate_text_recommendation(gender, body_shape, occasion)

    # Use same description to generate image
    image_prompt = f"""
    A realistic fashion photo of a {gender}
    with {body_shape} body shape
    wearing a stylish {occasion} outfit.
    High quality, professional photography.
    """

    image_result = generate_image(image_prompt)

    return text_result, image_result