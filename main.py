from summarizer import summarize_transcript
from transcript import extract_video_id, get_transcript

def run_cli()-> None:
    url = input("Enter YouTube Video URL: ").strip()
    video_id = extract_video_id(url)
    if not video_id:
        print("Error: Could not find a valid YouTube video ID in that URL.")
        return

    try :
        print("Fetching transcript...")
        transcript = get_transcript(video_id)
        print("Summarizing transcript...")
        summary = summarize_transcript(transcript)

        print("\nSummary:\n")
        print(summary)
    
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    run_cli()