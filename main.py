import speech_recognition as sr
import webbrowser
import pyttsx3
import pywhatkit
from googlesearch import search
from urllib.parse import quote_plus
import pyautogui
from AppOpener import open as open_app , close as close_app
import pygetwindow as gw
import os
from openai import OpenAI

# client = OpenAI(
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
#     api_key=os.environ["GEMINI_API_KEY"],
#     timeout=10,      
#     max_retries=0,  
# )

# def ask_ai(question):
#     response = client.chat.completions.create(
#         model="gemini-flash-latest",  
#         messages=[{"role": "user", "content": question + ".keep it short"}],
#     )
#     return response.choices[0].message.content


def running(app):
    for title in gw.getAllTitles():
        if app in title.lower():
            return True
    return False
        

def close_tab():
    pyautogui.hotkey("ctrl", "w")
def next_tab():
    pyautogui.hotkey("ctrl", "tab")  
def previous_tab():           
    pyautogui.hotkey("ctrl", "shift", "tab")    
def reopen_tab():
    pyautogui.hotkey("ctrl", "shift", "t")      

def processing(command):
    APPS = ["discord","notepad","calculator","terminal"]
    if "launch" in command:
        for app in APPS:
            if app in command:
                
                if running(app) == True:
                    speak(f"{app} has already launched")
                else:
                    speak(f"launching {app}")
                    open_app(app , match_closest=True)
                break
        return


    if "terminate" in command:
        for app in APPS:
            if app in command:
                if running(app) == True:
                    speak(f"terminating {app}")
                    close_app(app , match_closest=True)
                else:
                    speak(f"{app} is not open")
                break
        return
    


    if "search" in command:
        query = command.split("search" , 1)[1]
        for word in [" on youtube", " in youtube", " on yt", " in yt", " on google", " in google", " youtube", " google"]:
            query = query.replace(word , "")
        query = query.strip()
        if query.startswith("for "):
            query = query[4:]
        query = query.strip()
    
        if "youtube" in command:
            speak("searching in youtube")
            webbrowser.open("https://www.youtube.com/results?search_query=" + quote_plus(str(query)))
        else:
            speak("searching in google")
            webbrowser.open("https://www.google.com/search?q=" + quote_plus(query))
        return       

    if "play" in command:
        query = command.split("play" , 1)[1]
        for word in [" on youtube", " in youtube", " on yt", " in yt", "for me"]:
            query = query.replace(word , "")
        query = query.strip()
        if query:
            speak("playing " + query)
            pywhatkit.playonyt(query)
        else:
            speak("what should i play?")
        return
    if "find" in command:
        query = command.split("find" , 1)[1]
        for word in [ " on google", " in google", " youtube", " google"]:
            query = query.replace(word , "")
        query = query.strip()
        if query:
            
            speak("finding " + query)
            webbrowser.open("https://duckduckgo.com/?q=" + quote_plus("!ducky " + query))
        else:
            speak("what should i find?")
        return
        
    if "close next tab" in command:
        speak("closing next tab")
        next_tab()
        close_tab()
        return
    if "close previous tab" in command:
        speak("closing previous tab")
        previous_tab()
        close_tab()
        return
    if "close tab" in command:
        speak("closing tab")
        close_tab()
        return
    if "reopen tab" in command:
        speak("reopening tab")
        reopen_tab()
        return
    if "next tab" in command:
        
        next_tab()
        return
    if "previous tab" in command:
        
        previous_tab()
        return
        
    if "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("opening google")
        return
    if "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("opening youtube")
        return
    if "open linkedin" in command:
        webbrowser.open("https://np.linkedin.com")
        speak("opening linkedin")
        return 
    # try:
    #     speak(ask_ai(command ))
    # except Exception as e:
    #     print("error:" , e)
    #     speak("Something went wrong!")
# function for speech

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()


# function for speech recognition
def listen():
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source , duration = 1)
        print("Listening....")
        try:
            audio =r.listen(source , timeout = 5, phrase_time_limit = 10)
        except sr.WaitTimeoutError:
            print("No speech detected")
            return None
    try:        
        return r.recognize_google(audio).lower()
    except sr.UnknownValueError:
        print("Could not understand")
    except sr.RequestError:
        print("internet or API problem")

    return None
    

# main block starts
if __name__ == "__main__": 
    r = sr.Recognizer()
    speak("activating echo....")
    active = False
    while True:
        text = listen()
        print(text) 

        # waiting for activating word "echo"
        if text is None:
            continue
        if "shutdown" in text or "shut down" in text:
            speak("echo shutting down")
            break
        if not active:
            if "echo" in text:
                speak("echo responding!!")
                active = True
        else:
            if "go to sleep" in text:
                speak("going to standby")
                active = False
            else:
                processing(text)
        
        