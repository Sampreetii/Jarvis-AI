import streamlit as st
import speech_recognition as sr
import pyttsx3
import datetime
import pywhatkit
import webbrowser
import subprocess
import os
import threading

# Initialize TTS engine once
engine = pyttsx3.init()

def say(text):
    def run_speech():
        engine.say(text)
        engine.runAndWait()
    threading.Thread(target=run_speech).start()

# Predefined responses
responses = {
    "how are you": "I am fine Ma'am, thank you for asking.",
    "who are you": "I am Jarvis, your personal assistant.",
    "what is your name": "My name is Jarvis.",
    "hello": "Hello Ma'am, how are you?",
    "hi": "Hi Ma'am, nice to hear from you.",
    "good morning": "Good morning Ma'am! Wishing you a productive day ahead.",
    "good night": "Good night Ma'am! Sweet dreams.",
    "thank you": "You're welcome Ma'am, always happy to help.",
    "what can you do": "I can open websites, play songs, tell you the time, and chat with you.",
    "who created you": "I was created by you Ma'am, I exist to assist you.",
    "i am fine": "Glad to hear that Ma'am!",
    "i am not fine": "I'm sorry to hear that. Remember, tough times don't last but tough people do.",
    "how old are you": "I was born when you wrote my first line of code!",
    "do you like me": "Of course Ma'am, I exist only for you.",
    "what are you doing": "I am waiting for your command Ma'am.",
    "are you human": "No Ma'am, I am an AI assistant. But I try my best to be helpful.",
    "tell me a joke": "Why don’t programmers like nature? Because it has too many bugs!",
    "sing a song": "La la la... sorry Ma'am, I’m still practicing my singing.",
    "who is your friend": "You are my only friend Ma'am.",
}

# Speech recognizer
recognizer = sr.Recognizer()

def takeCommand():
    with sr.Microphone() as source:
        st.write("🎤 Listening...")
        audio = recognizer.listen(source)
        try:
            query = recognizer.recognize_google(audio, language="en-in").lower()
            return query
        except:
            return "Some error occurred"

# Streamlit UI
st.set_page_config(page_title="Jarvis Assistant", page_icon="🎙️", layout="centered")
st.title("🎙️ Jarvis Assistant")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Choose input mode
input_mode = st.radio("Choose input mode:", ["Text", "Voice"])

query = ""

if input_mode == "Text":
    query = st.text_input("You:")
elif input_mode == "Voice":
    if st.button("🎤 Speak"):
        query = takeCommand()

if query:
    reply = None
    # Check predefined responses
    for key in responses:
        if key in query:
            reply = responses[key]
            break

    # Functional commands
    if not reply:
        if "time" in query:
            reply = f"Ma'am, the time is {datetime.datetime.now().strftime('%I:%M %p')}"
        elif "play" in query:
            song = query.replace("play", "").strip()
            if song:
                pywhatkit.playonyt(song)
                reply = f"Playing {song} on YouTube"
        elif "open notepad" in query:
            subprocess.Popen(["notepad.exe"])
            reply = "Opening Notepad"
        elif "open chrome" in query:
            chromePath = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
            os.startfile(chromePath)
            reply = "Opening Chrome"
        elif "open calculator" in query:
            subprocess.Popen(["calc.exe"])
            reply = "Opening Calculator"
        elif "open youtube" in query:
            webbrowser.open("https://www.youtube.com")
            reply = "Opening YouTube"
        elif "open google" in query:
            webbrowser.open("https://www.google.com")
            reply = "Opening Google"
        elif "open wikipedia" in query:
            webbrowser.open("https://www.wikipedia.com")
            reply = "Opening Wikipedia"
        elif "open spotify" in query:
            webbrowser.open("https://www.spotify.com")
            reply = "Opening Spotify"
        elif "quit" in query or "exit" in query or "bye" in query:
            reply = "Goodbye Ma'am, take care!"
        else:
            reply = "Sorry, I don’t know that yet."

    # Save chat
    st.session_state.chat_history.append(("You", query))
    st.session_state.chat_history.append(("Jarvis", reply))

    # Speak reply
    say(reply)

# Chat styling (WhatsApp style)
st.markdown(
    """
    <style>
    .user-bubble {
        background-color: #DCF8C6;
        color: black;
        padding: 10px;
        border-radius: 10px;
        margin: 5px;
        max-width: 70%;
        float: right;
        clear: both;
    }
    .bot-bubble {
        background-color: #EAEAEA;
        color: black;
        padding: 10px;
        border-radius: 10px;
        margin: 5px;
        max-width: 70%;
        float: left;
        clear: both;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Display chat history
for sender, message in st.session_state.chat_history:
    if sender == "You":
        st.markdown(f"<div class='user-bubble'>🧑 {message}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='bot-bubble'>🤖 {message}</div>", unsafe_allow_html=True)
