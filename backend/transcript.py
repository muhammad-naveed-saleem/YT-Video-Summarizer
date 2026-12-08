import re
from youtube_transcript_api import YouTubeTranscriptApi

def extract_video_id(url: str) -> str | None:
    """Return the 11-character YouTube video ID from a URL, or None."""
    pattern = r"(?:v=|youtu\.be/|shorts/|embed/)([0-9A-Za-z_-]{11})"
    match = re.search(pattern, url.strip())
    return match.group(1) if match else None


def get_transcript(video_id: str, languages: list[str] | None = None) -> str:
    """Fetch transcript snippets for a video ID and join them into one string."""
    ytt_api = YouTubeTranscriptApi()
    fetched = ytt_api.fetch(video_id, languages=languages or ["en"])
    return " ".join(snippet.text.strip() for snippet in fetched if snippet.text.strip())    