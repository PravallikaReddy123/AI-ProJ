from google import genai
from PIL import Image


def process_images(api_key, model_name, images_folder, prompt):
    client = genai.Client(api_key=api_key)
    images = [Image.open(path) for path in images_folder]
    response = client.models.generate_content(model=model_name, contents=images + [prompt])
    return [response.text]
