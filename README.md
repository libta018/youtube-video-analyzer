# 🎥 AI YouTube Video Analyzer

Paste a YouTube link and get detailed notes with timestamps. Built with Streamlit, Agno and Groq.

## Features

- Reads English or Hindi captions and writes the report in the transcript language
- Segment-wise summaries with timestamps
- Splits long transcripts into parts to work within API rate limits
- Video preview, error messages and report download, with automatic retry on rate limits

## How it works

1. Fetch captions with timestamps (`youtube-transcript-api`)
2. Split the transcript into small parts
3. Send each part to `openai/gpt-oss-120b` on Groq through an Agno agent
4. Join the notes into one report

## Why it is useful

- **Students:** revise lectures faster and jump to the needed topic
- **Hindi and English viewers:** get notes from lectures in either language
- **Professionals and creators:** review long talks and tutorials quickly

## Run locally

```bash
git clone https://github.com/libta018/youtube-video-analyzer.git
cd youtube-video-analyzer
pip install -r requirements.txt
streamlit run app.py
```

Create a `.env` file:

```
GROQ_API_KEY=your_key
```

## Project structure

| File | Purpose |
|---|---|
| `app.py` | Streamlit interface |
| `youtube_analyzer.py` | Captions, splitting and AI agent |
| `requirements.txt` | Dependencies |

## Limitations

- Needs Hindi or English captions; it does not watch or listen to the video
- Long videos take several minutes and can hit daily free-plan limits
- YouTube may block caption requests from cloud servers
- AI notes can contain mistakes, so check important points against the video

## Author

Mohammed Talib
