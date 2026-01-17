# 🎙️ KenndowC4 Voice AI API

## 📌 Overview

KenndowC4 is an intelligent voice-based AI assistant that processes audio input, transcribes it, generates conversational responses, and converts them back to speech. The API provides a complete voice-to-voice interaction system using cutting-edge AI models.

### Main Goal

This project demonstrates:

* **Real-time audio processing** with Whisper
* **Advanced reasoning** with GPT models
* **Natural text-to-speech** conversion
* **Complete voice AI pipeline** integration
* **Modern REST API** architecture

---

## 🚀 Features

* 🎤 **Audio transcription** using Groq Whisper (Large V3)
* 🧠 **Intelligent reasoning** with GPT-OSS-120B
* 🔊 **Natural voice synthesis** using Canopy Labs Orpheus
* ⚡ **Fast streaming responses**
* 🌐 **CORS enabled** for web integration
* 🇩🇴 **Personalized AI** with Dominican cultural context

---

## ⚙️ Tech Stack

### Backend
* **FastAPI** - Modern async web framework
* **Python 3.10+** - Programming language
* **Uvicorn** - ASGI server

### AI Services
* **Groq API** - Whisper transcription & LLM reasoning
* **Whisper Large V3** - Audio transcription
* **GPT-OSS-120B** - Language model for reasoning
* **Canopy Labs Orpheus V1** - Text-to-speech synthesis

### Additional Libraries
* **python-dotenv** - Environment management
* **python-multipart** - File upload handling

---

## 🔌 API Endpoint

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/upload-audio` | Upload audio file and receive AI voice response |

### Request

```bash
curl -X POST "http://localhost:8000/upload-audio" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@audio.wav"
```

### Response

Returns a WAV audio file containing the AI's spoken response.

---



## ▶️ How to Run the Project

### 1️⃣ Clone the repository

```bash
git clone <repository-url>
cd voice-ai-api
```

### 2️⃣ Create virtual environment

```bash
python -m venv venv
```

### 3️⃣ Activate virtual environment

**Windows**
```bash
venv\Scripts\activate
```

**Linux / Mac**
```bash
source venv/bin/activate
```

### 4️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 5️⃣ Configure environment variables

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key_here
```

### 6️⃣ Run the API

```bash
uvicorn src.main:app --reload
```

The API will be available at `http://localhost:8000`

---

## 🔑 Getting API Keys

### Groq API Key

1. Visit [Groq Console](https://console.groq.com)
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new API key
5. Copy and paste into your `.env` file

---

## 📖 API Documentation

Once running, visit:
* **Swagger UI**: `http://localhost:8000/docs`
* **ReDoc**: `http://localhost:8000/redoc`

---

## 🎯 How It Works

### Complete Voice Pipeline

```
1. 🎤 Audio Upload
   ↓
2. 📝 Transcription (Whisper Large V3)
   ↓
3. 🧠 AI Reasoning (GPT-OSS-120B)
   ↓
4. 🔊 Speech Synthesis (Orpheus V1)
   ↓
5. 📦 Audio Response (WAV)
```

### AI Personality

**KenndowC4** is designed to be:
* Friendly and approachable
* Natural and conversational
* Helpful and informative
* Dominican cultural context
* Created by Kenedy

---

## 🧪 Testing

### Using cURL

```bash
curl -X POST "http://localhost:8000/upload-audio" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@your_audio.wav" \
  --output response.wav
```

---

## 🌐 CORS Configuration

The API allows requests from:
* `http://localhost:3000` (React default)
* `http://localhost:5173` (Vite default)

To add more origins, edit `src/main.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://your-frontend-url"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

## 📋 Requirements

Create a `requirements.txt` file:

```txt
fastapi
uvicorn[standard]
groq
python-dotenv
python-multipart
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.



---



## 👨‍💻 Author

Created by **Kenedy** (KenndowC4)
