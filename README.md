# 🤖 JARVIS AI Assistant

A powerful Python-based AI assistant inspired by JARVIS from Iron Man.

This project uses the DeepSeek API, speech recognition, text-to-speech, desktop automation, and web services to create a voice-controlled personal assistant capable of performing various tasks on your computer.

---

## ✨ Features

### 🎤 Voice Interaction

* Speech-to-text voice commands
* Natural text-to-speech responses
* Hands-free operation

### 🧠 AI-Powered Responses

* Powered by DeepSeek AI
* Intelligent conversations
* Answers general knowledge questions

### 💻 Computer Control

* Open applications
* Open websites
* Control system volume
* Take screenshots
* Launch productivity tools

### 🌐 Real-Time Information

* Weather updates
* Google searches
* Wikipedia summaries
* YouTube playback

### 🌍 Multi-Language Support

Supports translation between major languages including:

* English
* Hindi
* Chinese
* Japanese
* Russian
* Spanish

---

## 🛠 Technologies Used

* Python 3
* DeepSeek API
* SpeechRecognition
* Pyttsx3
* PyAutoGUI
* Wikipedia API
* Google Translate
* Requests
* PyWhatKit

---

## 📦 Installation

### Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/JARVIS-AI.git
cd JARVIS-AI
```

### Install Dependencies

```bash
pip install openai pyttsx3 speechrecognition pyaudio pyautogui psutil wikipedia keyboard pywhatkit googletrans==4.0.0-rc1 requests opencv-python pillow
```

If PyAudio fails:

```bash
pip install pipwin
pipwin install pyaudio
```

---

## 🔑 API Setup

1. Create an account on DeepSeek.
2. Generate an API Key.
3. Open `main.py`.
4. Replace:

```python
DEEPSEEK_API_KEY = "PASTE_YOUR_API_KEY_HERE"
```

with your actual API key.

---

## ▶️ Running the Project

```bash
python main.py
```

---

## 🎯 Example Commands

```text
Open Chrome
Open YouTube
Open Notepad
What is Artificial Intelligence?
Who is Elon Musk?
Search Python tutorials
Play Believer song
Take screenshot
Volume up
Mute system
Translate hello into Japanese
What is the weather today?
```

---

## 📁 Project Structure

```text
JARVIS-AI/
│
├── main.py
├── README.md
└── requirements.txt
```

---

## ⚠️ Disclaimer

This project is for educational and personal-use purposes only.

Do not expose your API keys publicly.

Always review AI-generated automation code before running it on your system.

---

## 🚀 Future Improvements

* Wake word detection ("Hey Jarvis")
* Face recognition
* Long-term memory
* GUI Dashboard
* Local AI models (Ollama / Llama)
* Smart Home Integration
* Mobile App Control
* Autonomous Task Execution

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

Feel free to fork the repository and submit a pull request.

---

## 📜 License

This project is licensed under the MIT License.

---

### Made with ❤️ using Python and DeepSeek AI
