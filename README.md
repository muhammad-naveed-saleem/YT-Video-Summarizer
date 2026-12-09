![yt-synopsize home screen](images/yt-synopsize-baner.svg)
# yt-synopsize — AI YouTube Video Summarizer

yt-synopsize turns a long YouTube video into a clear, structured summary. Paste a video link, and the application extracts the available transcript and uses a Groq-hosted AI model to highlight the main ideas, key takeaways, topics, and notable tools or concepts.

Designed for fast information triage, yt-synopsize was built to cut through long recordings, ads, and filler, and to provide a clear, extensible summarization pipeline. It applies LLM summarization capabilities to turn dense video transcripts into concise, scannable insights for learners, researchers, and developers who want to grasp core ideas without watching every minute.

If you are a developer or builder interested in agentic workflows, LLM pipelines, and practical AI tooling, feel free to explore the codebase, run the test suite, and build on it.


**Live workflow:** YouTube link → transcript extraction → AI summary → readable web interface

## Why This Project Matters

People often need useful information from a video without watching the entire recording. yt-synopsize demonstrates how AI can help reduce that time by transforming spoken content into easy-to-scan text.

This project was built to showcase:

- Practical use of Generative AI
- Integration of external APIs
- A clean full-stack application structure
- Basic testing and error handling
- Environment-variable security for API keys
- A responsive, user-friendly interface

## What the Application Produces

A summary is organized into useful sections:

- **TL;DR** — a short overview of the video
- **Key Takeaways** — the most important ideas and actions
- **Main Topics Covered** — how the discussion is structured
- **Notable Terms or Tools** — frameworks, concepts, or products mentioned

The AI is prompted to remove repeated introductions, advertisements, sponsorship messages, and channel promotion while staying grounded in the transcript.

## Features

- Accepts standard YouTube, shortened, Shorts, and embed URLs
- Extracts available video transcripts
- Generates structured summaries with Groq and LangChain
- Displays results in formatted Markdown
- Provides clear loading, success, and error states
- Includes a modern responsive interface
- Supports direct use from a command-line interface
- Includes automated API and summarizer tests

## Technology Used

| Part | Technology | Purpose |
|---|---|---|
| Backend API | Python, FastAPI | Receives requests and runs the summarization process |
| AI Integration | Groq, LangChain | Generates summaries from transcript text |
| Transcript Access | youtube-transcript-api | Retrieves the video transcript |
| Configuration | python-dotenv | Loads secret settings from an environment file |
| Frontend | HTML, CSS, JavaScript | Provides the browser interface |
| Markdown Rendering | marked.js | Converts the AI response into formatted text |
| Testing | pytest | Verifies important application behavior |

## How It Works

1. The user enters a YouTube video URL in the browser.
2. The frontend sends the URL to the FastAPI backend.
3. The backend extracts the video ID from the URL.
4. `youtube-transcript-api` retrieves the transcript.
5. LangChain sends the transcript to a Groq AI model.
6. The model creates a structured summary.
7. The backend returns the summary and video ID.
8. The browser converts the result from Markdown and displays it clearly.

```mermaid
flowchart LR
    A[YouTube URL] --> B[Web Interface]
    B --> C[FastAPI Backend]
    C --> D[Extract Video ID]
    D --> E[Fetch Transcript]
    E --> F[LangChain + Groq AI]
    F --> G[Structured Summary]
    G --> B
```

## Project Structure

```text
MFP/
├── backend/
│   ├── api.py             # FastAPI backend and API endpoint
│   ├── main.py            # Command-line application
│   ├── summarizer.py      # Groq/LangChain summary chain
│   ├── transcript.py      # YouTube URL and transcript handling
│   └── rag_store.py       # Reserved for future retrieval features
├── frontend/
│   ├── index.html         # Browser page
│   ├── app.js             # API requests and page interactions
│   └── styles.css         # Responsive visual design
├── tests/
│   ├── test_api.py        # API behavior tests
│   ├── test_summarizer.py # Summarizer behavior tests
│   └── test_transcript.py # URL and transcript tests
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
```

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

Keep this file private. It is already excluded by `.gitignore`. Never place API keys directly inside source code or commit them to GitHub.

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

## Author / AI Engineer

**Muhammad Naveed Saleem**

GitHub: [muhammad-naveed-saleem](https://github.com/muhammad-naveed-saleem)

## License
MIT
# yt-synopsize
Contribute
If you would like to contribute bug fixes, improvements, and new features back to yt-synopsize, please take a look at our Contributor's Guide to see how you can participate in this open source project.# yt-video-summarizer
# yt-video-summarizer
# yt-video-summarizer
# yt-video-summarizer
