A multifunctional, intelligent voice assistant built using Python, NLP, Speech Recognition, LLMs, Automation, and GUI-based interaction.
AI listens to the user, understands natural speech, performs tasks, and responds with realistic voice output — similar to Siri, Alexa, or Google Assistant, but fully customizable and extendable.

 Features

 Voice Input using Chrome Web Speech API + Selenium

 Intent Classification using Cohere Command-R+

 AI Chat & Reasoning using Groq LLaMA-3 LLM

 Realtime Search using live Google search results

 Automation Tasks (open apps, search web, system control)

 AI Image Generation using Stable Diffusion XL (Hugging Face API)

 Natural Speech Output using Microsoft Edge-TTS

 GUI Interface using PyQt5

 Multithreaded Execution for smooth performance

Content Writing (essays, letters, notes, etc.)

Stop Speaking control for instant interruption

Project Structure
Jarvis/
│
├── Backend/
│   ├── SpeechToText.py
│   ├── Model.py
│   ├── ChatBot.py
│   ├── RealtimeSearchEngine.py
│   ├── Automation.py
│   ├── ImageGeneration.py
│   └── TextToSpeech.py
││   │   ├── Responses.data
│   │   ├── Status.data
│   │   ├── Mic.data
│   │   ├── Database.data
│   │   └── generated_image.png
│
├── Data/
│   ├── ChatLog.json
│   ├── Voice.html
│   └── speech.mp3
│
├── main.py
└── .env

 Technologies Used
AI & NLP
Cohere Command-R+ → Intent classification

Groq LLaMA-3 → Chat response generation

Stable Diffusion XL → Image generation

Speech
Selenium + Web Speech API → Speech-to-Text

Microsoft Edge-TTS → Text-to-Speech

pygame.mixer → Audio playback

Automation
AppOpener

pywhatkit

keyboard

requests + BeautifulSoup

GUI
PyQt5

Rich (console formatting)

Pillow (image preview handling)

 Setup Instructions
 
1. Install Dependencies
bash
Copy code
pip install -r requirements.txt
2. Create .env file
Add the following:

ini
Copy code
Username=Your Name
Assistantname=Jarvis

GroqAPIKey=YOUR_GROQ_KEY
CohereAPIKey=YOUR_COHERE_KEY
HuggingFaceAPIKey=YOUR_HF_KEY
SerpAPIKey=YOUR_SERP_KEY

InputLanguage=en
AssistantVoice=en-CA-LiamNeural
3. Ensure Google Chrome is Installed
Chrome is required for Speech Recognition.

4. Run the Application
bash
Copy code
python main.py
How It Works
1. Voice Input
Uses Selenium to open Voice.html

Chrome Web Speech API converts speech → text

If language ≠ English → auto-translated

2. Intent Classification
Cohere identifies what the user wants:

general question

search

open app

close app

play video

write content

generate image

3. Decision & Reasoning
Groq LLaMA-3 generates:

answers

summaries

explanations

4. Task Execution
Automation module handles:

opening Chrome, Notepad, etc.

YouTube & Google searches

system volume

writing content into Notepad

generating AI images

5. Response Output
Microsoft Edge-TTS → natural voice

pygame → audio playback

GUI updated with messages & status

Future Improvements

Offline speech recognition with Whisper

Personal memory and user profiles

Emotion & sentiment detection

Smart home / IoT control

Android / Web version

Multi-language voice conversation

 Conclusion

Jarvis successfully integrates voice, text, AI reasoning, image generation, and automation into one intelligent assistant.
Its modular Python architecture allows easy modification and future expansion, making it a powerful demo of modern AI in real-world applications.
├── Frontend/
│   ├── GUI.py
│   ├── Files/
