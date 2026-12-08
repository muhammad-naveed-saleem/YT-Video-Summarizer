from backend.transcript import extract_video_id, get_transcript


class DummySnippet:
    def __init__(self, text: str):
        self.text = text


class DummyYouTubeTranscriptApi:
    def fetch(self, video_id: str, languages=None):
        return [
            DummySnippet("  Hello world  "),
            DummySnippet(""),
            DummySnippet("from Python tests."),
        ]


def test_extract_video_id_valid_urls():
    assert extract_video_id("https://www.youtube.com/watch?v=dQw4w9WgXcQ") == "dQw4w9WgXcQ"
    assert extract_video_id("https://youtu.be/dQw4w9WgXcQ?si=abc") == "dQw4w9WgXcQ"
    assert extract_video_id("https://www.youtube.com/shorts/dQw4w9WgXcQ") == "dQw4w9WgXcQ"


def test_extract_video_id_invalid_url():
    assert extract_video_id("https://www.youtube.com/") is None
    assert extract_video_id("not-a-url") is None


def test_get_transcript_joins_non_empty_snippets(monkeypatch):
    monkeypatch.setattr("backend.transcript.YouTubeTranscriptApi", DummyYouTubeTranscriptApi)
    result = get_transcript("dQw4w9WgXcQ", languages=["en"])
    assert result == "Hello world from Python tests."