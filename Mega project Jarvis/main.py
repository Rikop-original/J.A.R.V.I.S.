import speech_recognition as sr
import webbrowser
import pyttsx3
import time
import requests


apikey="Your API"


recognizer = sr.Recognizer()

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    if "open google" in c.lower():
        speak("opening google")
        webbrowser.open("https://google.com")
    elif "open youtube" in c.lower():
        speak("opening youtube")
        webbrowser.open("https://youtube.com")
    elif "open insta" in c.lower():
        speak("opening instagram")
        webbrowser.open("https://instagram.com")
    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={apikey}")
        if r.status_code==200:
            data = r.json()
            articles = data.get('articles', [])
            for article in articles:
                speak(article['title'])

if __name__ == "__main__":
    speak("Initializing Jarvis .....")
    #listen for the wake word "Jarvis"
    while True:
        r = sr.Recognizer()
        
        #recognition speech
        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening for wake word ...")
                audio = r.listen(source)
            word = r.recognize_google(audio)
            print("you said",word)

            if "jarvis" in word.lower():
                speak("Yes, What can i do for you sir?")
                

                
                with sr.Microphone() as source:
                    print("Jarvis active")
                    audio = r.listen(source,timeout=5,phrase_time_limit=5)
                    command = r.recognize_google(audio)


                    processCommand(command)

        except sr.UnknownValueError:
            print("Error: Google Speech Recognition could not understand the audio.")
        except sr.RequestError as e:
            print(f"Error: Could not request results from Google; {e}")
        except sr.WaitTimeoutError:
            print("Error: Timed out waiting for you to speak.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
    