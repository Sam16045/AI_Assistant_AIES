import pygame
import asyncio
import edge_tts
import os
from dotenv import dotenv_values

env_vars = dotenv_values(".env")
AssistantVoice = env_vars.get("AssistantVoice", "en-CA-LiamNeural")


async def TextToAudioFile(text, filename="Data\\speech.mp3"):
    """Convert text to a single MP3 file using Edge TTS."""
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    if os.path.exists(filename):
        os.remove(filename)

    communicate = edge_tts.Communicate(text, AssistantVoice, pitch="+5Hz", rate="+13%")
    await communicate.save(filename)


def play_audio(file_path):
    """Play an MP3 file using pygame without interruption."""
    try:
        pygame.mixer.init()
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(20)
    except Exception as e:
        print(f" Error playing audio: {e}")
    finally:
        pygame.mixer.music.stop()
        pygame.mixer.quit()


def TextToSpeech(text):
    """
    Convert long text to speech seamlessly (no pauses).
    Combines all text into a single MP3 before playback.
    """
    if not text or text.strip() == "":
        return

    text = text.replace("\n", " ").strip()

    print("🗣 Generating and speaking...")

    
    try:
        filename = "Data\\speech_full.mp3"
        asyncio.run(TextToAudioFile(text, filename))
        play_audio(filename)
    except Exception as e:
        print(f"⚠️ Error in TTS: {e}")

    print("✅ Finished speaking.")


if __name__ == "__main__":
    while True:
        TextToSpeech(input("Enter the text: "))
