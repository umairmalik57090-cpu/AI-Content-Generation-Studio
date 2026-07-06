import re
from typing import Optional


def count_words(text: str) -> int:
    """Count words in a block of text."""
    return len(re.findall(r"\b\w+\b", text))


def estimate_reading_time(text: str, words_per_minute: int = 200) -> str:
    """Estimate reading time based on word count."""
    words = count_words(text)
    minutes = max(1, round(words / words_per_minute))
    return f"{minutes} min read"


def download_text(content: str, filename: str) -> None:
    """Placeholder helper for text-based downloads."""
    _ = (content, filename)


def copy_to_clipboard(content: str) -> None:
    """Placeholder helper for clipboard actions."""
    _ = content
