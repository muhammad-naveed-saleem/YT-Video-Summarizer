![yt-synopsize home screen](images/yt-synopsize-baner.svg)

# yt-synopsize — AI YouTube Video Summarizer

<p>
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangChain" />
  <img src="https://img.shields.io/badge/Groq-F55036?style=for-the-badge" alt="Groq" />
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript" />
  <img src="https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="Pytest" />
  <img src="https://img.shields.io/badge/License-MIT-e03e36?style=for-the-badge" alt="MIT License" />
</p>
Watching long YouTube videos to extract key insights often wastes time on filler, repetitive intros, sponsorships, and channel self-promotion. At the same time, raw captions or transcripts are unstructured and difficult to scan quickly for study, research, or technical triage.

Turn a YouTube video into a clean, structured summary. Paste a video link to extract its transcript and generate **TL;DR**, **Key Takeaways**, **Main Topics Covered**, and **Notable Terms or Tools**—without sponsors, intros, or filler.

**Workflow:** YouTube URL → Transcript Extraction → AI Summary → Web UI or CLI

---

## Features

- **Flexible URLs:** Supports standard YouTube links, `youtu.be`, Shorts, and embed URLs.
- **Structured Summaries:** Outputs clean Markdown sections grounded in the transcript.
- **Web UI + CLI:** Use the browser interface or run directly from your terminal (`python -m backend.main`).
- **Tested & Modular:** Organized into `backend/`, `frontend/`, and `tests/` with automated test coverage.

---

## Tech Stack

| Layer | Badges |
| :--- | :--- |
| **Backend & API** | ![Python](https://img.shields.io/badge/Python_3.10+-3776AB?style=flat-square&logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) ![Uvicorn](https://img.shields.io/badge/Uvicorn-2F363D?style=flat-square) ![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white) |
| **AI & Transcripts** | ![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white) ![Groq](https://img.shields.io/badge/Groq-F55036?style=flat-square) ![YouTube](https://img.shields.io/badge/YouTube_Transcript_API-FF0000?style=flat-square&logo=youtube&logoColor=white) ![Dotenv](https://img.shields.io/badge/python--dotenv-ECD53F?style=flat-square&logo=dotenv&logoColor=black) |
| **Frontend** | ![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white) ![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black) ![Marked.js](https://img.shields.io/badge/marked.js-000000?style=flat-square&logo=markdown&logoColor=white) |
| **Testing** | ![Pytest](https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white) ![HTTPX](https://img.shields.io/badge/HTTPX-2B5B84?style=flat-square) |

---

## Project Structure

```text
yt-synopsize/
├── backend/
│   ├── api.py             # FastAPI server and /api/summarize endpoint
│   ├── banner.py          # Terminal gradient ASCII banner
│   ├── main.py            # CLI entry point
│   ├── summarizer.py      # LangChain + Groq summarization chain
│   ├── transcript.py      # URL parsing and transcript retrieval
│   └── rag_store.py       # Reserved for future retrieval features
├── frontend/
│   ├── index.html
│   ├── app.js
│   └── styles.css
├── tests/
│   ├── test_api.py
│   ├── test_summarizer.py
│   └── test_transcript.py
├── images/
│   ├── yt-synopsize-baner.svg
│   └── VidBrief.png
└── requirements.txt
## Getting Started

### 1. Requirements

Before running the project, install:

- Python 3.10 or newer
- A Groq API key
- Internet access

### 2. Download the Project

```powershell
git clone https://github.com/muhammad-naveed-saleem/yt-synopsize.git
cd yt-synopsize
```

### 3. Create a Virtual Environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Configure the API Key

Create a file named `.env` in the project folder and add:

```env
GROQ_API_KEY=your_groq_api_key_here
```

## Running the Application

Use two terminal windows.

### Start the backend API

```powershell
cd ..
uvicorn backend.api:app --reload
```

The API will run at:

- API: `http://127.0.0.1:8000`
- Interactive documentation: `http://127.0.0.1:8000/docs`

### Start the frontend

Open a second terminal in the project folder:

```powershell
python -m http.server 5500 --directory frontend
```

Then visit:

```text
http://localhost:5500
```
![yt-synopsize](images/VidBrief.png)

Paste a YouTube link and select **Summarize**.

## Command-Line Version

yt-synopsize can also run without the browser interface:

```powershell
python -m backend.main
```

Enter a YouTube URL when prompted. The summary will be printed in the terminal.

## Example API Request

Open `http://127.0.0.1:8000/docs` to test the API visually, or use the following request:

```http
POST /api/summarize
Content-Type: application/json

{
  "url": "https://youtu.be/d7AMvoacg_Q?si=53vH3e9mGuvBq_Xn",
  "languages": ["en"]
}
```

The response contains:

```json
{
  "video_id": "dQw4w9WgXcQ",
  "summary": "## TL;DR\nA structured summary generated from the video transcript."
}
```

## Running Tests

From the project folder, run:

```powershell
pytest
```

The test suite currently covers:

- Invalid YouTube URLs
- Successful API summaries
- Empty transcript validation
- Summarizer response handling

## Error Handling

yt-synopsize displays a clear message when:

- The YouTube URL is invalid
- The transcript cannot be found
- The Groq API key is missing
- The AI service cannot complete the request
- The browser cannot contact the backend

A transcript may be unavailable for private, newly uploaded, restricted, or videos without captions.

## Limitations

- The quality of a summary depends on transcript accuracy and video accessibility.
- Captions containing translation or transcription mistakes may affect the result.
- Very large transcripts may exceed model input limits.
- The application currently focuses on English transcript retrieval.
- This version is designed for local demonstration and development, not high-volume production use.

## API Security and Privacy

- API keys are loaded from environment variables rather than source code.
- The default CORS configuration is open for local development.
- The application does not store transcripts or summaries in this version.
- Production deployment should add authentication, request limits, and restricted CORS settings.

## Future Improvements

Potential next steps include:

- Multi-language summaries
- Longer-video chunking
- Automatic chapter generation
- Transcript download or copy options
- Pinecone or vector database support for follow-up questions
- User accounts and saved summaries
- Docker deployment
- Cloud hosting and usage analytics

## Technical Skills Demonstrated

- REST API development with FastAPI
- Prompt engineering for grounded AI summaries
- Groq model integration through LangChain
- Third-party API integration
- Secure environment configuration
- Frontend and backend communication
- JSON and Markdown processing
- Automated testing with pytest
- Responsive interface development
- Git-based project organization


## Author & License

<p>
  <a href="https://github.com/muhammad-naveed-saleem">
    <img src="https://img.shields.io/badge/Muhammad_Naveed_Saleem-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" />
  </a>
  <a href="https://www.linkedin.com/in/m-naveed-saleem/">
    <img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
  </a>
  <a href="https://www.facebook.com/profile.php?id=61567463882305">
    <img src="https://img.shields.io/badge/Facebook-1877F2?style=for-the-badge&logo=facebook&logoColor=white" alt="Facebook" />
  </a>
  <a href="https://gitlab.com/m_naveed_saleem">
    <img src="https://img.shields.io/badge/GitLab-FC6D26?style=for-the-badge&logo=gitlab&logoColor=white" alt="GitLab" />
  </a>
  <a href="https://www.kaggle.com/muhamamdnaveed">
    <img src="https://img.shields.io/badge/Kaggle-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white" alt="Kaggle" />
  </a>
  <a href="https://www.instagram.com/muhammadnaveedjat">
    <img src="https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white" alt="Instagram" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-e03e36?style=for-the-badge" alt="MIT License" />
  </a>
</p>

# Contribute

If you are a developer or builder interested in agentic workflows, LLM pipelines, and practical AI tooling, feel free to explore the codebase, run the test suite, and build on it.
BYE 
