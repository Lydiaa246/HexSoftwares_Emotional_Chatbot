def detect_emotion(text):
    text = text.lower()

    if any(word in text for word in ["sad", "depressed", "unhappy", "tired"]):
        return "sad"

    elif any(word in text for word in ["happy", "great", "good", "excited"]):
        return "happy"

    elif any(word in text for word in ["angry", "mad", "annoyed"]):
        return "angry"

    elif any(word in text for word in ["anxious", "worried", "nervous"]):
        return "anxious"

    else:
        return "neutral"