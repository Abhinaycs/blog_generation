# AI-Powered Blog Generator

A Streamlit app that writes a complete blog post on any topic, tuned to the reader (**general public, students or researchers**), using Llama 3.1 through the **Groq API**. You can edit the draft in the app and download it as a text file.

![App](docs/images/app.jpg)

---

## Features

- **Any topic:** type a subject such as "How solar panels work".
- **Audience-aware tone:** the system prompt adapts the writing for common people, students or researchers.
- **Creativity control:** a temperature slider from factual (0.0) to imaginative (1.0).
- **Edit, then download:** the generated post opens in an editable text box with a one-click `.txt` download.
- **Fast:** Groq runs Llama 3.1 8B on LPU hardware, so most posts arrive in a few seconds.
- **Safe key handling:** the API key comes from Streamlit secrets or an environment variable and never sits in the code.

---

## How it works

```mermaid
sequenceDiagram
    actor U as User
    participant S as Streamlit app
    participant G as Groq API<br/>(llama-3.1-8b-instant)
    U->>S: topic + audience + temperature
    S->>S: check API key and topic
    S->>S: system prompt:<br/>"Write a blog suitable for {audience}..."
    S->>G: POST /openai/v1/chat/completions
    G-->>S: generated blog text
    S-->>U: editable draft + Download button
```

```mermaid
flowchart LR
    A[Generate clicked] --> B{API key set?}
    B -- no --> E1[Show setup message]
    B -- yes --> C{Topic entered?}
    C -- no --> E2[Ask for a topic]
    C -- yes --> D[Call Groq<br/>60 s timeout]
    D -->|200 OK| F[Show draft + download]
    D -->|error| E3[Show API error]
```

---

## Getting started

1. Get a free API key at [console.groq.com](https://console.groq.com/keys).
2. Install and run:

```bash
git clone https://github.com/Abhinaycs/blog_generation.git
cd blog_generation
python -m venv .venv
.venv\Scripts\activate          # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

3. Provide the key, either as an environment variable:

```bash
$env:GROQ_API_KEY="gsk_..."        # PowerShell   (bash: export GROQ_API_KEY=gsk_...)
```

or in `.streamlit/secrets.toml` (git-ignored):

```toml
[groq]
GROQ_API_KEY = "gsk_..."
```

4. Start the app:

```bash
streamlit run app.py
```

**Deploying to Streamlit Community Cloud:** paste the `[groq]` block into *App settings → Secrets*.

| Setting | Default | Purpose |
|---|---|---|
| `GROQ_API_KEY` | (none) | Groq API key |
| `GROQ_MODEL` | `llama-3.1-8b-instant` | Any Groq chat model, e.g. `llama-3.3-70b-versatile` for longer, richer posts |

---

## Project history

The first version (late 2024, repo `BlogGen-AI-Powered-Blog-Generator`) ran **LLaMA 2 locally through Hugging Face**, which needed a large download and a GPU to be usable. This version moved to the Groq API for fast responses on any machine. In 2025 Groq retired `llama3-8b-8192`, so the default model is now `llama-3.1-8b-instant` and can be changed without code edits.

## Tech stack

Python · Streamlit · Groq API (Llama 3.1) · requests
