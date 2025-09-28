import torch
from transformers import GPT2LMHeadModel, GPT2Tokenizer
import random
from datetime import datetime

# Load the fine-tuned model and tokenizer
model_name = "./GPT-2-fine-tuned-mental-health"  # Path to the downloaded model
tokenizer = GPT2Tokenizer.from_pretrained(model_name)
model = GPT2LMHeadModel.from_pretrained(model_name)

# Set the model to evaluation mode
model.eval()

# Encouraging tips and quotes
tips = [
    "Take deep breaths. Inhale slowly, then exhale.",
    "Remember, it's okay to take breaks and rest.",
    "Write down your thoughts; it helps clear your mind.",
    "Go for a short walk or do light exercise.",
    "Talk to someone you trust about how you feel."
]

quotes = [
    "“You are braver than you believe, stronger than you seem, and smarter than you think.” – A.A. Milne",
    "“This too shall pass.”",
    "“Be gentle with yourself, you're doing the best you can.”",
    "“Happiness can be found even in the darkest of times, if one only remembers to turn on the light.” – J.K. Rowling"
]

def generate_response(prompt):
    inputs = tokenizer.encode(prompt, return_tensors="pt")
    outputs = model.generate(inputs, max_length=150, num_return_sequences=1, no_repeat_ngram_size=2, temperature=0.7)
    response = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return response[len(prompt):].strip()

def log_conversation(user_input, ai_response):
    with open("chat_history.txt", "a", encoding="utf-8") as f:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{timestamp}] You: {user_input}\n")
        f.write(f"[{timestamp}] MindCare: {ai_response}\n")

def ask_mood():
    print("\nHow are you feeling today on a scale of 1-10? (1=very bad, 10=excellent)")
    while True:
        mood = input("Your mood (1-10): ").strip()
        if mood.isdigit() and 1 <= int(mood) <= 10:
            with open("mood_log.txt", "a", encoding="utf-8") as f:
                timestamp = datetime.now().strftime("%Y-%m-%d")
                f.write(f"[{timestamp}] Mood: {mood}\n")
            print(f"Thanks! Here's an encouraging tip for you: 💡 {random.choice(tips)}\n")
            break
        else:
            print("Please enter a number between 1 and 10.")

def show_mood_summary():
    if not os.path.exists("mood_log.txt"):
        print("No mood data yet.")
        return

    with open("mood_log.txt", "r", encoding="utf-8") as f:
        moods = [int(line.strip().split(": ")[1]) for line in f if line.strip()]
    if moods:
        avg_mood = sum(moods) / len(moods)
        print(f"Your average mood: {avg_mood:.1f}/10")
        print(f"Highest mood: {max(moods)}, Lowest mood: {min(moods)}\n")
    else:
        print("No mood data yet.")

def show_random_quote():
    print(f"Quote for you: {random.choice(quotes)}\n")

def main():
    print("Welcome to MindCare Offline - Your Mental Health Chatbot 💚")
    print("Type 'quit' or 'exit' to leave the chat anytime.\n")

    show_random_quote()
    ask_mood()
    show_mood_summary()

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ["quit", "exit"]:
            print("MindCare: Take care! Remember, you are never alone. 💛")
            break
        elif user_input.lower() == "tip":
            print(f"{random.choice(tips)}\n")
            continue
        elif user_input.lower() == "quote":
            show_random_quote()
            continue
        elif user_input.lower() == "mood":
            show_mood_summary()
            continue

        ai_response = generate_response(user_input)
        print(f"MindCare: {ai_response}\n")
        log_conversation(user_input, ai_response)

if __name__ == "__main__":
    main()
