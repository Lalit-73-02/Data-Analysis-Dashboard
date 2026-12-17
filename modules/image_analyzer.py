
import time
import os
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)


def analyze_image(image_bytes: bytes, mime_type: str) -> dict:
    """
    Analyze an uploaded image using Gemini Vision.
    Automatically retries temporary server errors.
    """

    if not API_KEY:
        raise ValueError("GEMINI_API_KEY is missing in .env file.")

    if not MODEL_NAME or "YOUR_SUPPORTED" in MODEL_NAME:
        raise ValueError("Please configure a supported Gemini model in .env.")

    allowed_types = {"image/jpeg", "image/png", "image/webp"}

    if mime_type not in allowed_types:
        raise ValueError("Unsupported image format. Use JPG, PNG or WEBP.")

    if not image_bytes:
        raise ValueError("The uploaded image is empty.")

    client = genai.Client(api_key=API_KEY)

    prompt = """
    Analyze this image carefully.

    Extract any visible tabular or structured data.
    Identify column names and rows where possible.
    Do not invent missing values.
    If a value is unclear, use null.

    Return valid JSON with these fields:
    - image_summary: short description of the image
    - columns: list of column names
    - rows: list of objects containing extracted data
    - notes: list of warnings or observations

    Return JSON only.
    """

    response = None

    # Automatic retry: maximum 3 attempts
    for attempt in range(3):

        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=[
                    prompt,
                    types.Part.from_bytes(
                        data=image_bytes,
                        mime_type=mime_type
                    )
                ],
                config=types.GenerateContentConfig(
                    response_mime_type="application/json"
                )
            )

            break

        except Exception as error:

            error_message = str(error)

            if "503" in error_message or "UNAVAILABLE" in error_message:

                if attempt < 2:
                    wait_time = 2 ** (attempt + 1)
                    time.sleep(wait_time)
                    continue

                raise RuntimeError(
                    "Gemini server is temporarily busy. "
                    "Please try again later."
                ) from error

            raise

    if response is None or not response.text:
        raise ValueError("Gemini returned an empty response.")

    try:
        return json.loads(response.text)

    except json.JSONDecodeError as error:
        raise ValueError(
            "Gemini returned invalid JSON."
        ) from error
