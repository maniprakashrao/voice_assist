# J.A.R.V.I.S. // Tactical Voice-Enabled AI Assistant

A full-stack, real-time conversational AI voice assistant inspired by J.A.R.V.I.S., featuring a futuristic Mark VII HUD web interface, live 60fps acoustic frequency visualization, real-time speech transcription, and neural British voice synthesis.

---

## Core Architecture & Voice Pipeline

The application chains a complete end-to-end conversational pipeline:

```text
[Microphone Input] ──▶ [Web Speech API (STT)] ──▶ [Flask Backend + LLM] ──▶ [Edge-TTS Neural Audio] ──▶ [HUD Audio Visualizer]
```

1. **Audio Capture & Live Visualization:** Uses the browser's **Web Audio API** (`AnalyserNode` with 48kHz real-time FFT) to drive a 60fps HTML5 Canvas HUD core that reacts dynamically to voice frequencies and system states (`IDLE`, `LISTENING`, `PROCESSING`, `SPEAKING`).
2. **Automatic Speech Recognition (ASR):** Uses the browser-native **Web Speech API** (`SpeechRecognition`) with `interimResults` enabled to stream live, word-by-word transcription into the scrollable Comms Transcript pane and automatically detect when the user finishes speaking.
3. **LLM Integration & Persona:** A **Flask** backend maintains conversational context and queries either **Groq Cloud** (`openai/gpt-oss-120b` for low-latency cloud deployment) or **Ollama** (`llama3.2` for 100% offline local execution), shaped by a tactical J.A.R.V.I.S. system prompt.
4. **Neural Text-to-Speech (TTS):** Synthesizes responses into natural-sounding British English speech (`en-GB-RyanNeural`) using `edge-tts`, streaming base64-encoded audio back to the HUD for playback and continuous hands-free conversation loops.

---

## Features

* **Mark VII Tactical HUD:** Responsive 3-column sci-fi interface built with pure HTML5, CSS3, and vanilla JavaScript featuring live telemetry metrics, response latency tracking (ms), and rotating segmented reactor rings.
* **Live Comms Transcript:** Fixed-height scrollable conversation pane with custom futuristic scrollbars and a real-time amber live-stream bubble displaying speech as it is recognized.
* **Zero-Click Continuous Loop:** Automatically resumes listening immediately after J.A.R.V.I.S. finishes speaking.
* **Dual Deployment Modes:** Supports both **24/7 Cloud Hosting** (Render + Groq API) and **100% Local Offline Execution** (Ollama).

---

## Project Structure

```text
voice_assist/
├── server.py              # Flask server handling /ask inference & neural TTS generation
├── requirements.txt       # Python dependencies for production deployment
├── README.md              # Project documentation
└── templates/
    └── index.html         # J.A.R.V.I.S. HUD UI, Canvas visualizer & Web Speech client
```

---

## Tech Stack

* **Frontend:** HTML5 Canvas, CSS3 Grid/Flexbox, Vanilla JavaScript, Web Audio API, Web Speech API
* **Backend:** Python 3, Flask, Gunicorn
* **AI & Speech Engines:** Groq API (`openai/gpt-oss-120b`), Ollama (`llama3.2` local fallback), `edge-tts` (`en-GB-RyanNeural`)

---

## Local Setup & Installation

### 1. Clone the Repository
```bash
git clone [https://github.com/maniprakashrao/voice_assist.git](https://github.com/maniprakashrao/voice_assist.git)
cd voice_assist
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variable
Create a free API key at [console.groq.com](https://console.groq.com) and set it in your terminal:

**Windows (PowerShell):**
```powershell
$env:GROQ_API_KEY="your_groq_api_key_here"
```

**macOS / Linux:**
```bash
export GROQ_API_KEY="your_groq_api_key_here"
```

### 4. Run the Application
```bash
python server.py
```
Open **Google Chrome** or **Microsoft Edge** and navigate to `http://127.0.0.1:5000`. Click **INITIALIZE VOICE LINK** (or tap the central reactor core) and grant microphone permissions.

---

## Cloud Deployment (Render)

To host the assistant online for 24/7 access across desktop and mobile devices:

1. Push this repository to GitHub.
2. Create a new **Web Service** on [Render](https://render.com) connected to your repository.
3. Configure the build and start settings:
   * **Build Command:** `pip install -r requirements.txt`
   * **Start Command:** `gunicorn server:app`
4. Add `GROQ_API_KEY` under **Environment Variables** in the Render dashboard.
5. Deploy and access via your generated `https://*.onrender.com` URL *(HTTPS is required by modern browsers to enable microphone access)*.

---

## Browser Compatibility Note

Because this project relies on the browser-native `SpeechRecognition` API for zero-latency speech-to-text, **Google Chrome**, **Microsoft Edge**, or **Android Chrome** are recommended for full voice input support.
