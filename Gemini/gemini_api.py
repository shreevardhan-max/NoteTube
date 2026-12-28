import os
import json
from pathlib import Path
from google import genai
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY)


def gemini_transcript(youtube_url):

    with open(BASE_DIR / "prompt.txt", "r", encoding="utf-8") as file:
        prompt = file.read()

    with open(BASE_DIR / "schema.json", "r", encoding="utf-8") as file:
        schema = json.load(file)

    response = client.interactions.create(
        model="gemini-helium",
        input=[
            {
                "type": "video",
                "uri": youtube_url,
                "processing": {
                    "type": "static",
                    "content_layers": ["transcript"]
                }
            },
            {
                "type": "text",
                "text": prompt
            }
        ],
        response_format=schema
    )

    data = json.loads(response.output_text)

    output_path = BASE_DIR / "gemini_transcript.json"

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    return data


# if __name__ == "__main__":
#     url = "https://www.youtube.com/watch?v=LQjMiajMBNo"
#     t = gemini_transcript(url)
#     print(t)