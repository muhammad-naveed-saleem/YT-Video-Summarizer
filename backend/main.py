import sys

from dotenv import load_dotenv

from backend.banner import print_banner
from backend.summarizer import summarize_transcript
from backend.transcript import extract_video_id, get_transcript


def main() -> None:
    load_dotenv()

    if sys.stdout.isatty():
        print_banner()

    url = input("Enter YouTube URL: ").strip()
    if not url:
        print("Error: Please enter a YouTube URL.")
        return

    video_id = extract_video_id(url)
    if not video_id:
        print("Error: Invalid YouTube URL.")
        return

    try:
        print("Fetching transcript...")
        transcript = get_transcript(video_id, languages=["en"])

        print("Generating summary...")
        summary = summarize_transcript(transcript)

        print("\n" + "=" * 60 + "\n")
        print(summary)
    except Exception as exc:
        print(f"Error: {exc}")


if __name__ == "__main__":
    main()