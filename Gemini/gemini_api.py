from google import genai
from dotenv import load_dotenv
import os
import json
from datetime import datetime

def gemini_text(transcripts):
    load_dotenv()

    current_time = datetime.now()
    formatted_time = current_time.strftime("%d-%m-%Y_%H-%M-%S")
    client = genai.Client(
        api_key=os.getenv("GEMINI_API_KEY")
    )

    with open("Gemini/GeminiPrompt.txt", "r", encoding="utf-8") as file:
        content = file.read()
    # with open("transcripts.txt", "r", encoding="utf-8") as file:
    #     trans = file.read()
    with open("Gemini/notes_schema.json", "r", encoding="utf-8") as file:
        schema = json.load(file)

    response = client.interactions.create(
        model="gemini-3.8-flash",
        input=content + "\n\n" + transcripts,
        generation_config={
            "thinking_level": "low"
        },
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": schema
        }
    )


    data = json.loads(response.output_text)

    with open(f"Gemini/GeminiOutput_{formatted_time}.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)





    output = response.output_text.strip()

    output = output.removeprefix("```json")
    output = output.removesuffix("```")

    data = json.loads(output.strip())


    with open(f"Gemini/GeminiOutput_{formatted_time}.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    text = data["title"] + "\n\n"

    # Summary
    text += "SUMMARY\n\n"
    text += data["summary"] + "\n\n"

    # Important definitions
    text += "IMPORTANT DEFINITIONS\n\n"

    for item in data["important_definitions"]:
        text += item["term"] + ":\n"
        text += item["definition"] + "\n\n"

    # Topic-wise explanations
    text += "TOPIC-WISE EXPLANATIONS\n\n"

    for item in data["topic_wise_explanations"]:
        text += item["topic"] + "\n"
        text += item["timestamp"] + "\n"
        text += item["explanation"] + "\n\n"

        for point in item["key_points"]:
            text += "- " + point + "\n"

        text += "\n"

    # Examples
    text += "EXAMPLES\n\n"

    for item in data["examples"]:
        text += item["context"] + "\n"
        text += item["example"] + "\n\n"

    # Key takeaways
    text += "KEY TAKEAWAYS\n\n"

    for point in data["key_takeaways"]:
        text += "- " + point + "\n"

    # Relevant timestamps
    text += "\nRELEVANT TIMESTAMPS\n\n"

    for item in data["relevant_timestamps"]:
        text += item["timestamp"] + " - "
        text += item["topic_or_event"] + "\n"

    with open(f"Gemini/GeminiOutput_{formatted_time}.txt", "w", encoding="utf-8") as file:
        file.write(text)


    
# with open("transcripts.txt", "r", encoding="utf8") as file:
#         trans = file.read()

# gemini_text(trans)