import time
from google import genai
from PIL import Image


def process_images(api_key, model_name, images_folder, prompt, retries=3):
    client = genai.Client(api_key=api_key)
    images = []
    for path in images_folder:
        with Image.open(path) as im:
            images.append(im.convert('RGB'))
    for attempt in range(retries):
        try:
            response = client.models.generate_content(model=model_name, contents=images + [prompt])
            return [response.text or 'No explanation was generated for this slide.']
        except Exception as e:
            # Rate limit or temporary overload: wait and try again
            if getattr(e, 'code', None) in (429, 500, 503) and attempt < retries - 1:
                time.sleep(15 * (attempt + 1))
                continue
            raise
