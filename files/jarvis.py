"""
JARVIS - Just A Rather Very Intelligent System
Voice Assistant for Windows
Author: Built for you by Claude
"""

import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os
import subprocess
import threading
import time
import sys
import shutil

# ──────────────────────────────────────────────
#  ENGINE SETUP
# ──────────────────────────────────────────────
engine = pyttsx3.init('sapi5')   # Force Windows SAPI5 engine
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # Force first available voice
engine.setProperty('rate', 170)
engine.setProperty('volume', 1.0)
# Use a male voice if available (more Jarvis-like)
for v in voices:
    if 'david' in v.name.lower() or 'mark' in v.name.lower() or 'male' in v.name.lower():
        engine.setProperty('voice', v.id)
        break
engine.setProperty('rate', 175)   # Speaking speed
engine.setProperty('volume', 1.0) # Max volume

recognizer = sr.Recognizer()
recognizer.pause_threshold = 0.8
recognizer.energy_threshold = 300

# ──────────────────────────────────────────────
#  REMINDERS STORAGE
# ──────────────────────────────────────────────
reminders = []  # list of (label, trigger_time)

# ──────────────────────────────────────────────
#  SPEAK
# ──────────────────────────────────────────────
def speak(text):
    print(f"\n[JARVIS]: {text}")
    engine.say(text)
    engine.runAndWait()

# ──────────────────────────────────────────────
#  LISTEN
# ──────────────────────────────────────────────
def listen():
    with sr.Microphone() as source:
        print("\n[Listening...]")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=6, phrase_time_limit=8)
            command = recognizer.recognize_google(audio).lower()
            print(f"[You]: {command}")
            return command
        except sr.WaitTimeoutError:
            return ""
        except sr.UnknownValueError:
            return ""
        except sr.RequestError:
            speak("I'm having trouble connecting to the speech service, sir.")
            return ""

# ──────────────────────────────────────────────
#  GREET
# ──────────────────────────────────────────────
def greet():
    hour = datetime.datetime.now().hour
    if hour < 12:
        period = "Good morning"
    elif hour < 17:
        period = "Good afternoon"
    else:
        period = "Good evening"
    speak(f"{period}, sir. All systems are online. JARVIS is ready.")

# ──────────────────────────────────────────────
#  OPEN APPLICATION
# ──────────────────────────────────────────────
APP_MAP = {
    "notepad":        "notepad.exe",
    "calculator":     "calc.exe",
    "paint":          "mspaint.exe",
    "word":           "winword.exe",
    "excel":          "excel.exe",
    "powerpoint":     "powerpnt.exe",
    "task manager":   "taskmgr.exe",
    "file explorer":  "explorer.exe",
    "explorer":       "explorer.exe",
    "cmd":            "cmd.exe",
    "command prompt": "cmd.exe",
    "settings":       "ms-settings:",
    "camera":         "microsoft.windows.camera:",
    "calendar":       "outlookcal:",
    "vlc":            "vlc",
    "chrome":         "chrome",
    "firefox":        "firefox",
    "edge":           "msedge",
    "spotify":        "spotify",
    "discord":        "discord",
    "vs code":        "code",
    "visual studio code": "code",
}

def open_app(command):
    for key, exe in APP_MAP.items():
        if key in command:
            try:
                if exe.endswith(":"):          # ms-settings: / protocol
                    os.startfile(exe)
                elif shutil.which(exe):        # found in PATH
                    subprocess.Popen([exe])
                else:
                    os.startfile(exe)          # fallback – let Windows resolve
                speak(f"Opening {key}, sir.")
                return True
            except Exception as e:
                speak(f"Sorry, I couldn't open {key}. Make sure it is installed.")
                return True
    return False

# ──────────────────────────────────────────────
#  OPEN WEBSITE
# ──────────────────────────────────────────────
SITE_MAP = {
    "youtube":   "https://www.youtube.com",
    "google":    "https://www.google.com",
    "github":    "https://www.github.com",
    "gmail":     "https://mail.google.com",
    "whatsapp":  "https://web.whatsapp.com",
    "facebook":  "https://www.facebook.com",
    "twitter":   "https://www.twitter.com",
    "instagram": "https://www.instagram.com",
    "linkedin":  "https://www.linkedin.com",
    "reddit":    "https://www.reddit.com",
    "netflix":   "https://www.netflix.com",
    "amazon":    "https://www.amazon.in",
    "wikipedia": "https://www.wikipedia.org",
    "stack overflow": "https://stackoverflow.com",
}

def open_website(command):
    if "open" in command and ("website" in command or "site" in command or "." in command):
        # Try to extract the URL directly
        words = command.split()
        for word in words:
            if "." in word and len(word) > 4:
                url = word if word.startswith("http") else "https://" + word
                webbrowser.open(url)
                speak(f"Opening {word} in your browser, sir.")
                return True

    for site, url in SITE_MAP.items():
        if site in command:
            webbrowser.open(url)
            speak(f"Opening {site}, sir.")
            return True
    return False

# ──────────────────────────────────────────────
#  SEARCH GOOGLE
# ──────────────────────────────────────────────
def search_google(command):
    triggers = ["search for", "search", "google", "look up", "find"]
    for t in triggers:
        if t in command:
            query = command.replace(t, "").strip()
            if query:
                url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
                webbrowser.open(url)
                speak(f"Searching Google for {query}.")
                return True
    return False

# ──────────────────────────────────────────────
#  SYSTEM CONTROL
# ──────────────────────────────────────────────
def system_control(command):
    # Volume
    if "volume up" in command or "increase volume" in command:
        for _ in range(5):
            subprocess.call(["nircmd.exe", "changesysvolume", "3276"])
        try:
            from ctypes import cast, POINTER
            from comtypes import CLSCTX_ALL
            from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
            devices = AudioUtilities.GetSpeakers()
            interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
            volume = cast(interface, POINTER(IAudioEndpointVolume))
            current = volume.GetMasterVolumeLevelScalar()
            volume.SetMasterVolumeLevelScalar(min(1.0, current + 0.1), None)
        except:
            # fallback: use keyboard media keys via subprocess
            subprocess.run('powershell -c "(New-Object -ComObject WScript.Shell).SendKeys([char]175)"', shell=True)
        speak("Volume increased.")
        return True

    if "volume down" in command or "decrease volume" in command or "lower volume" in command:
        try:
            from ctypes import cast, POINTER
            from comtypes import CLSCTX_ALL
            from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
            devices = AudioUtilities.GetSpeakers()
            interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
            volume = cast(interface, POINTER(IAudioEndpointVolume))
            current = volume.GetMasterVolumeLevelScalar()
            volume.SetMasterVolumeLevelScalar(max(0.0, current - 0.1), None)
        except:
            subprocess.run('powershell -c "(New-Object -ComObject WScript.Shell).SendKeys([char]174)"', shell=True)
        speak("Volume decreased.")
        return True

    if "mute" in command:
        subprocess.run('powershell -c "(New-Object -ComObject WScript.Shell).SendKeys([char]173)"', shell=True)
        speak("Muted.")
        return True

    # Screenshot
    if "screenshot" in command or "take a screenshot" in command:
        import datetime as dt
        filename = f"screenshot_{dt.datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        desktop = os.path.join(os.path.expanduser("~"), "Desktop", filename)
        subprocess.run(f'powershell -command "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.Screen]::PrimaryScreen | Out-Null; $img = [System.Windows.Forms.SystemInformation]::VirtualScreen; Add-Type -AssemblyName System.Drawing; $bmp = New-Object System.Drawing.Bitmap($img.Width, $img.Height); $gfx = [System.Drawing.Graphics]::FromImage($bmp); $gfx.CopyFromScreen($img.Location, [System.Drawing.Point]::Empty, $img.Size); $bmp.Save(\'{desktop}\')"', shell=True)
        # simpler approach using PIL if available
        try:
            import pyautogui
            img = pyautogui.screenshot()
            img.save(desktop)
        except:
            subprocess.run("snippingtool /clip", shell=True)
        speak(f"Screenshot saved to your Desktop, sir.")
        return True

    # Shutdown / Restart / Sleep / Lock
    if "shutdown" in command or "shut down" in command:
        speak("Shutting down the system in 10 seconds. Say cancel to abort.")
        time.sleep(3)
        cmd2 = listen()
        if "cancel" in cmd2:
            subprocess.run("shutdown /a", shell=True)
            speak("Shutdown cancelled, sir.")
        else:
            os.system("shutdown /s /t 10")
        return True

    if "restart" in command or "reboot" in command:
        speak("Restarting the system in 10 seconds.")
        os.system("shutdown /r /t 10")
        return True

    if "sleep" in command or "hibernate" in command:
        speak("Putting the system to sleep.")
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
        return True

    if "lock" in command or "lock screen" in command:
        speak("Locking the screen, sir.")
        os.system("rundll32.exe user32.dll,LockWorkStation")
        return True

    return False

# ──────────────────────────────────────────────
#  OPEN FOLDER
# ──────────────────────────────────────────────
FOLDER_MAP = {
    "desktop":   os.path.join(os.path.expanduser("~"), "Desktop"),
    "downloads": os.path.join(os.path.expanduser("~"), "Downloads"),
    "documents": os.path.join(os.path.expanduser("~"), "Documents"),
    "pictures":  os.path.join(os.path.expanduser("~"), "Pictures"),
    "music":     os.path.join(os.path.expanduser("~"), "Music"),
    "videos":    os.path.join(os.path.expanduser("~"), "Videos"),
    "c drive":   "C:\\",
    "d drive":   "D:\\",
}

def open_folder(command):
    if "open" not in command and "show" not in command and "folder" not in command:
        return False
    for name, path in FOLDER_MAP.items():
        if name in command:
            if os.path.exists(path):
                os.startfile(path)
                speak(f"Opening your {name} folder, sir.")
            else:
                speak(f"I couldn't find the {name} folder.")
            return True
    # Generic: "open folder X"
    if "folder" in command:
        parts = command.split("folder")
        if len(parts) > 1:
            folder_name = parts[1].strip()
            # Search on Desktop and Documents
            for base in [os.path.expanduser("~"), os.path.join(os.path.expanduser("~"), "Desktop"), "C:\\"]:
                candidate = os.path.join(base, folder_name)
                if os.path.isdir(candidate):
                    os.startfile(candidate)
                    speak(f"Opening folder {folder_name}, sir.")
                    return True
            speak(f"I couldn't locate a folder named {folder_name}.")
            return True
    return False

# ──────────────────────────────────────────────
#  OPEN FILE
# ──────────────────────────────────────────────
def open_file(command):
    if "open file" in command or "open the file" in command:
        parts = command.replace("open the file", "").replace("open file", "").strip()
        # Search common locations
        search_dirs = [
            os.path.join(os.path.expanduser("~"), "Desktop"),
            os.path.join(os.path.expanduser("~"), "Documents"),
            os.path.join(os.path.expanduser("~"), "Downloads"),
        ]
        for d in search_dirs:
            for f in os.listdir(d):
                if parts.lower() in f.lower():
                    os.startfile(os.path.join(d, f))
                    speak(f"Opening {f}, sir.")
                    return True
        speak(f"I couldn't find a file matching {parts} in your common folders.")
        return True
    return False

# ──────────────────────────────────────────────
#  SHARE FILE (opens share dialog / email draft)
# ──────────────────────────────────────────────
def share_file(command):
    if "share" in command and "file" in command:
        parts = command.replace("share file", "").replace("share the file", "").strip()
        search_dirs = [
            os.path.join(os.path.expanduser("~"), "Desktop"),
            os.path.join(os.path.expanduser("~"), "Documents"),
            os.path.join(os.path.expanduser("~"), "Downloads"),
        ]
        for d in search_dirs:
            for f in os.listdir(d):
                if parts.lower() in f.lower():
                    full_path = os.path.join(d, f)
                    # Open folder with file selected
                    subprocess.run(f'explorer /select,"{full_path}"')
                    speak(f"I've highlighted {f} in Explorer. You can now right-click to share it, sir.")
                    return True
        speak(f"I couldn't find a file matching {parts}.")
        return True
    return False

# ──────────────────────────────────────────────
#  REMINDERS
# ──────────────────────────────────────────────
def reminder_checker():
    """Runs in a background thread, checks reminders every 30s."""
    while True:
        now = datetime.datetime.now()
        for r in reminders[:]:
            label, t = r
            if now >= t:
                speak(f"Reminder, sir: {label}")
                reminders.remove(r)
        time.sleep(30)

def set_reminder(command):
    # "remind me to take medicine in 30 minutes"
    # "set a reminder for meeting in 2 hours"
    import re
    if "remind" not in command and "reminder" not in command:
        return False

    minutes = 0
    match = re.search(r'(\d+)\s*minute', command)
    if match:
        minutes += int(match.group(1))
    match = re.search(r'(\d+)\s*hour', command)
    if match:
        minutes += int(match.group(1)) * 60
    match = re.search(r'(\d+)\s*second', command)
    if match:
        minutes += int(match.group(1)) / 60

    # Extract label
    label = command
    for w in ["remind me to", "remind me", "set a reminder for", "set reminder for",
              "set a reminder to", "reminder", "in", str(minutes)]:
        label = label.replace(w, "").strip()
    label = label.replace("minutes", "").replace("minute", "").replace("hours", "").replace("hour", "").strip()
    if not label:
        label = "your reminder"

    if minutes == 0:
        speak("How many minutes should I set the reminder for?")
        resp = listen()
        match2 = re.search(r'(\d+)', resp)
        if match2:
            minutes = int(match2.group(1))
        else:
            speak("I didn't catch that. Reminder not set.")
            return True

    trigger = datetime.datetime.now() + datetime.timedelta(minutes=minutes)
    reminders.append((label, trigger))
    speak(f"Reminder set for {label} in {int(minutes)} minute{'s' if minutes != 1 else ''}, sir.")
    return True

# ──────────────────────────────────────────────
#  DATE & TIME
# ──────────────────────────────────────────────
def tell_time(command):
    if "time" in command:
        t = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {t}, sir.")
        return True
    if "date" in command:
        d = datetime.datetime.now().strftime("%A, %B %d, %Y")
        speak(f"Today is {d}, sir.")
        return True
    return False

# ──────────────────────────────────────────────
#  TELL A JOKE
# ──────────────────────────────────────────────
JOKES = [
    "Why don't scientists trust atoms? Because they make up everything.",
    "I told my computer I needed a break. Now it won't stop sending me Kit-Kat ads.",
    "Why did the programmer quit his job? Because he didn't get arrays.",
    "I would tell you a construction joke, but I'm still working on it.",
    "Why do programmers prefer dark mode? Because light attracts bugs.",
]

def tell_joke(command):
    if "joke" in command:
        import random
        speak(random.choice(JOKES))
        return True
    return False

# ──────────────────────────────────────────────
#  AI ANSWER (uses Google as fallback)
# ──────────────────────────────────────────────
def answer_question(command):
    question_words = ["who is", "what is", "what are", "how to", "how do",
                      "why is", "where is", "when did", "tell me about", "explain"]
    for q in question_words:
        if q in command:
            query = command.replace(q, "").strip()
            speak(f"Let me search that for you, sir.")
            webbrowser.open(f"https://www.google.com/search?q={query.replace(' ', '+')}")
            return True
    return False

# ──────────────────────────────────────────────
#  HELP
# ──────────────────────────────────────────────
def show_help():
    speak("""Here is what I can do, sir:
    Open apps like Notepad, Chrome, Spotify.
    Open websites like YouTube, Gmail, GitHub.
    Open your folders: Desktop, Downloads, Documents.
    Open or share files by name.
    Control system: volume, screenshot, shutdown, restart, lock.
    Set reminders with a time in minutes or hours.
    Tell the time or date.
    Search Google for anything.
    Tell you a joke.
    Say goodbye or exit to shut me down.""")

# ──────────────────────────────────────────────
#  PROCESS COMMAND
# ──────────────────────────────────────────────
def process(command):
    if not command:
        return True

    # Exit
    if any(x in command for x in ["goodbye", "good bye", "bye", "exit", "quit", "shutdown jarvis", "stop"]):
        speak("Goodbye, sir. Stay safe.")
        sys.exit(0)

    # Help
    if "help" in command or "what can you do" in command:
        show_help()
        return True

    # Time / Date
    if tell_time(command): return True

    # Joke
    if tell_joke(command): return True

    # Reminder
    if set_reminder(command): return True

    # System control
    if system_control(command): return True

    # Open folder
    if open_folder(command): return True

    # Share file
    if share_file(command): return True

    # Open file
    if open_file(command): return True

    # Open app
    if open_app(command): return True

    # Open website
    if open_website(command): return True

    # Search
    if search_google(command): return True

    # AI / question answer
    if answer_question(command): return True

    # Fallback
    speak(f"I'm not sure how to handle that. Try saying help for a list of commands.")
    return True

# ──────────────────────────────────────────────
#  MAIN LOOP
# ──────────────────────────────────────────────
def main():
    # Start reminder background thread
    t = threading.Thread(target=reminder_checker, daemon=True)
    t.start()

    greet()

    while True:
        command = listen()
        if command:
            process(command)

if __name__ == "__main__":
    main()
