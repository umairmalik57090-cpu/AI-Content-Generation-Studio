def build_prompt(
    topic: str,
    content_type: str,
    tone: str,
    length: str,
    audience: str,
    output_format: str,
    additional_instructions: str,
) -> str:
    """Build a content-specific prompt for Gemini based on user selections."""
    length_guidance = {
        "Short": "Keep it concise and focused.",
        "Medium": "Provide a balanced amount of detail.",
        "Long": "Write a detailed and well-structured piece.",
    }

    format_guidance = {
        "Plain Text": "Return plain text only.",
        "Markdown": "Use Markdown formatting with headings and bullet points where appropriate.",
        "HTML": "Return valid HTML content.",
    }

    instruction_block = additional_instructions.strip() or "No additional instructions provided."

    return f"""You are an expert content writer.
Create a high-quality {content_type.lower()} about the topic below.

Topic: {topic}
Tone: {tone}
Audience: {audience}
Length: {length}
Output Format: {output_format}
Additional Instructions: {instruction_block}

Requirements:
- Write well-structured, professional, and engaging content.
- Match the requested tone and audience perfectly.
- Follow the requested length and output format.
- {length_guidance[length]}
- {format_guidance[output_format]}
- Avoid filler and keep the content useful and polished.

Return only the final content without explanations or meta commentary.
"""
