import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

engine = pyttsx3.init()
engine.setProperty('rate', 155)

def speak(text):
    print("ASSISTANT:", text)
    engine.say(text)
    engine.runAndWait()

def listen_once():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Speak now...")
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        print("You said:", text)
        return text.lower()
    except:
        return ""

while True:
    input("\nPress ENTER to speak...")
    command = listen_once()

    if not command:
        speak("I did not hear anything")
        continue

    # TIME
    if "time" in command:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak("The current time is " + now)

    # DATE
    elif "date" in command or "today" in command:
        today = datetime.datetime.now().strftime("%d %B %Y")
        speak("Today's date is " + today)

    # SEARCH
    elif command.startswith("what") or command.startswith("who") or "search" in command:
        speak("Searching on Google")
        webbrowser.open("https://www.google.com/search?q=" + command)

    # EXIT
    elif "stop" in command or "exit" in command:
        speak("Goodbye")
        break

    else:
        speak("Command not recognized")
