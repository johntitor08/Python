import difflib
import json
from pathlib import Path

DB_PATH = Path(__file__).with_name("database.json")

def upload_db():
    with DB_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)

def write_to_db(data):
    with DB_PATH.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)

def find_closest_match(user_input, data):
    questions = [item["question"] for item in data]
    closest_matches = difflib.get_close_matches(user_input, questions, n=1, cutoff=0.6)

    if closest_matches:
        for item in data:
            if item["question"] == closest_matches[0]:
                return item["answer"]

    print("ChatBot: I don't have an answer for that. Could you please provide the correct answer?")
    correct_answer = input("You: ")
    new_entry = {"question": user_input, "answer": correct_answer}
    data.append(new_entry)
    write_to_db(data)
    print("ChatBot: Thank you! I've learned something new.")
    return correct_answer

def find_answer(user_input):
    data = upload_db()
    return find_closest_match(user_input, data)

def chat_bot():
    print("ChatBot: Hello! Ask me anything. Type 'exit' or 'quit' to end the chat.")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            print("ChatBot: Goodbye!")
            break

        answer = find_answer(user_input)
        print(f"ChatBot: {answer}")

if __name__ == "__main__":
    chat_bot()
