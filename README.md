# 🐦‍⬛ RAVEN — Personal AI Assistant

**RAVEN** is an AI-powered personal desktop assistant inspired by JARVIS. It is designed to bring intelligent conversations, voice interaction, and local computer automation together in one application.

The goal is to build an assistant that can understand natural language, interact with the user's computer, and operate both online and offline wherever possible.

> **Project Status:** Early Development 🚧

## ✨ Planned Features

- 🧠 **AI Conversations:** Intelligent responses powered by NVIDIA-hosted Nemotron.
- 👏 **Double-Clap Activation:** Activate RAVEN using two consecutive claps.
- 🎙️ **Voice Recognition:** Understand spoken commands using offline speech recognition.
- 🔊 **Voice Responses:** Respond through offline text-to-speech.
- 💻 **Computer Automation:** Execute supported local computer commands.
- 🌐 **Online AI Mode:** Use cloud AI when an internet connection is available.
- 🔌 **Offline Mode:** Support local commands and offline functionality without internet.
- 🖥️ **Desktop Interface:** A dedicated graphical interface (planned).

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| NVIDIA API | AI intelligence |
| Nemotron 3.5 Lightning | Language model |
| OpenAI Python SDK | API communication |
| python-dotenv | Environment variable management |
| NumPy | Audio processing (planned) |
| SoundDevice | Microphone input (planned) |
| Vosk | Offline speech recognition (planned) |
| pyttsx3 | Offline text-to-speech (planned) |

## 📁 Project Structure

```text
RAVEN/
│
├── main.py          # Main application
├── .env             # API credentials (private)
├── .gitignore       # Git exclusions
└── README.md        # Project documentation
```

Additional modules will be introduced as development progresses.

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd raven
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**
```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install openai python-dotenv
```

### 4. Configure NVIDIA API

Create a `.env` file in the project root:

```env
NVIDIA_API_KEY=your_nvidia_api_key
```

Get an API key from the [NVIDIA Developer Platform](https://build.nvidia.com/).

### 5. Run RAVEN

```bash
python main.py
```

## 🔐 Security

- API credentials are stored in environment variables.
- The `.env` file must never be committed to GitHub.
- `.gitignore` excludes sensitive configuration and temporary Python files.

## 🗺️ Development Roadmap

- [x] Initial Python project setup
- [x] NVIDIA API integration
- [x] Basic AI conversation functionality
- [ ] Double-clap activation
- [ ] Microphone integration
- [ ] Offline speech recognition
- [ ] Offline voice responses
- [ ] Local computer automation
- [ ] Online/offline mode switching
- [ ] Desktop graphical interface

## 🎯 Vision

RAVEN aims to become a personal AI ecosystem that combines voice interaction, intelligent reasoning, and computer automation while prioritizing privacy, offline capabilities, and user control.

**Built with Python. Inspired by the future.**

---

*RAVEN is an independent personal development project and is not affiliated with NVIDIA or OpenAI.*
