from flask import Flask, render_template, request, jsonify
from emotion import detect_emotion
from responses import get_response

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")

    emotion = detect_emotion(user_input)
    response = get_response(emotion)

    return jsonify({
        "emotion": emotion,
        "response": response
    })

if __name__ == "__main__":
    app.run(debug=True)