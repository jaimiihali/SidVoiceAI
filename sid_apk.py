from flask import Flask, request, jsonify
import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return {"message": "🧠 Sid API is running!"}

@app.route('/ask', methods=['POST'])
def ask_sid():
    data = request.get_json()
    user_input = data.get("message", "").lower()
    response = "Sorry, I didn't understand that."

    if "sid" in user_input:
        if "time" in user_input:
            time_now = datetime.datetime.now().strftime("%I:%M %p")
            response = f"The time is {time_now}"
        elif "open youtube" in user_input:
            response = "Opening YouTube for you."
        elif "hello" in user_input:
            response = "Hey Jayesh, what's up!"
        elif "bye" in user_input:
            response = "Goodbye Jayesh!"
        else:
            response = "Let me check that for you..."
    else:
        response = "Please say 'Hey Sid' first."

    return jsonify({"reply": response})

if __name__ == '__main__':
    app.run(debug=True)
