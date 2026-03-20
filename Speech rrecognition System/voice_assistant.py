import speech_recognition as sr
import pyttsx3
import webbrowser

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

recognizer = sr.Recognizer()

def open_website():
    with sr.Microphone() as source:
        print("Say a website name (example: youtube.com)")
        speak("Please say the website name")

        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)

    try:
        website = recognizer.recognize_google(audio).lower()
        print("You said:", website)

        if "exit" in website:
            speak("Exiting program")
            print("Program exited")
            return False

        if not website.startswith("http"):
            website = "https://www." + website

        speak("Opening " + website)
        webbrowser.open(website)
        return True

    except sr.UnknownValueError:
        print("Could not understand")
        speak("Sorry, I could not understand")
        return True

    except sr.RequestError:
        print("Speech service error")
        speak("Speech service not available")
        return True

if __name__ == "__main__":
    while True:
        if not open_website():
            break
