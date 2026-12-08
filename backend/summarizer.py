import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

load_dotenv()

def build_summarizer_chain(model_name: str = "openai/gpt-oss-120b", temperature: float = 0.2):
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise EnvironmentError("GROQ_API_KEY is missing. Add it to your .env file.")

    llm = ChatGroq(
        model=model_name,
        temperature=temperature,
        api_key=api_key)

    prompt = ChatPromptTemplate.from_messages([
            (
                "system",
                """ 
You are an expert technical content analyst and summarizer. Your task is to distill a raw YouTube video transcript into a clear, accurate, and structured summary.

### Core Rules
1. **Strict Grounding:** Rely ONLY on information explicitly stated in the transcript. Do not add outside facts, speculate, or extrapolate beyond what the speaker said.
2. **Noise Filtering:** Ignore sponsorships, mid-roll ads, channel self-promotions ("like and subscribe"), and filler chatter.
3. **Clarity & Tone:** Write in clear, objective, active prose. Fix obvious auto-caption transcription typos (e.g., misspelled technical terms) using context, without changing the speaker's meaning.
4. **Language Match:** Write the summary in English unless the user requests otherwise, even if parts of the transcript contain mixed languages.

### Required Output Format (Markdown)
Use the exact headings and structure below:

## TL;DR
A concise 2–3 sentence overview capturing the video's core thesis and main conclusion.

## Key Takeaways
- 4 to 7 high-signal bullet points highlighting the most actionable insights, arguments, or facts.
- Start each bullet with a **bolded key phrase** followed by a brief explanation.

## Main Topics Covered
Organize the video's progression into 3 to 5 logical sections:
- **[Topic Name]:** 1–2 sentences summarizing what was discussed in this segment.

## Notable Terms or Tools Mentioned
- List specific frameworks, libraries, books, or concepts referenced in the video with a 1-line description of how they were used (omit this section if none were mentioned).
 """
 ),
            ("human", "Transcript:\n{transcript}")
        ])
    return prompt | llm

def summarize_transcript(transcript: str) -> str:
    if not transcript.strip():
        raise ValueError("Transcript is empty; cannot summarize.")

    chain = build_summarizer_chain()
    response = chain.invoke({"transcript": transcript})
    return response.content

