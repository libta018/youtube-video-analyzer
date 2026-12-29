import streamlit as st
from youtube_analyzer import build_youtube_agent, analyze

st.set_page_config(page_title="Youtube Video Analyzer", page_icon="🎥", layout="centered")

st.title("🎥 AI Youtube Video Analyzer")
st.caption("Enter a YouTube link and get a detailed video report")

@st.cache_resource
def get_agent():
    return build_youtube_agent()

agent = get_agent()

video_url = st.text_input("Enter Youtube Video Link")
transcript = st.text_area("Or paste the transcript here (use this if the link does not work)")
button = st.button("Analyze Video", type="primary")

if button:
    if not video_url and not transcript.strip():
        st.warning("Please enter a video link or paste a transcript.")
    else:
        if video_url:
            st.video(video_url)
        with st.spinner("Analyzing video.... long videos take more time"):
            report, error = analyze(agent, video_url, transcript)

        if error:
            st.error(f"Error: {error}")

        if report:
            st.subheader("📋 Analysis Report")
            st.markdown(report)
            st.download_button("Download Report", report, "report.md")
