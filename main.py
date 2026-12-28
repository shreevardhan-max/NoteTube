import json
from urllib.parse import urlparse
from pathlib import Path
from urllib.parse import parse_qs
from youtube_transcript_api import YouTubeTranscriptApi
from Gemini.gemini_api import gemini_transcript
from Groq.groq_api import groq_text, groq_mcq
# from Groq.groq_question import groq_ques, ask_question, timestamp

class NoteTube:
    def __init__(self):
        self.theChoice = ""
        self.video_url = ""  #done
        self.transcripts = ""
        self.notes = ""


    def intro(self):
        print("NoteTube\n")
        print("NoteTube is a Python-based CLI application that extracts\n"
                "transcripts from YouTube videos and uses AI models like\n"
                "Google Gemini and Groq to transform them into structured,\n"
                "easy-to-understand notes in text format.")
        

    def getURL(self):
        self.video_url = input("Enter the URL: ")

    def getTrasncripts(self):
        self.transcripts = gemini_transcript(self.video_url)

    def getNotes(self):
        self.notes = groq_text(self.transcripts)

    def getQues(self):
        score= 0
        ques = 0
        while True:
            t = input("Do you want to answer a question(y/n): ").strip().lower()
            if t == 'y':
                ques = ques + 1
                a = groq_mcq(self.transcripts)
                if a == 1:
                    score = score + 1
            else:
                print(f"{score}/{ques}")
                break

    def run(self):
        self.intro()
        self.getURL()
        self.getTrasncripts()
        self.getNotes()
        self.getQues()



if __name__ == "__main__":
    app = NoteTube()
    app.run()