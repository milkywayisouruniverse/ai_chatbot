from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def chatbot_response(user_msg):
    user_msg = user_msg.lower()

    if "hello" in user_msg or "hi" in user_msg:
        return "Hello! 😊 How can I help you?"
    elif "your name" in user_msg:
        return "I’m a Python AI Chatbot 🤖"
    elif "bye" in user_msg:
        return "Goodbye! Have a great day 🌟"
    elif "help" in user_msg:
        return "Sure! Ask me anything."
    else:
        return "Sorry, I didn’t understand that 😅"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_bot_response():
    user_msg = request.json["msg"]
    reply = chatbot_response(user_msg)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
