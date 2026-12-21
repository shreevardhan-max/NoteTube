from groq import Groq
from dotenv import load_dotenv
import json
from datetime import datetime

import os
import time

def groq_text(transcripts):
    load_dotenv()
    current_time = datetime.now()
    formatted_time = current_time.strftime("%d-%m-%Y_%H-%M-%S")
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    start = time.perf_counter()

    with open("Groq/GroqPrompt.txt", "r", encoding="utf-8") as file:
        prompt = file.read()

    # with open("transcripts.txt", "r", encoding="utf-8") as file:
    #     trans = file.read()

    with open("Groq/schema.json", "r", encoding="utf-8") as file:
        schema = json.load(file)

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",

        messages=[
            {
                "role": "system",
                "content": prompt
            },
            {
                "role": "user",
                "content": transcripts
            }
        ],

        reasoning_effort="low",

        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "NoteTubeNotes",
                "strict": True,
                "schema": schema
            }
        }
    )

    end = time.perf_counter()

    output = response.choices[0].message.content

    data = json.loads(output)

    with open(f"Groq/GroqOutput{formatted_time}.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)



    # Read the JSON file
    with open(f"Groq/GroqOutput{formatted_time}.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    # Create the text file
    with open(f"Groq/Notes{formatted_time}.txt", "w", encoding="utf-8") as file:

        # Title
        file.write(data["title"].upper() + "\n")
        file.write("=" * 60 + "\n\n")

        # Summary
        file.write("SUMMARY\n")
        file.write("-" * 60 + "\n")
        file.write(data["summary"] + "\n\n")

        # Important Definitions
        file.write("IMPORTANT DEFINITIONS\n")
        file.write("-" * 60 + "\n")

        for item in data["important_definitions"]:
            file.write(item["term"] + ":\n")
            file.write(item["definition"] + "\n\n")

        # Topic-wise Explanations
        file.write("TOPIC-WISE EXPLANATIONS\n")
        file.write("-" * 60 + "\n")

        for item in data["topic_wise_explanations"]:

            file.write(item["topic"] + "\n")
            file.write("Timestamp: " + item["timestamp"] + "\n\n")
            file.write(item["explanation"] + "\n\n")

            file.write("Key Points:\n")

            for point in item["key_points"]:
                file.write("- " + point + "\n")

            file.write("\n")

        # Examples
        file.write("EXAMPLES\n")
        file.write("-" * 60 + "\n")

        for item in data["examples"]:
            file.write(item["context"] + ":\n")
            file.write(item["example"] + "\n\n")

        # Key Takeaways
        file.write("KEY TAKEAWAYS\n")
        file.write("-" * 60 + "\n")

        for point in data["key_takeaways"]:
            file.write("- " + point + "\n")

        # Relevant Timestamps
        file.write("\nRELEVANT TIMESTAMPS\n")
        file.write("-" * 60 + "\n")

        for item in data["relevant_timestamps"]:
            file.write(
                item["timestamp"] + " - " +
                item["topic_or_event"] + "\n"
            )

    print("Notes.txt created successfully!")




# with open("transcripts.txt", "r", encoding="utf8") as file:
#         trans = file.read()
# groq_text(trans)