from urllib.parse import urlparse
from pathlib import Path
from urllib.parse import parse_qs
from youtube_transcript_api import YouTubeTranscriptApi
from Gemini.gemini_api import gemini_text
from Groq.groq_api import groq_text


with open("transcripts.txt", "r", encoding="utf8") as file:
    text = file.read()
groq_text(text)

