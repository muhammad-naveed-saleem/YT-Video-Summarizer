import pytest
from backend.summarizer import summarize_transcript


class DummyChain:
    def invoke(self, inputs: dict):
        class Response:
            content = f"Summary of: {inputs['transcript'][:20]}"
        return Response()


def test_summarize_transcript_rejects_empty_text():
    with pytest.raises(ValueError):
        summarize_transcript("   ")


def test_summarize_transcript_returns_content(monkeypatch):
    monkeypatch.setattr("backend.summarizer.build_summarizer_chain", lambda: DummyChain())
    output = summarize_transcript("Python testing makes code safer.")
    assert output == "Summary of: Python testing makes"