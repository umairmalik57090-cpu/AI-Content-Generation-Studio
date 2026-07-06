import os
from typing import Optional

from dotenv import load_dotenv

try:
    from google import genai
except ImportError:  # pragma: no cover - handled at runtime
    genai = None

load_dotenv()


def get_gemini_client() -> Optional[object]:
    """Create and return a Gemini client using the configured API key."""
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise ValueError("Missing GEMINI_API_KEY in environment variables.")

    if genai is None:
        raise ImportError("The google-genai package is not installed.")

    return genai.Client(api_key=api_key)


def generate_content(prompt: str) -> str:
    """Generate content from the Gemini API using a structured prompt."""
    client = get_gemini_client()
    response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt,
)
    output = getattr(response, "text", None)
    if not output or not str(output).strip():
        raise ValueError("The API returned an empty response.")
    return str(output).strip()
