import json
import random
import nltk
from nltk.tokenize import word_tokenize

nltk.download('punkt')

with open("intents.json", "r", encoding="utf-8") as file:
    data = json.load(file)


def get_response(user_input):
    tokens = word_tokenize(user_input.lower())

    for intent in data["intents"]:
        for pattern in intent["patterns"]:
            pattern_tokens = word_tokenize(pattern)
            if any(word in tokens for word in pattern_tokens):
                return random.choice(intent["responses"])

    return "Samajh nahi aaya bhai 😅 thoda aur clear bol"

print("🤖 Chatbot: Bhai start kar, 'bye' likh ke exit")

while True:
    user = input("You: ")
    reply = get_response(user)
    print("🤖 Chatbot:", reply)

    if user.lower() in ["bye", "goodbye"]:
        break
