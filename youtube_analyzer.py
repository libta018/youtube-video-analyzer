import time
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.groq import Groq
from agno.run.base import RunStatus
from agno.tools.youtube import YouTubeTools

# Load GROQ_API_KEY from the .env file
load_dotenv()


# Step 1: Create the AI agent
def build_youtube_agent():
    return Agent(
        model=Groq(id="openai/gpt-oss-120b", max_tokens=2500),
        instructions="""
            You are an expert YouTube video analyst.
            Always write in simple English, even if the transcript is in Hindi.
            Use only the transcript. Do not guess anything.
            Give headings, timestamps, a detailed summary and key points.
        """,
        markdown=True,
    )


# Step 2: Get video captions with timestamps
def get_captions(url):
    tools = YouTubeTools(languages=["en", "hi"])
    return tools.get_video_timestamps(url)


# Step 3: Split long text into small parts
def split_text(text, size=5000):
    parts = []
    part = ""
    for line in text.split("\n"):
        if part and len(part) + len(line) > size:
            parts.append(part)
            part = ""
        part += line + "\n"
    parts.append(part)
    return parts


# Step 4: Ask the AI, wait 60 seconds if the rate limit is reached
def ask_ai(agent, part):
    for attempt in range(4):
        response = agent.run(f"Make detailed notes in English of this video part:\n{part}")
        if response.status != RunStatus.error or "rate_limit" not in str(response.content):
            break
        time.sleep(60)
    return response


# Step 5: Join all parts into one report
def analyze(agent, url, transcript=""):
    # Use the pasted transcript, otherwise get captions from YouTube
    captions = transcript.strip() or get_captions(url)
    if captions.startswith(("Error", "No ")):
        return None, captions          # (report, error)

    parts = split_text(captions)
    report = ""
    for number, part in enumerate(parts, start=1):
        print(f"Part {number}/{len(parts)}")
        response = ask_ai(agent, part)

        if response.status == RunStatus.error:
            return report or None, response.content

        report += response.content + "\n\n"
        if number < len(parts):
            time.sleep(60)             # wait because of the per-minute limit

    return report, None
