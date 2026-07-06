import json

import streamlit as st
from dotenv import load_dotenv

from generator import generate_content as generate_gemini_content
from prompts import build_prompt
from utils import count_words, estimate_reading_time

load_dotenv()

st.set_page_config(
    page_title="AI Content Generation Studio",
    page_icon="✨",
    layout="wide",
)


def initialize_session_state() -> None:
    """Initialize persistent UI state for the app."""
    defaults = {
        "generated_content": "",
        "last_topic": "",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def render_copy_button(content: str) -> None:
    """Render a lightweight copy-to-clipboard button with JavaScript."""
    escaped = json.dumps(content)
    html = f"""
    <button id="copy-btn" style="padding:8px 12px; border-radius:8px; border:1px solid #d0d7de; cursor:pointer;">Copy</button>
    <script>
    const button = document.getElementById('copy-btn');
    button.addEventListener('click', () => {{
        navigator.clipboard.writeText({escaped}).then(() => {{
            button.textContent = 'Copied!';
            setTimeout(() => button.textContent = 'Copy', 1400);
        }});
    }});
    </script>
    """
    st.components.v1.html(html, height=60)


def render_sidebar() -> dict:
    """Render the control sidebar and return the selected values."""
    st.sidebar.header("Content Settings")
    content_type = st.sidebar.selectbox("Content Type", [
        "Blog Post",
        "LinkedIn Post",
        "Email",
        "Social Media Caption",
        "Advertisement Copy",
        "Product Description",
        "Press Release",
        "YouTube Script",
    ])
    tone = st.sidebar.selectbox("Tone", [
        "Professional",
        "Friendly",
        "Casual",
        "Formal",
        "Persuasive",
        "Funny",
        "Creative",
    ])
    length = st.sidebar.selectbox("Length", ["Short", "Medium", "Long"])
    audience = st.sidebar.selectbox("Audience", [
        "Students",
        "Professionals",
        "Developers",
        "Business Owners",
        "Customers",
        "General Audience",
    ])
    output_format = st.sidebar.selectbox("Output Format", ["Plain Text", "Markdown", "HTML"])

    st.sidebar.markdown("---")
    st.sidebar.caption("Tip: provide clear details in the instructions box for better results.")

    return {
        "content_type": content_type,
        "tone": tone,
        "length": length,
        "audience": audience,
        "output_format": output_format,
    }


def main() -> None:
    """Main application entry point."""
    initialize_session_state()

    st.markdown(
        """
        <style>
        .stApp { background: linear-gradient(135deg, #f8fafc 0%, #eef2ff 100%); }
        .block-container { padding-top: 2rem; }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.title("AI Content Generation Studio")
    st.caption("Generate polished content with Gemini using a clean and simple workflow.")

    settings = render_sidebar()

    with st.container():
        st.subheader("Create Your Content")
        topic = st.text_input("Topic", placeholder="e.g. AI tools for small businesses")
        additional_instructions = st.text_area(
            "Additional Instructions",
            placeholder="Add context, keywords, structure, or specific goals for the content.",
            height=140,
        )

        col1, col2 = st.columns([1, 1])
        with col1:
            generate_clicked = st.button("Generate Content", use_container_width=True)
        with col2:
            clear_clicked = st.button("Clear", use_container_width=True)

        if clear_clicked:
            st.session_state.generated_content = ""
            st.session_state.last_topic = ""
            st.rerun()

        if generate_clicked:
            if not topic.strip():
                st.warning("Please enter a topic before generating content.")
            else:
                prompt = build_prompt(
                    topic=topic,
                    content_type=settings["content_type"],
                    tone=settings["tone"],
                    length=settings["length"],
                    audience=settings["audience"],
                    output_format=settings["output_format"],
                    additional_instructions=additional_instructions,
                )
                st.session_state.last_topic = topic

                try:
                    with st.spinner("Generating content with Gemini..."):
                        generated_text = generate_gemini_content(prompt)
                except (ValueError, ImportError, Exception) as exc:
                    st.error(f"Generation failed: {exc}")
                    generated_text = None

                if generated_text:
                    st.session_state.generated_content = generated_text
                    st.success("Content generated successfully.")

    if st.session_state.generated_content:
        st.markdown("---")
        st.subheader("Generated Content")
        content = st.session_state.generated_content

        metrics_col1, metrics_col2 = st.columns(2)
        with metrics_col1:
            st.metric("Word Count", count_words(content))
        with metrics_col2:
            st.metric("Estimated Reading Time", estimate_reading_time(content))

        st.download_button(
            label="Download as Text",
            data=content,
            file_name="generated_content.txt",
            mime="text/plain",
            use_container_width=True,
        )

        if settings["output_format"] == "Markdown":
            st.download_button(
                label="Download as Markdown",
                data=content,
                file_name="generated_content.md",
                mime="text/markdown",
                use_container_width=True,
            )
        elif settings["output_format"] == "HTML":
            st.download_button(
                label="Download as HTML",
                data=content,
                file_name="generated_content.html",
                mime="text/html",
                use_container_width=True,
            )

        with st.expander("Preview Output"):
            if settings["output_format"] == "Markdown":
                st.markdown(content)
            elif settings["output_format"] == "HTML":
                st.components.v1.html(content, height=400)
            else:
                st.text(content)

        st.markdown("### Copy Content")
        render_copy_button(content)


if __name__ == "__main__":
    main()
