# Echo – Personal Voice Assistant

Echo is a personal voice assistant for Windows, written in Python. Say the wake word, give a command, and Echo will open apps, search the web, play videos, and control your browser tabs, all hands-free.



I built this project to practice Python and to explore how speech recognition, text-to-speech, and desktop automation fit together.

## Features

- Voice recognition and spoken responses
- Activation using the keyword **"Echo"**
- Standby mode and voice-controlled shutdown
- Google and YouTube searches
- YouTube video and music playback
- Browser tab navigation and management
- Launching and terminating desktop applications

## Voice Commands

Echo uses specific keywords to identify the task you want it to perform. Here are the supported command patterns:

| Keyword              | Purpose                                 | Example                              |
| -------------------- | --------------------------------------- | ------------------------------------ |
| `launch`             | Open an application                     | "Launch Discord"                     |
| `terminate`          | Close an application                    | "Terminate Notepad"                  |
| `search`             | Search Google or YouTube                | "Search Python tutorials on YouTube" |
| `play`               | Play something on YouTube               | "Play November Rain"                 |
| `find`               | Search for information using DuckDuckGo | "Find Python programming"            |
| `open`               | Open supported websites                 | "Open Google"                        |
| `next tab`           | Switch to the next browser tab          | "Next tab"                           |
| `previous tab`       | Switch to the previous browser tab      | "Previous tab"                       |
| `close tab`          | Close the current browser tab           | "Close tab"                          |
| `close next tab`     | Close the next browser tab              | "Close next tab"                     |
| `close previous tab` | Close the previous browser tab          | "Close previous tab"                 |
| `reopen tab`         | Reopen the recently closed tab          | "Reopen tab"                         |

### Application Commands

Currently supported applications:

- Discord
- Notepad
- Calculator
- Terminal

### Website Commands

Currently supported websites:

- Google
- YouTube
- LinkedIn



## How It Works



The main loop listens continuously. While Echo is in standby it only reacts to the wake word. Once active, each phrase is passed to the `processing()` function, which matches keywords in the command and runs the right action. 


## AI Mode (Currently Disabled)

The code includes an optional feature that sends any unrecognised command to an AI model and speaks the answer. It uses Google's Gemini through the OpenAI-compatible API. It is commented out in the code because the free API tier responded too slowly for a voice assistant, but I kept it for reference.



To try it:

1. Get a Gemini API key and set it as an environment variable named `GEMINI_API_KEY`.
2. Uncomment the `client` setup and the `ask_ai()` function near the top of the file.
3. Uncomment the `try/except` block at the end of `processing()`.

A faster or paid API would likely make this practical.



## Getting Started

**Requirements:** Python and a working microphone.



Clone the repository, install the required dependencies, and run `main.py`.

## Libraries Used

- Python
- SpeechRecognition
- pyttsx3
- PyWhatKit
- PyAutoGUI
- PyGetWindow
- AppOpener

## Future Improvements

- AI-powered conversational responses
- Improved voice recognition and command handling
- Support for additional applications and tasks

