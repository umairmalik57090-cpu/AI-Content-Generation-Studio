# AI Usage Guide

## Model Used

This project uses Google's Gemini model via the google-genai SDK.

The current model configuration is:

- Model: gemini-2.0-flash

## Prompt Engineering Approach

The app builds structured prompts using the selected:

- Content type
- Tone
- Length
- Audience
- Output format
- Additional instructions

Each prompt is designed to guide the model toward producing polished, well-structured, and audience-appropriate content.

## Limitations

- The quality of output depends on the clarity of the user's prompt.
- Gemini may occasionally produce content that needs minor editing.
- Network or API issues can affect generation.

## Future Improvements

Possible future enhancements include:

- More content templates
- Multi-language support
- Save and load generated content
- History of previous generations
- Fine-tuned prompt presets
- User authentication and project folders
