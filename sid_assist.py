from groq import Groq
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Initialize Groq client (FREE)
client = Groq(api_key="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")  # ← paste your Groq key

# Test connection
print("Testing Groq connection...")
try:
    test_reply = client.chat.completions.create(
        model="llama-3.2-70b-text-preview",
        messages=[{"role": "user", "content": "Say hello"}]
    )
    print(test_reply.choices[0].message.content)
    print("✅ Groq connection working!\n")
except Exception as e:
    print("❌ Connection failed:", e)

# Voice setup
engine = pyttsx3.init()
def speak(text):
    engine.say(text)
    engine.runAndWait()

recognizer = sr.Recognizer()

# Function to ask Groq (like ChatGPT)
def ask_ai(prompt):
    try:
        response = client.chat.completions.create(
            model="llama-3.1-70b-versatile",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except Exception as e:
        print("Error:", e)
        return "Sorry Jayesh, I couldn’t connect right now."

# ---------------- MAIN LOOP ----------------
while True:
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio).lower()
            print("You said:", text)

            if "sid" in text:
                speak("Yes Jayesh?")
                question = text.replace("sid", "").strip()

                if "time" in question:
                    time_now = datetime.datetime.now().strftime("%I:%M %p")
                    speak(f"The time is {time_now}")
                elif "open youtube" in question:
                    webbrowser.open("https://youtube.com")
                    speak("Opening YouTube")
                elif "stop" in question or "bye" in question:
                    speak("Goodbye Jayesh!")
                    break
                else:
                    speak("Let me check that for you...")
                    reply = ask_ai(question)
                    print("Sid:", reply)
                    speak(reply)
        except Exception as e:
            print("Error:", e)
