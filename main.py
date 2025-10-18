import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.clock import mainthread
from threading import Thread

engine = pyttsx3.init()
recognizer = sr.Recognizer()

def speak(text):
    engine.say(text)
    engine.runAndWait()

class SidApp(App):
    def build(self):
        self.title = "Sid - Your AI Assistant"
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)

        self.label = Label(text="🎤 Tap below and say 'Hey Sid'", font_size=22)
        self.button = Button(text="🎙️ Talk to Sid", font_size=22, on_press=self.start_listening)

        layout.add_widget(self.label)
        layout.add_widget(self.button)
        return layout

    def start_listening(self, instance):
        self.label.text = "Listening..."
        self.button.disabled = True
        Thread(target=self.listen_in_background, daemon=True).start()

    @mainthread
    def update_label(self, text):
        self.label.text = text
        self.button.disabled = False

    def listen_in_background(self):
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=1)
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
                text = recognizer.recognize_google(audio).lower()
                print("You said:", text)
                self.handle_command(text)
        except sr.WaitTimeoutError:
            self.update_label("⏰ No speech detected, try again.")
        except Exception as e:
            print("Error:", e)
            self.update_label("⚠️ Couldn't hear properly, please retry.")

    def handle_command(self, text):
        if "sid" in text:
            self.update_label(f"You said: {text}")
            speak("Hey Jayesh, what's up!")

            if "time" in text:
                time_now = datetime.datetime.now().strftime("%I:%M %p")
                reply = f"The time is {time_now}"
                speak(reply)
                self.update_label(reply)

            elif "open youtube" in text:
                webbrowser.open("https://youtube.com")
                speak("Opening YouTube.")
                self.update_label("Opening YouTube...")

            elif "stop" in text or "bye" in text:
                speak("Goodbye Jayesh!")
                self.update_label("👋 Goodbye Jayesh!")

            else:
                reply = "Let me check that for you..."
                speak(reply)
                self.update_label(reply)

        else:
            self.update_label("Please say 'Hey Sid' first.")

if __name__ == "__main__":
    SidApp().run()
