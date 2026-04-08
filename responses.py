import random

responses = {
    "sad": [
        "I'm really sorry you're feeling this way 💙",
        "That sounds tough. I'm here for you.",
        "You’re not alone. Want to talk more about it?"
    ],
    "happy": [
        "That’s awesome! 😊",
        "I’m really glad to hear that!",
        "Keep enjoying the moment!"
    ],
    "angry": [
        "It’s okay to feel angry sometimes.",
        "Take a deep breath. Want to share what happened?",
        "Let’s try to calm things down together."
    ],
    "anxious": [
        "I understand. Try taking slow deep breaths.",
        "You’re going to be okay 💙",
        "Focus on one small step at a time."
    ],
    "neutral": [
        "Tell me more 🙂",
        "I'm listening.",
        "How are you feeling today?"
    ]
}

def get_response(emotion):
    return random.choice(responses[emotion])