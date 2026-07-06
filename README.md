# AI Content Generation Studio

AI Content Generation Studio is a modern Streamlit application that helps users generate polished content such as blog posts, LinkedIn posts, emails, social captions, product descriptions, press releases, and YouTube scripts using Google's Gemini API.

## Features

- Clean and modern Streamlit UI
- Sidebar controls for content type, tone, length, audience, and output format
- Topic and instruction inputs
- Gemini-powered content generation
- Loading spinner and helpful error messages
- Word count and reading time estimation
- Copy and download actions

## Installation

1. Clone the repository:
   ```bash
   git clone <your-repository-url>
   cd AI-Content-Studio
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Add your Gemini API key to the .env file:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

## Running the Project

Start the Streamlit app:

```bash
streamlit run app.py
```

## Folder Structure

```text
AI-Content-Studio/
├── app.py
├── generator.py
├── prompts.py
├── utils.py
├── .env
├── .gitignore
├── requirements.txt
├── README.md
├── AI_USAGE.md
└── assets/
```

## Deployment on Streamlit Community Cloud

1. Push the project to GitHub.
2. Open Streamlit Community Cloud.
3. Create a new app and connect your GitHub repository.
4. Set the main file to app.py.
5. Add the GEMINI_API_KEY secret in the Streamlit Cloud app settings.
6. Deploy the app.

## Notes

- Keep your API key secure and never commit it to GitHub.
- The project is designed to be simple, modular, and beginner-friendly.
