import os
from pathlib import Path

import requests
import streamlit as st

st.set_page_config(page_title="AI Blog Generator", layout="centered")  # must be the first Streamlit call


def get_api_key():
    """Groq key from the GROQ_API_KEY environment variable or .streamlit/secrets.toml ([groq] GROQ_API_KEY)."""
    if os.environ.get("GROQ_API_KEY"):
        return os.environ["GROQ_API_KEY"]
    secrets_files = [Path.home() / ".streamlit" / "secrets.toml", Path.cwd() / ".streamlit" / "secrets.toml"]
    if any(p.exists() for p in secrets_files):
        try:
            return st.secrets["groq"]["GROQ_API_KEY"]
        except KeyError:
            pass
    return ""


GROQ_API_KEY = get_api_key()

# Groq API details (OpenAI-compatible chat completions endpoint)
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
# llama3-8b-8192 was retired by Groq; override with GROQ_MODEL if this one is retired too
MODEL_NAME = os.environ.get("GROQ_MODEL", "llama-3.1-8b-instant")

def get_groq_response(prompt, audience, temperature):
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    system_instruction = f"You are a blog assistant. Write a blog suitable for {audience.lower()} in a friendly and informative tone."

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": system_instruction},
            {"role": "user", "content": prompt}
        ],
        "temperature": temperature
    }

    response = requests.post(GROQ_API_URL, headers=headers, json=payload, timeout=60)
    if response.status_code == 200:
        return response.json()["choices"][0]["message"]["content"]
    else:
        raise Exception(f"Error {response.status_code}: {response.text}")

# Streamlit UI
st.title("📝 AI-Powered Blog Generator")

st.markdown("Generate intelligent, audience-tailored blogs instantly using Groq's LLMs.")

# User Inputs
prompt = st.text_input("📌 Enter your blog topic:")
audience = st.radio("🎯 Who is this content for?", ["Common People", "Students", "Researchers"], horizontal=True)
temperature = st.slider("🎨 Creativity (Temperature)", 0.0, 1.0, 0.7)

# Output area
if st.button("🚀 Generate Blog"):
    if not GROQ_API_KEY:
        st.error("No Groq API key found. Add it to .streamlit/secrets.toml or set GROQ_API_KEY (see README).")
    elif not prompt:
        st.warning("Please enter a topic.")
    else:
        try:
            with st.spinner("Generating your blog..."):
                result = get_groq_response(prompt, audience, temperature)
            st.success("✅ Blog generated successfully!")

            st.subheader("🧠 Generated Blog:")
            edited_blog = st.text_area("✏️ You can edit the blog below:", value=result, height=300)

            st.download_button(
                label="💾 Download Blog",
                data=edited_blog,
                file_name="generated_blog.txt",
                mime="text/plain"
            )
        except Exception as e:
            st.error(f"⚠️ Error: {e}")

# Footer
st.markdown("---")
st.markdown(
    "<center><small>Made with ❤️ using Groq API & Streamlit</small></center>",
    unsafe_allow_html=True
)
