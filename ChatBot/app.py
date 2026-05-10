import difflib
import json
from pathlib import Path

DB_PATH = Path(__file__).with_name("database.json")


def load_db():
    if not DB_PATH.exists():
        write_to_db([])
        return []

    try:
        with DB_PATH.open("r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []


def write_to_db(data):
    with DB_PATH.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)


def find_closest_match(user_input, data):
    questions = [item["question"] for item in data]

    closest_matches = difflib.get_close_matches(
        user_input.lower(),
        [q.lower() for q in questions],
        n=1,
        cutoff=0.6
    )

    if closest_matches:
        matched_question_lower = closest_matches[0]

        for item in data:
            if item["question"].lower() == matched_question_lower:
                return item["answer"]

    print("ChatBot: I don't have an answer for that. Could you please provide the correct answer?")
    correct_answer = input("You: ")

    new_entry = {
        "question": user_input,
        "answer": correct_answer
    }

    data.append(new_entry)
    write_to_db(data)

    print("ChatBot: Thank you! I've learned something new.")
    return correct_answer


def find_answer(user_input):
    data = load_db()
    return find_closest_match(user_input, data)


def chat_bot():
    print("ChatBot: Hello! Ask me anything. Type 'exit' or 'quit' to end the chat.")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("ChatBot: Goodbye!")
            break

        if not user_input:
            print("ChatBot: Please type something.")
            continue

        answer = find_answer(user_input)
        print(f"ChatBot: {answer}")


if __name__ == "__main__":
    chat_bot()