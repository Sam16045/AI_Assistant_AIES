from AppOpener import close, open as appopen
from webbrowser import open as webopen
from pywhatkit import search, playonyt
from dotenv import dotenv_values
from bs4 import BeautifulSoup
from rich import print
from groq import Groq
import webbrowser
import subprocess
import requests
import keyboard
import asyncio
import shutil
import platform
import re
import os

env_vars = dotenv_values(".env")
GroqAPIKey = env_vars.get("GroqAPIKey")

useragent = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/100.0.4896.75 Safari/537.36"
)

client = Groq(api_key=GroqAPIKey)

classes = [
    "zCubwf", "hgKElc", "LTKOO sY7ric", "z0LcW", "gsrt vk_bk FzvWSb YwPhnf",
    "pclqee", "tw-Data-text tw-text-small tw-ta", "IZ6rdc", "O5uR6d LTKOO",
    "vlzY6d", "webanswers-webanswers_table__webanswers-table", "dDoNo ikb4Bb gsrt",
    "sXLaOe", "LWkfKe", "VQF4g", "qv3Wpe", "kno-rdesc", "SPZz6b"
]

professional_responses = [
    "Your satisfaction is my top priority; feel free to reach out if there's anything else I can help you with.",
    "I'm at your service for any additional questions or support you may need—don't hesitate to ask."
]

messages = []
SystemChatBot = [
    {
        "role": "system",
        "content": "You're a content writer. You have to write content like letters, codes, applications, essays, notes, songs, poems, etc."
    }
]


def GoogleSearch(Topic: str):
    """Open Google search results in browser."""
    search(Topic)
    return True


def YoutubeSearch(Topic: str):
    """Search directly on YouTube."""
    url = f"https://www.youtube.com/results?search_query={Topic}"
    webbrowser.open(url)
    return True


def PlayYoutube(query: str):
    """Play first matching YouTube video."""
    playonyt(query)
    return True


def _extract_url(text: str) -> str | None:
    """Extract first URL from text."""
    m = re.search(r"(https?://[^\s]+)", text)
    return m.group(1) if m else None



def OpenApp(app, sess=requests.session()):
    """Try to open desktop or web applications, with Chrome/browser fallback."""
    app_lower = app.lower().strip()

    # --- Explicit Chrome / Browser handling ---
    if "chrome" in app_lower or "browser" in app_lower or "google chrome" in app_lower:
        url = _extract_url(app_lower)
        try:
            # Try AppOpener first
            appopen("chrome", match_closest=True, output=True, throw_error=True)
            return True
        except Exception:
            pass

        system = platform.system().lower()
        # (A) Windows
        if "windows" in system:
            candidates = [
                r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                os.path.join(os.getenv("LOCALAPPDATA", ""), r"Google\Chrome\Application\chrome.exe"),
            ]
            for path in candidates:
                if path and os.path.exists(path):
                    subprocess.Popen([path, url or "https://www.google.com/"], shell=False)
                    print("[automation] Opened Chrome manually")
                    return True
            # Fallback: use 'start chrome'
            os.system(f'start chrome {url or "https://www.google.com/"}')
            return True

        # (B) macOS
        elif "darwin" in system:
            subprocess.Popen(["open", "-a", "Google Chrome", url or "https://www.google.com/"])
            return True

        # (C) Linux
        elif "linux" in system:
            for cmd in ["google-chrome", "chromium", "chromium-browser"]:
                if shutil.which(cmd):
                    subprocess.Popen([cmd, url or "https://www.google.com/"])
                    return True
            subprocess.Popen(["xdg-open", url or "https://www.google.com/"])
            return True

        return False

    # --- Generic App handling with fallback web search ---
    try:
        appopen(app_lower, match_closest=True, output=True, throw_error=True)
        return True
    except Exception:
        def extract_links(html):
            if html is None:
                return []
            soup = BeautifulSoup(html, "html.parser")
            raw_links = soup.find_all("a", href=True)
            links = [
                link["href"] for link in raw_links
                if link["href"].startswith("http")
                and "google" not in link["href"]
                and "webcache" not in link["href"]
            ]
            return links

        def search_google(query):
            url = f"https://www.google.com/search?q={query}"
            headers = {"User-Agent": useragent}
            response = sess.get(url, headers=headers)
            return response.text if response.status_code == 200 else None

        html = search_google(app)
        if html:
            links = extract_links(html)
            if links:
                webopen(links[0])
            else:
                print(f"[red]No links found for '{app}'[/red]")
        return True


def CloseApp(app):
    """Close an application if possible."""
    app_lower = app.lower()
    if "chrome" in app_lower:
        # Chrome closing can be handled separately if desired
        os.system("taskkill /im chrome.exe /f")
        return True
    try:
        close(app_lower, match_closest=True, output=True, throw_error=True)
        return True
    except Exception:
        return False


def System(command):
    """Perform system-level controls like mute/unmute/volume."""
    command = command.lower().strip()

    def mute():
        keyboard.press_and_release("volume mute")

    def unmute():
        keyboard.press_and_release("volume mute")

    def volume_up():
        keyboard.press_and_release("volume up")

    def volume_down():
        keyboard.press_and_release("volume down")

    if command == "mute":
        mute()
    elif command == "unmute":
        unmute()
    elif command == "volume up":
        volume_up()
    elif command == "volume down":
        volume_down()

    return True




def Content(Topic):
    """Create content (letters, essays, etc.) using Groq LLM and open in Notepad."""
    def OpenNotepad(File):
        default_text_editor = "notepad.exe"
        subprocess.Popen([default_text_editor, File])

    def ContentWriterAI(prompt):
        messages.append({"role": "user", "content": f"{prompt}"})
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=SystemChatBot + messages,
            max_tokens=2048,
            temperature=0.7,
            top_p=1,
            stream=True,
            stop=None,
        )
        Answer = ""
        for chunk in completion:
            if chunk.choices[0].delta.content:
                Answer += chunk.choices[0].delta.content
        Answer = Answer.replace("</s>", "")
        messages.append({"role": "assistant", "content": Answer})
        return Answer

    Topic = Topic.replace("Content ", "").strip()
    ContentByAI = ContentWriterAI(Topic)
    file_path = rf"Data\{Topic.lower().replace(' ', '')}.txt"
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(ContentByAI)
    OpenNotepad(file_path)
    return True



async def TranslateAndExecute(commands: list[str]):
    """Map classified commands to actual functions asynchronously."""
    funcs = []

    for command in commands:
        cmd = command.lower().strip()

        if cmd.startswith("open"):
            print(f"[automation] Opening: {cmd.removeprefix('open ')}")
            fun = asyncio.to_thread(OpenApp, cmd.removeprefix("open "))
            funcs.append(fun)

        elif cmd.startswith("close "):
            fun = asyncio.to_thread(CloseApp, cmd.removeprefix("close "))
            funcs.append(fun)

        elif cmd.startswith("play "):
            fun = asyncio.to_thread(PlayYoutube, cmd.removeprefix("play "))
            funcs.append(fun)

        elif cmd.startswith("content "):
            fun = asyncio.to_thread(Content, cmd.removeprefix("content "))
            funcs.append(fun)

        elif cmd.startswith("google search"):
            fun = asyncio.to_thread(GoogleSearch, cmd.removeprefix("google search "))
            funcs.append(fun)

        elif cmd.startswith("youtube search"):
            fun = asyncio.to_thread(YoutubeSearch, cmd.removeprefix("youtube search "))
            funcs.append(fun)

        elif cmd.startswith("system"):
            fun = asyncio.to_thread(System, cmd.removeprefix("system "))
            funcs.append(fun)

        else:
            print(f"[automation] No function found for '{command}'")

    results = await asyncio.gather(*funcs)
    for result in results:
        if isinstance(result, str):
            yield result
        else:
            yield result


async def Automation(commands: list[str]):
    """Main entry point called by main.py"""
    async for result in TranslateAndExecute(commands):
        pass
    return True
