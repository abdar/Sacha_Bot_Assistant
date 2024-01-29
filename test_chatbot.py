import nltk
from nltk.chat.util import Chat, reflections

import speech_recognition as sr 
import pyaudio

sr.Microphone.list_microphone_names()
mic = sr.Microphone(9)
recog = sr.Recognizer()

# # set up the audio stream
# with sr.Microphone() as source:
#     while True:    
#         print("Speak something:")
#         audio = recog.listen(source)
#         try:
#             text = recog.recognize_google(audio, language='en')
#             print("You said: " + text)
#         except sr.UnknownValueError:
#             print("Sorry, I could not understand what you said.")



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
        response = chatbot.respond(text)
        print("ChatGPT:", response)
        if text.lower() == 'quit':
            break
