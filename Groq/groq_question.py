from groq import Groq
from dotenv import load_dotenv
import json
import os
from dotenv import load_dotenv
from groq import Groq
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def groq_ques(notes):
    load_dotenv()
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    with open(BASE_DIR/"question_schema.json", "r", encoding = "utf-8") as file:
        schema = json.load(file)

    with open(BASE_DIR/"question_prompt.txt", "r", encoding = "utf-8") as file:
        prompt = file.read()

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": notes},
        ],
        reasoning_effort="medium",
        response_format={
            "type": "json_schema",
            "json_schema": {"name": "quiz", "strict": True, "schema": schema},
        },
    )

    data = json.loads(response.choices[0].message.content)

    questions = data["questions"][:5]
    score = 0

    for number, q in enumerate(questions, start=1):
        print(f"\nQ{number}. {q['question']}")
        for letter, text in q["options"].items():
            print(f"   {letter}) {text}")

        choice = input("Your answer (A/B/C/D): ").strip().upper()
        while choice not in ["A", "B", "C", "D"]:
            choice = input("Please enter A, B, C or D: ").strip().upper()

        if choice == q["answer"]:
            score += 1
            print("Correct!")
        else:
            correct = q["answer"]
            print(f"Wrong. The answer is {correct}) {q['options'][correct]}")

    print(f"\nYour score: {score}/{len(questions)}")
    return score

# if __name__ == "__main__":
#     notes = """
#     Photosynthesis is the process by which green plants make food using
#     sunlight, water and carbon dioxide. It takes place in the chloroplasts,
#     which contain chlorophyll. Glucose is produced and oxygen is released.
#     """
#     groq_question(notes)



def ask_question(notes):
    load_dotenv()
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    with open(BASE_DIR/"question_prompt2.txt", "r", encoding="utf-8") as file:
        prompt = file.read()

    with open(BASE_DIR/"question_schema2.json", "r", encoding = "utf-8") as file:
        schema = json.load(file)

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": notes},
        ],
        reasoning_effort="low",
        response_format={
            "type": "json_schema",
            "json_schema": {"name": "question", "strict": True, "schema": schema},
        },
    )

    q = json.loads(response.choices[0].message.content)

    text = q['question']
    print(f"\n{q['question']}")
    for letter, text in q["options"].items():
        print(f"   {letter}) {text}")

    choice = input("Your answer (A/B/C/D): ").strip().upper()
    while choice not in ["A", "B", "C", "D"]:
        choice = input("Please enter A, B, C or D: ").strip().upper()

    result = 1 if choice == q["answer"] else 0

    print("Correct!" if result else "Wrong.")
    print(f"Correct answer: {q['answer']}) {q['options'][q['answer']]}")
    print(f"Explanation: {q['explanation']}")

    return {"result": result, "question": text}


def timestamp(fTrans, ques): 
        load_dotenv()
        client = Groq(api_key=os.getenv("GROQ_API_KEY"))

        with open(BASE_DIR/"timestamp_prompt.txt", "r", encoding = "utf-8") as file:
            prompt = file.read()

        user_input = f"Transcript:\n{fTrans}\n\nQuestion:\n{ques}"

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": user_input}
            ],
            reasoning_effort="low"
        )
        print(response.choices[0].message.content.strip())





# if __name__ == "__main__":
    

#     notes = "Photosynthesis takes place in the chloroplasts and releases oxygen."

#     result = ask_question(notes)
    