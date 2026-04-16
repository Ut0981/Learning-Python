import speech_recognition as sr #helps to give voice command
import webbrowser #helps to open browser on voice command
import pyttsx3 #helps to convert text to speech
import musiclibrary
# import requests #this is used when we are using API



recognizer = sr. Recognizer() #helps to recognize command from speech
engine = pyttsx3.init() #helps to initialize the pyttsx

def speak(text): #read the text
    engine.say(text)
    engine.runAndWait() #prevent exiting the program

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")

    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")

    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musiclibrary.music[song]
        webbrowser.open(link)
    

if __name__ == "__main__":
    speak("Initializing Jarvis....")
    while True:
        #Listen for the wake word "Jarvis"
        #obtain audio from the microphone
        r = sr.Recognizer()
        
        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout = 2, phrase_time_limit = 1)

            command = r.recognize_google(audio)
            if(command.lower() == "jarvis"):
                speak("Ya")
                #Listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCommand(command)

        except Exception as e:
            print("Error; {0}".format(e))

