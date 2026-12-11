import pyttsx3
import speech_recognition as sr
import datetime
import time

def Speak(text):
    rate = 150  
    engine = pyttsx3.init()
    engine.setProperty('rate', rate)
    voices = engine.getProperty('voices')  
    engine.setProperty('voice', voices[0].id)  
    engine.say(text)
    engine.runAndWait()

r = sr.Recognizer()
keywords = ["jarvis", 
            "hey jarvis", 
            "hello jarvis", 
            "hi jarvis", 
            "jarvis wake up", 
            "wake up jarvis", 
            "jarvis are you there", 
            "jarvis are you awake",  
            "jarvis are you online", 
            "yo jarvis"]
source = sr.Microphone()

with source as audio_source:
    print("Calibrating microphone for ambient noise... please stay quiet.")
    r.adjust_for_ambient_noise(audio_source, duration=2)
print("Calibration done. Ready.")


def handle_command(data):
     if "how are you" in data:
        Speak("I'm doing fabulous, Ma'am. How about you?")
     elif "i am doing good" in data or "doing good" in data:
        Speak("That's great to hear. How can I assist you today?")
     elif "doing bad" in data:
        Speak("I'm sorry to hear that. Is there anything I can do to help?")
     elif "what time is it" in data:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        Speak(f"The current time is {current_time}.")
     elif "what is the date today" in data or "what's the date" in data:
        current_date = datetime.datetime.now().strftime("%B %d, %Y")
        Speak(f"Today's date is {current_date}.")
     elif "exit" in data or "quit" in data or "go to sleep" in data:
        Speak("Goodbye! Have a great day.")
        return "stop"
     elif "thank you" in data:
        Speak("You're welcome! If you need anything else, just let me know.")
     elif "who are you" in data:
        Speak("I am Jarvis, your personal assistant. How can I help you today?")
     elif "open google" in data:
        Speak("Opening Google.")
        import webbrowser
        webbrowser.open("https://www.google.com")
     elif "open youtube" in data:
        Speak("Opening YouTube.")
        import webbrowser
        webbrowser.open("https://www.youtube.com")
     elif "open calculator" in data:
        Speak("Opening Calculator.")
        import subprocess
        subprocess.Popen('calc.exe')
     elif "open notepad" in data:
        Speak("Opening Notepad.")
        import subprocess
        subprocess.Popen('notepad.exe')
     else:
        Speak("I'm sorry, I didn't catch that. Could you please repeat?")
     return "continue"


def listen_once(prompt_print):
    with source as audio_source:
        print(prompt_print)
        audio = r.listen(audio_source)
    try:
        data = r.recognize_google(audio).lower()
        print(f"You said: {data}")
        return data
    except sr.UnknownValueError:
        print("Jarvis did not understand that.")
        return None
    except sr.RequestError as e:
        print(f"Could not request results from Google Speech Recognition service; {e}")
        return None

running = True

while running:
    data = listen_once("Listening for wake word...")

    if data and any(keyword in data for keyword in keywords):
        Speak("Yes, how can I assist you?")

        while True:
            command_data = listen_once("Listening for your command...")
            if command_data is None:
                Speak("Sorry, I didn't catch that. Could you repeat?")
                continue

            result = handle_command(command_data)

            if result == "sleep":
                break  
            elif result == "stop":
                running = False  
                break            