# Agent X: Lightning-Fast Local Screen Assistant 🚀

Agent X is a privacy-first, high-speed local desktop voice assistant that can **see your screen** and answer your queries, debug your code, explain what is open, or help you brainstorm. 

By utilizing **Windows Native OCR (`Windows.Media.Ocr`)** and a fast local text model via **Ollama**, Agent X extracts and analyzes desktop text in real-time, delivering response latencies of **under 1.5 seconds**.

---

## 🛠️ Key Features

- **Real-Time Desktop Sight:** Captures your screen and reads all text using Windows native API bindings in under **0.1 seconds**.
- **Voice Control & Speech Feedback:** Hands-free voice interface with high-sensitivity microphone activation, speaking back to you using `pyttsx3`.
- **Keyboard Fallback:** Seamlessly shifts to console keyboard input if you prefer to type or are in a noisy environment.
- **Privacy-First & Fully Local:** Everything runs entirely on your machine. No screenshots, audio, or queries are sent to external cloud servers.
- **Fast Local LLM:** Orchestrated using the highly optimized **`llama3.2`** text model via Ollama.

---

## 🏗️ How it Works under the Hood

1. **Voice Input:** You speak a command (e.g. *"Can you see what code is open?"*).
2. **High-Speed Screen Extraction:** The script captures a screenshot and performs OCR using the built-in Windows 10/11 Media OCR engine.
3. **Context Injection:** The extracted text is dynamically injected into a temporary context window.
4. **Local LLM Inference:** The query and context are sent to the local `llama3.2` model via Ollama.
5. **Speech Response:** The generated answer is spoken back to you via your system's text-to-speech engine.

---

## 📋 Prerequisites

- **OS:** Windows 10 or Windows 11 (required for WinRT native OCR).
- **LLM Engine:** [Ollama](https://ollama.com) installed and running.
- **Python:** Version 3.10 to 3.13.

---

## 🚀 Installation & Setup

### Step 1: Install Ollama and pull the model
Download and install Ollama from [ollama.com](https://ollama.com). Open a command prompt and download the default model:
```bash
ollama pull llama3.2
```

### Step 2: Install dependencies
Install the required packages using the project `requirements.txt`:
```bash
pip install -r requirements.txt
```

### Step 3: Run Agent X
Run the assistant script:
```bash
python agentx.py
```

---

## 🗣️ Things to Try Asking Agent X

Once Agent X is online, try asking it about your current screen context:
- *"What window do I have open?"*
- *"Explain the code currently visible in my editor."*
- *"Do you see any error message or warning on my screen?"*
- *"What chats do you see open in WhatsApp?"*

To shutdown the assistant, simply say **"exit"**, **"quit"**, or **"goodbye"** (or type it in the console).

---

## 📂 Project Directory Structure

- **`agentx.py`**: The primary screen assistant application (optimized voice & OCR loop).
- **`agent.py`**: A simple terminal-based chatbot prototype using Ollama.
- **`speak.py`**: Test script for verifying the system's text-to-speech engine (`pyttsx3`).
- **`voice.py`**: Test script for verifying your microphone input and Google speech recognition API.
- **`requirements.txt`**: List of all required Python packages.
