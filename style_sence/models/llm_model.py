# models/llm_model.py

from groq import Groq
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_text_recommendation(gender, body_shape, occasion):
    try:
        prompt = f"""
        Suggest a stylish outfit recommendation for:

        Gender: {gender}
        Body Shape: {body_shape}
        Occasion: {occasion}

        Provide:
        - Outfit suggestion
        - Color recommendation
        - Accessories
        - Footwear
        """

        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",   # ✅ Updated working model
            messages=[
                {"role": "system", "content": "You are a professional fashion stylist AI."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=400
        )

        return completion.choices[0].message.content

    except Exception as e:
        return f"Error generating recommendation: {str(e)}"