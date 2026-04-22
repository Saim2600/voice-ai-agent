# 🎤 Real-Time Multilingual Voice AI Agent  
## Clinical Appointment Booking System

---

## 🚀 Overview
This project is a real-time AI-powered appointment booking system that simulates a healthcare assistant.  
It interacts with users through a conversational flow and manages appointment scheduling automatically.

The system supports:
- Booking appointments  
- Cancelling appointments  
- Multi-step conversations  
- Context retention using memory  
- Real-time communication using WebSockets  

---

## ⚙️ Tech Stack
- Backend: FastAPI (Python)  
- Communication: WebSockets  
- Memory: Redis  
- AI: Mock AI + OpenAI (optional)  
- Scheduling: Custom appointment engine  

---

## ✨ Features
- Real-time conversational AI agent  
- Multi-step appointment booking flow  
- Session-based contextual memory  
- Conflict detection (avoid double booking)  
- Latency measurement (<450 ms target)  
- Works without API (mock mode)  

---

## 🔁 Demo Flow

User: Book appointment  
→ Agent: Which doctor?  
→ User: Cardiologist  
→ Agent: Which date?  
→ User: Tomorrow  
→ Agent: Available slots  
→ User: 10:00  
→ Agent: Appointment booked  

---

## 🧠 System Architecture

User (Voice/Text)  
↓  
WebSocket (Real-Time Communication)  
↓  
AI Agent (Intent Extraction)  
↓  
Session Memory (Redis)  
↓  
Scheduler Engine  
↓  
Appointment Storage  
↓  
Response Generator  
↓  
WebSocket Response  

---

## ▶️ Setup Instructions

### 1. Clone Repository
git clone <https://github.com/Saim2600/voice-ai-agent.git>  
cd voice-ai-agent  

---

### 2. Create Virtual Environment
python3 -m venv venv  
source venv/bin/activate  

---

### 3. Install Dependencies
pip install -r requirements.txt  

---

### 4. Start Redis
brew install redis  
brew services start redis  

---

### 5. Run Server
uvicorn backend.main:app --reload  

---

### 6. Run Test Client
python3 test_client.py  

---

## 📊 Latency
The system logs response latency for each request.

Typical latency:
- Mock mode: ~50–200 ms  
- Target: <450 ms  

---

## ⚠️ Limitations
- Voice input/output (STT/TTS) not implemented  
- Multilingual support simulated (not real-time)  
- Uses mock AI if OpenAI quota is unavailable  

---

## 🔮 Future Improvements
- Add Speech-to-Text (Whisper)  
- Add Text-to-Speech (TTS)  
- Support Hindi & Tamil  
- Use PostgreSQL for persistent storage  
- Deploy on cloud (AWS/GCP)  

---

## 👨‍💻 Author
Sai Mhapasekar