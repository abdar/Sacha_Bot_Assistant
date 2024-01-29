import nltk
from nltk.chat.util import Chat, reflections

import speech_recognition as sr 
import pyaudio
from gtts import gTTS
import os
import time

import pygame

def play_mp3(file_path):
    pygame.init()
    pygame.mixer.init()

    try:
        pygame.mixer.music.load(file_path)
        print(f"Now playing: {file_path}")
        pygame.mixer.music.play()

        # รอจนกว่าเสียงจะเล่นจบ
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
    except Exception as e:
        print(f"Error: {e}")
    finally:
        pygame.mixer.quit()
        pygame.quit()

sr.Microphone.list_microphone_names()
mic = sr.Microphone(9)
recog = sr.Recognizer()


# Define pairs of patterns and responses
pairs = [
    ["hi|hello|hey", ["Hello!", "Hi there!", "How can I help you?"]],
    ["what is your name?", ["I am a chatbot.", "You can call me ChatGPT."]],
    ["how are you?", ["I'm doing well, thank you!", "I'm fine. How about you?"]],
    ["quit", ["Bye!", "Goodbye!", "See you later!"]],
]

# Create a Chat object
chatbot = Chat(pairs, reflections)

# Interaction loop
print("Hello! I'm your chatbot. Type 'quit' to exit.")

with sr.Microphone() as source:
    while True:
        # print("you :")
        audio = recog.listen(source)
        try:
            text = recog.recognize_google(audio, language='en')
            print("You said: " + text)
        except sr.UnknownValueError:
            print("Sorry, I could not understand what you said.")
            audio = gTTS(text="say again", lang="en", slow=False)
            file_path = "example1.mp3"
            audio.save("example1.mp3")      
            play_mp3(file_path)
            continue
        response = chatbot.respond(text)
        print("ChatGPT:", response)

        mytext = response
        audio = gTTS(text=mytext, lang="en", slow=False)

        file_path = "example.mp3"
        audio.save("example.mp3")      
        play_mp3(file_path)

        if text.lower() == 'exit':
            break
        
