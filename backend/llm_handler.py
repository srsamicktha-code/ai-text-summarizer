import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import errors

# Find the project's root folder and load its .env file
PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env", override=True)

DEFAULT_MODEL = "gemini-3.5-flash-lite"


def generate_summary(prompt):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError(
            "Gemini API key is missing. "
            "Please configure your .env file."
        )

    model = os.getenv("GEMINI_MODEL", DEFAULT_MODEL)

    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model=model,
            contents=prompt
        )

        if not response.text:
            raise RuntimeError(
                "Gemini returned an empty response."
            )

        return response.text.strip()

    except errors.APIError as error:
        raise RuntimeError(
            f"Gemini API error: {error}. "
            "Check your API key, model access and usage quota."
        ) from error

    except RuntimeError:
        raise

    except Exception as error:
        raise RuntimeError(
            "Unable to connect to Gemini. "
            "Check your internet connection and API key."
        ) from error