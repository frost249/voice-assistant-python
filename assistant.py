import pyttsx3
import speech_recognition as sr
import pywhatkit
import wikipedia
import datetime
import webbrowser
import os
import time
import random
import requests
from googletrans import Translator

# Initialize text-to-speech engine
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Female voice (optional)

def speak(text):
    """Function to convert text to speech."""
    engine.say(text)
    engine.runAndWait()

def listen():
    """Function to listen to user input."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        try:
            audio = recognizer.listen(source)
            command = recognizer.recognize_google(audio).lower()
            print(f"User said: {command}")
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that. Please say it again.")
            return "none"
        except sr.RequestError as e:
            speak("Sorry, my speech service is down.")
            print(e)
            return "none"
        return command

def calculate(expression):
    """Calculate a mathematical expression."""
    try:
        result = eval(expression)
        speak(f"The result is {result}")
    except Exception as e:
        speak("Sorry, I couldn't calculate that.")
        print(e)

def take_note():
    """Allow the user to create a note."""
    speak("What would you like to note down?")
    note = listen()
    if note != "none":
        with open("notes.txt", "a") as file:
            file.write(note + "\n")
        speak("Note saved successfully!")

def get_weather(city):
    """Fetch the weather for a given city."""
    try:
        api_key = "fbdad694f63f31080fb3d97bb39881c7"  # Replace with your API key
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url)
        weather_data = response.json()
        if weather_data["cod"] == 200:
            temp = weather_data["main"]["temp"]
            description = weather_data["weather"][0]["description"]
            speak(f"The temperature in {city} is {temp} degrees Celsius with {description}.")
        else:
            speak("I couldn't fetch the weather for that location. Please try again.")
    except Exception as e:
        speak("Sorry, an error occurred while fetching the weather.")
        print(e)

def tell_joke():
    """Fetch and tell a random joke."""
    try:
        response = requests.get("https://official-joke-api.appspot.com/random_joke")
        joke = response.json()
        speak(f"Here's a joke: {joke['setup']}... {joke['punchline']}")
    except Exception as e:
        speak("Sorry, I couldn't fetch a joke at the moment.")
        print(e)

def set_alarm(time_str):
    """Set an alarm for the specified time in 24-hour format."""
    try:
        # Convert time string to 24-hour format
        time_obj = datetime.datetime.strptime(time_str, "%H:%M")
        alarm_hour = time_obj.hour
        alarm_minute = time_obj.minute

        # Notify user the alarm is set
        speak(f"Alarm set for {time_obj.strftime('%H:%M')}")

        # Continuously check the time
        while True:
            current_time = datetime.datetime.now()
            if current_time.hour == alarm_hour and current_time.minute == alarm_minute:
                speak("Wake up! It's time!")
                break
            time.sleep(30)  # Check every 30 seconds

    except ValueError:
        speak("Sorry, I didn't understand the time format. Please use HH:MM format.")
        print(f"Error: Invalid time format")
    except Exception as e:
        speak("Sorry, I couldn't set the alarm.")
        print(e)

def tell_fact():
    """Tell a random fun fact."""
    facts = [
        "Honey never spoils. Archaeologists have found pots of honey in ancient Egyptian tombs that are over 3000 years old and still edible.",
        "Octopuses have three hearts.",
        "Bananas are berries, but strawberries aren't.",
        "A day on Venus is longer than a year on Venus."
    ]
    fact = random.choice(facts)
    speak(f"Did you know? {fact}")

def open_website(site_name):
    """Open a specific or custom website."""
    # Known popular sites
    websites = {
        "youtube": "https://www.youtube.com",
        "google": "https://www.google.com",
        "facebook": "https://www.facebook.com",
        "github": "https://www.github.com",
        "stackoverflow": "https://stackoverflow.com",
        "reddit": "https://www.reddit.com"
    }

    site_key = site_name.lower().replace(" ", "").strip()

    if site_key in websites:
        url = websites[site_key]
    elif "." in site_name:
        # User said something like "open github.com"
        url = f"https://{site_name}"
    else:
        # Default to .com
        url = f"https://{site_key}.com"

    try:
        webbrowser.open(url)
        speak(f"Opening {site_name}")
    except Exception as e:
        speak("Sorry, I couldn't open the website.")
        print(f"Error: {e}")

def open_inbuilt_app(app_name):
    """Open an inbuilt application based on the app name."""
    apps = {
        "notepad": "notepad",
        "calculator": "calc",
        "paint": "mspaint",
        "command prompt": "cmd",
        "file explorer": "explorer"
    }
    app_name = app_name.lower()
    if app_name in apps:
        try:
            os.system(apps[app_name])
            speak(f"Opening {app_name}")
        except Exception as e:
            speak("Sorry, I couldn't open the application.")
            print(f"Error opening application: {e}")
    else:
        speak(f"I don't recognize the application {app_name}. Please try a known application.")
def translate_text(text, dest_language):
    """Translate text to a specified language."""
    try:
        translator = Translator()
        translated = translator.translate(text, dest=dest_language)
        speak(f"The translation is: {translated.text}")
    except Exception as e:
        speak("Sorry, I couldn't translate the text.")
        print(e)
def run_assistant():
    """Main function to run the personal assistant."""
    while True:
        command = listen()

        if "time" in command:
            time = datetime.datetime.now().strftime('%I:%M %p')
            speak(f"The time is {time}")

        elif "search" in command:
            speak("What do you want to search for?")
            search_query = listen()
            if search_query != "none":
                webbrowser.open(f"https://www.google.com/search?q={search_query}")
                speak(f"Searching for {search_query}")

        elif "play" in command:
            song = command.replace("play", "").strip()
            speak(f"Playing {song} on YouTube")
            pywhatkit.playonyt(song)

        elif "who is" in command or "what is" in command:
            topic = command.replace("who is", "").replace("what is", "").strip()
            try:
                info = wikipedia.summary(topic, sentences=2)
                speak(info)
            except wikipedia.DisambiguationError:
                speak("The topic is too broad. Can you be more specific?")
            except Exception as e:
                speak("Sorry, I couldn't find information on that topic.")
                print(e)

        elif "weather" in command:
            speak("Please tell me the city name.")
            city = listen()
            if city != "none":
                get_weather(city)

        elif "joke" in command:
            tell_joke()

        elif "calculate" in command:
            expression = command.replace("calculate", "").strip()
            calculate(expression)

        elif "alarm" in command:
            speak("What time should I set the alarm for? Please say in HH:MM format.")
            alarm_time = listen()
            if alarm_time != "none":
                set_alarm(alarm_time)

        elif "note" in command:
            take_note()

        elif "translate" in command:
            speak("What should I translate?")
            text = listen()
            speak("Which language should I translate to?")
            dest_language = listen()
            translate_text(text, dest_language)

        elif "fact" in command:
            tell_fact()

        elif "open website" in command or "go to" in command or "take me to" in command or ("open" in command and ".com" in command):
    # Try to extract website name
            if "open website" in command:
                site_name = command.replace("open website", "").strip()
            elif "go to" in command:
                site_name = command.replace("go to", "").strip()
            elif "take me to" in command:
                site_name = command.replace("take me to", "").strip()
            elif "open" in command:
                site_name = command.replace("open", "").strip()
            else:
                site_name = ""

            if site_name:
                open_website(site_name)
            else:
                speak("Which website should I open?")
                site = listen()
                if site != "none":
                    open_website(site)


        elif "open app" in command:
            speak("Which application should I open?")
            app_name = listen()
            if app_name != "none":
                open_inbuilt_app(app_name)
        elif "translate" in command:
            speak("What should I translate?")
            text = listen()
            speak("Which language should I translate to?")
            dest_language = listen()
            translate_text(text, dest_language) 
        elif "exit" in command or "quit" in command or "stop" in command:
            speak("Goodbye!")
            break

        else:
            speak("I didn't understand that. Can you please repeat?")

if __name__ == "__main__":
    speak("Hello! I am your personal assistant. How can I help you today?")
    run_assistant()
