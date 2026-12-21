import json
from urllib.parse import urlparse
from pathlib import Path
from urllib.parse import parse_qs
from youtube_transcript_api import YouTubeTranscriptApi
from Gemini.gemini_api import gemini_text
from Groq.groq_api import groq_text

class NoteTube:
    def __init__(self):
        self.theChoice = ""
        self.video_url = ""  #done
        self.video_id = ""   #done
        self.ai_provider = ""  #done
        self.transcript = ""  #done
        self.transcript_text = "" #done
        self.ai_response = None
        self.output_text = ""

    def intro(self):
        print("NoteTube")
        print("NoteTube is a Python-based CLI application that extracts\n"
                "transcripts from YouTube videos and uses AI models like\n"
                "Google Gemini and Groq to transform them into structured,\n"
                "easy-to-understand notes in text format.")
        

    def getURL(self):
        self.video_url = input("Enter the URL: ")

    def chooseAI(self):
        self.ai_provider = input("1.Gemini\n2.Groq\nSelect the AI model you wanna use: ")

    def getID(self):
        parsed_url = urlparse(self.video_url)
        if parsed_url.hostname in ["www.youtube.com", "youtube.com"]:
            query = parse_qs(parsed_url.query)
            self.video_id = query.get("v", [None])[0]

        print("working on extracting the video ID")

    def extract_transcript(self):
        # theID = extract_id(Turl)
        dlink = YouTubeTranscriptApi()
        fetched_T = dlink.fetch(self.video_id)
        self.transcript = fetched_T

        print("Extracting the transcript")

    def process_trans(self):
        text = " ".join(i.text for i in self.transcript )
        self.transcript_text = text

        print("Processing Transcript")

    def toAI(self):
        if self.ai_provider == "1":
            gemini_text(self.transcript_text)
        elif self.ai_provider == "2":
            groq_text(self.transcript_text)
        print("Generating notes")

    def run(self):
        self.intro()
        while True:
            print("1. To get notes")
            print("2. Exit")
            choice =  input("Select: ")
            if choice == "1":
                self.getURL()
                self.chooseAI()
                self.getID()
                self.extract_transcript()
                self.process_trans()
                self.toAI()
            else: 
                break

if __name__ == "__main__":
    app = NoteTube()
    app.run()