import os
import requests
from dotenv import dotenv_values

# Load API key from .env
env_vars = dotenv_values(".env")
HF_API_KEY = env_vars.get("HuggingFaceAPIKey")

#  Use a public free model
API_URL = "https://api-inference.huggingface.co/models/runwayml/stable-diffusion-v1-5"
HEADERS = {"Authorization": f"Bearer {HF_API_KEY}"}

def generate_image(prompt: str, save_path="generated_image.png"):
    """
    Generate an image from a text prompt using Hugging Face inference API.
    """
    try:
        print(f"Generating image for: {prompt}")
        response = requests.post(API_URL, headers=HEADERS, json={"inputs": prompt})

        if response.status_code == 200:
            with open(save_path, "wb") as f:
                f.write(response.content)
            print(f"Image saved at: {save_path}")
        else:
            print(f"Error {response.status_code}: {response.text}")

    except Exception as e:
        print(f"Exception: {e}")

if __name__ == "__main__":
    # Example usage
    generate_image("A futuristic Iron Man suit standing on a mountain peak, cinematic lighting", 
                   save_path="Frontend/Files/generated_image.png")
