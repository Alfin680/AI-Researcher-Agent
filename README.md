# Autonomous AI Researcher Agent 🤖

A local-first autonomous agent capable of multi-step reasoning, web research, and file management. Built with a "Hybrid Compute" architecture (Local Llama 3.2 + Cloud Llama 3 70B).

## 🚀 Features
* **Autonomous ReAct Loop:** The agent "thinks" before it acts (Reason -> Act -> Observe).
* **Hybrid AI Engine:** Switches between Local Inference (Ollama/Llama 3.2) and Cloud Inference (Groq/Llama 3 70B) via environment variables.
* **Real-time Dashboard:** Cyberpunk-styled React UI to visualize the agent's internal thought process.
* **Tool Use:** Equipped with web search (DuckDuckGo), HTML scraping, and file system access.
* **Defensive Engineering:** Implemented strict JSON parsing guardrails to handle SLM (Small Language Model) hallucinations.

## 🛠️ Tech Stack
* **Backend:** Python, FastAPI, LangChain
* **AI:** Ollama (Local), Groq (Cloud), Llama 3.2 & 3.0
* **Frontend:** React, Vite, CSS Modules

## ⚡ Quick Start

### 1. Backend

cd backend
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate
pip install -r requirements.txt

# Start the brain
ollama pull llama3.2
uvicorn app.main:app --reload

### 2. Frontend

cd frontend
npm install
npm run dev

### 3. Environment

APP_ENV=production # or 'local'
GROQ_API_KEY=your_key_here

