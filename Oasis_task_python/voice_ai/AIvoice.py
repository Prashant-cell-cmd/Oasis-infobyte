import pyttsx3
import speech_recognition as sr
import webbrowser
import datetime
import pyjokes


def sptext():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio)

        print("You said:", query)
        return query.lower()

    except sr.UnknownValueError:
        print("Sorry, I could not understand your voice.")
        speechtx("Sorry, I could not understand you.")
        return ""

    except sr.RequestError:
        print("Speech Recognition service is unavailable.")
        speechtx("Speech recognition service is unavailable.")
        return ""


def speechtx(x):
    engine = pyttsx3.init()

    voices = engine.getProperty("voices")

    if len(voices) > 1:
        engine.setProperty("voice", voices[1].id)

    engine.setProperty("rate", 150)

    engine.say(x)
    engine.runAndWait()


if __name__ == "__main__":

    speechtx("Hello, I am Peter. How can I help you?")

    while True:

        data1 = sptext()

        if data1 == "":
            continue

        # Greeting
        if "hello" in data1 or "hi" in data1:
            response = "Hello! How can I help you?"
            print(response)
            speechtx(response)

        # Name
        elif "what is your name" in data1:
            response = "My name is Peter."
            print(response)
            speechtx(response)

        # Age
        elif "how old are you" in data1:
            response = "I am two years old."
            print(response)
            speechtx(response)

        # Time
        elif "what is the time" in data1 or "what time is it" in data1:
            current_time = datetime.datetime.now().strftime("%I:%M %p")

            print(current_time)
            speechtx("The current time is " + current_time)

        # Date
        elif "what is the date" in data1 or "today's date" in data1:
            current_date = datetime.datetime.now().strftime("%d %B %Y")

            print(current_date)
            speechtx("Today's date is " + current_date)

        # Web Search
        elif "search" in data1:
            search_query = data1.replace("search", "").strip()

            if search_query:
                response = "Searching for " + search_query
                print(response)
                speechtx(response)

                url = "https://www.google.com/search?q=" + search_query.replace(" ", "+")
                webbrowser.open(url)

            else:
                speechtx("Please tell me what you want to search.")

        # YouTube
        elif "youtube" in data1:
            print("Opening YouTube...")
            speechtx("Opening YouTube.")
            webbrowser.open("https://www.youtube.com/")

        # Joke
        elif "joke" in data1:
            joke_1 = pyjokes.get_joke(
                language="en",
                category="neutral"
            )

            print(joke_1)
            speechtx(joke_1)

        # Exit
        elif "exit" in data1 or "stop" in data1:
            speechtx("Thanks for using Peter. Goodbye.")
            break

        # Unknown command
        else:
            response = "Sorry, I don't know that command."
            print(response)
            speechtx(response)