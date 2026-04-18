#                                 L.U.M.I.N.O.U.S.py
import os
from groq import Groq
import speech_recognition as sr
import webbrowser as wb
import datetime as dt
import win32com.client
from dotenv import load_dotenv

load_dotenv()

# -Dispatch means connector to the window and sapi.voice is the speech synthesizer
speaker = win32com.client.Dispatch("SAPI.SpVoice")

# Counter to save files as AI--1, AI--2, ...
file_counter = 1
history = [{'role': 'system', 'content': 'You are a helpful AI assistant'}]

def chat_groq(prompt):
    global file_counter, history
    client = Groq(api_key=os.getenv("gROQ_API_KEY"))
    
    # Add user input to history
    history.append({"role": "user", "content": prompt})
    
    # Get AI response
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=history,
        max_tokens=150,
        temperature=0.7, # Controls randomness of the output
        top_p=1.0, # Controls diversity of the output
        frequency_penalty=0.0, # Controls how often a token is used
        presence_penalty=0 #Controls how often a token is used
    )
    
    reply = response.choices[0].message.content.strip()
    print(f"AI: {reply}")
    speaker.Speak(reply)

    # Ensure AI folder exists
    if not os.path.exists("AI"):
        os.mkdir("AI")

    # Save conversation
    filename = f"AI/AI--{file_counter}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"User: {prompt}\nAI: {reply}")
    print(f"[Saved] {filename}")
    file_counter += 1

    # Add AI response to history
    history.append({"role": "assistant", "content": reply})
    
    return reply

# Takes command from the user
def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.pause_threshold = 0.8 # Time to pause for the next command
        audio = r.listen(source)
    try:
        query = r.recognize_google(audio, language='en-IN')
        print(f'User said : {query}')
        return query
    except sr.UnknownValueError:
        print("Sorry I couldn't understand")
        speaker.Speak("Sorry, I couldn't understand.")
        return None


if __name__ == '__main__':
    print("Hello I'm L.U.M.I.N.O.U.S AI, How may I Help You Today!\n")
    speaker.Speak("Hello I'm Luminous AI, How may I Help You Today!")
    
    while True:
        print("Listening.....")
        usersaid = take_command()
        print("Processing.....")

        if not usersaid:
            continue

        site = [
            ["youtube", "https://youtube.com"],
            ["google", "https://google.com"],
            ["stackoverflow", "https://stackoverflow.com"],
            ["github", "https://github.com"],
            ["facebook", "https://facebook.com"],
            ["instagram", "https://instagram.com"],
            ["twitter", "https://twitter.com"],
            ["linkedin", "https://linkedin.com"]
        ]

        matched = False

        # Check for site and app commands
        for sites in site:
            if f"Open {sites[0]}".lower() in usersaid.lower():
                speaker.Speak(f"Opening {sites[0]} for you sir")
                wb.open(f"{sites[1]}")
                matched = True
                break

        if "Play Music".lower() in usersaid.lower():
            speaker.Speak("Playing music for you sir")
            wb.open("https://www.youtube.com/watch?v=2Vv-BfVoq4g")
            matched = True
       
        elif "Open Notepad".lower() in usersaid.lower():
            speaker.Speak("Opening Notepad for you sir")
            wb.open("C:\\Windows\\System32\\notepad.exe")
            matched = True
       
        elif "Open Command Prompt".lower() in usersaid.lower():
            speaker.Speak("Opening Command Prompt for you sir")
            wb.open("C:\\Windows\\System32\\cmd.exe")
            matched = True
       
        elif "Open Calculator".lower() in usersaid.lower():
            speaker.Speak("Opening Calculator for you sir")
            wb.open("C:\\Windows\\System32\\calc.exe")
            matched = True
       
        elif "time".lower() in usersaid.lower():
            current_time = dt.datetime.now().strftime("%I:%M %p")
            speaker.Speak("The current time is " + current_time)
            matched = True
       
        elif "open VS Code".lower() in usersaid.lower():
            speaker.Speak("Opening VS Code")
            os.startfile(r"C:\Users\Shantanu\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Visual Studio Code\Visual Studio Code.lnk")
            matched = True

        elif "exit".lower() in usersaid.lower():
            speaker.Speak("Goodbye sir, have a nice day")
            exit()

        # If no commands matched, use AI
        if not matched:
            reply = chat_groq(prompt=usersaid)  # this already updates history and saves files
