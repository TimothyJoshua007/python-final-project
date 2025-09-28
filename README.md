# MindCare Offline – Mental Health Chatbot (CLI)

## Overview

MindCare Offline is a command-line based mental health chatbot designed to provide friendly, empathetic, and supportive conversations. 
The chatbot runs fully offline using a fine-tuned GPT-2 model that has been trained for mental health support contexts. 
In addition to general supportive conversation, the chatbot includes daily mood check-ins, motivational quotes, and mental health tips. 
The goal is to create a simple and accessible application that can be used without an internet connection while still offering meaningful interaction.

---

## Features

- Offline AI chatbot powered by a fine-tuned GPT-2 model (no internet or API key required).
- Supportive and empathetic conversation experience directly in the terminal.
- Daily mood check-ins with automatic logging for personal reflection.
- Randomized motivational quotes and coping tips to encourage positive thinking.
- Conversation history saved locally for review and analysis.
- Lightweight implementation suitable for running on most systems.

---

## Project Structure

```
mindcare-offline/
│
├── chatbot.py                # Main Python script to run the chatbot
├── chat_history.txt          # Auto-generated file containing conversation logs
├── mood_log.txt              # Auto-generated file containing mood tracking data
├── README.md                 # Project documentation
└── GPT-2-fine-tuned-mental-health/   # Directory for the fine-tuned GPT-2 model files
```

---

## Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/mindcare-offline.git
cd mindcare-offline
```

### 2. Install Required Dependencies
```bash
pip install transformers torch
```

### 3. Download the Fine-Tuned Model
- Visit the Hugging Face model repository: 
  [TheCarBun/GPT-2-fine-tuned-mental-health](https://huggingface.co/TheCarBun/GPT-2-fine-tuned-mental-health)
- Download the model files and place them in the `GPT-2-fine-tuned-mental-health/` directory within this project.

---

## Usage

To start the chatbot, run:

```bash
python chatbot.py
```

### Available Commands
- Enter normal text input to chat with the AI.
- Type `tip` to receive a mental health tip.
- Type `quote` to receive an inspirational quote.
- Type `mood` to display your mood tracking statistics (average, highest, and lowest mood scores).
- Type `quit` or `exit` to end the session.

---

## Mood Tracking

At the beginning of each session, the chatbot will ask: 
"How are you feeling today on a scale of 1–10?" (where 1 = very bad, 10 = excellent).

- Responses are saved in `mood_log.txt`.
- Type `mood` at any time during a session to view your mood history summary.

---

## Example Interaction

```
Welcome to MindCare Offline - Your Mental Health Chatbot
Type 'quit' or 'exit' to leave the chat anytime.

Quote for you: "This too shall pass."

How are you feeling today on a scale of 1-10? (1=very bad, 10=excellent)
Your mood (1-10): 6
Thanks. Here is a helpful tip: Remember, it is okay to take breaks and rest.

You: I feel a bit anxious today.
MindCare: I am sorry you are feeling this way. It is natural to feel anxious sometimes. 
Breathing exercises, journaling, or short walks may help you feel calmer.
```

---

## Disclaimer

This chatbot is not a substitute for professional medical or mental health advice. 
It is intended for educational and supportive purposes only. 
If you are experiencing severe distress or a crisis, please seek immediate help from a licensed professional or contact local emergency services.

---

## License

This project is released under the MIT License. 

---

## Contributing

Contributions are welcome. If you would like to improve the responses, add features, or optimize the implementation, please submit a pull request.

---

## Acknowledgements

- Hugging Face Transformers Library
- TheCarBun – GPT-2 Fine-Tuned Mental Health Model
