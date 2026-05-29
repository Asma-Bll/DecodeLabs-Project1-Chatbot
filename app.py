from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)


def chatbot_response(user_input):

    user_input = user_input.lower()

    greetings = ["hello", "hi", "hey"]

    if user_input in greetings:
        return "Hello! Nice to meet you."

    elif "how are you" in user_input:
        return "I'm doing great!"

    elif "your name" in user_input:
        return "My name is DecodeBot."

    elif "time" in user_input:
        return f"Current time: {datetime.now().strftime('%H:%M:%S')}"

    elif "date" in user_input:
        return f"Today: {datetime.now().strftime('%d/%m/%Y')}"

    elif "python" in user_input:
        return "Python is awesome for AI!"

    elif "ai" in user_input:
        return "AI simulates human intelligence."

    elif user_input in ["bye", "exit"]:
        return "Goodbye!"

    else:
        return "Sorry, I don't understand."


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get_response", methods=["POST"])
def get_response():

    user_message = request.json["message"]

    response = chatbot_response(user_message)

    return jsonify({
        "response": response
    })


if __name__ == "__main__":
    app.run(debug=True)