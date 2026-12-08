from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.summarizer import summarize_transcript
from backend.transcript import extract_video_id, get_transcript

app = FastAPI(title="yt-synopsize")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class SummarizeRequest(BaseModel):
    url: str
    languages: list[str] = ["en"]


@app.post("/api/summarize")
def summarize_video(payload: SummarizeRequest):
    video_id = extract_video_id(payload.url)
    if not video_id:
        raise HTTPException(status_code=400, detail="Invalid YouTube URL.")

    try:
        transcript = get_transcript(video_id, languages=payload.languages)
        summary = summarize_transcript(transcript)
        return {"video_id": video_id, "summary": summary}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))