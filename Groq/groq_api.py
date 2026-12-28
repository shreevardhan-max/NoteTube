
import os
import json
from pathlib import Path

from groq import Groq
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=API_KEY)


def groq_text(data):

    prompt_path = BASE_DIR / "prompt.txt"

    with open(prompt_path, "r", encoding="utf-8") as file:
        prompt = file.read()

    transcript_json = json.dumps(data, ensure_ascii=False)

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": prompt
            },
            {
                "role": "user",
                "content": (
                    "Generate detailed notes from this "
                    "timestamped transcript:\n\n"
                    + transcript_json
                )
            }
        ],
        temperature=0.3,
        max_completion_tokens=4096
    )

    notes = response.choices[0].message.content

    if not notes:
        raise RuntimeError("Groq returned an empty response")

    output_path = BASE_DIR / "notes.txt"

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(notes)

    return notes


def groq_mcq(data):

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": """
                You are an expert quiz generator.

                Generate exactly ONE multiple-choice question
                based on the provided timestamped transcript.

                Rules:
                1. Generate one meaningful question.
                2. Provide exactly four options: A, B, C and D.
                3. Only one option must be correct.
                4. Make incorrect options plausible.
                5. Base the question entirely on the transcript.
                6. Provide an explanation for the correct answer.
                7. Identify the relevant transcript timestamp.
                8. Use the exact start_time and end_time from
                   the relevant transcript segment.
                """
            },
            {
                "role": "user",
                "content": json.dumps(data, ensure_ascii=False)
            }
        ],
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "mcq_question",
                "strict": True,
                "schema": {
                    "type": "object",
                    "properties": {
                        "question": {"type": "string"},
                        "options": {
                            "type": "object",
                            "properties": {
                                "A": {"type": "string"},
                                "B": {"type": "string"},
                                "C": {"type": "string"},
                                "D": {"type": "string"}
                            },
                            "required": ["A", "B", "C", "D"],
                            "additionalProperties": False
                        },
                        "answer": {
                            "type": "string",
                            "enum": ["A", "B", "C", "D"]
                        },
                        "explanation": {"type": "string"},
                        "start_time": {"type": "string"},
                        "end_time": {"type": "string"}
                    },
                    "required": [
                        "question",
                        "options",
                        "answer",
                        "explanation",
                        "start_time",
                        "end_time"
                    ],
                    "additionalProperties": False
                }
            }
        },
        reasoning_effort="low",
        reasoning_format="hidden"
    )

    mcq = json.loads(response.choices[0].message.content)

    print("\n" + "=" * 50)
    print("                 MCQ QUESTION")
    print("=" * 50)

    print("\n" + mcq["question"] + "\n")

    for option, text in mcq["options"].items():
        print(f"{option}. {text}")

    while True:
        user_answer = input("\nEnter your answer (A/B/C/D): ").strip().upper()

        if user_answer in ["A", "B", "C", "D"]:
            break

        print("Please enter A, B, C or D.")

    if user_answer == mcq["answer"]:
        print("\nCorrect answer!")
        score = 1
    else:
        print("\nIncorrect answer!")
        score = 0

    print(
        f"\nCorrect option: {mcq['answer']}. "
        f"{mcq['options'][mcq['answer']]}"
    )

    print("\nExplanation:")
    print(mcq["explanation"])

    print(
        f"\nRelevant video timestamp: "
        f"{mcq['start_time']} - {mcq['end_time']}"
    )

    print("\n" + "=" * 50)

    return score
    