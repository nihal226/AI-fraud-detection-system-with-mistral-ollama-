# 🛡️ AI Fraud Detection System

A rule-based fraud detection system enhanced with AI-powered transaction analysis using **FastAPI**, **Ollama**, and **Mistral**.

## 📌 Project Overview

This project analyzes transaction details and determines a fraud risk level using predefined rules. The results are then sent to a local LLM (Mistral via Ollama), which provides a human-readable explanation of the risk assessment.

---

## 🚀 Features

- Rule-Based Fraud Detection
- Risk Scoring System
- AI-Powered Fraud Analysis
- FastAPI Backend
- Interactive Frontend
- Local LLM Integration using Ollama
- Swagger API Documentation

---

## 🛠️ Tech Stack

### Backend
- Python
- FastAPI
- Pydantic
- Requests

### Frontend
- HTML
- CSS
- JavaScript

### AI
- Ollama
- Mistral

---

## 📂 Project Structure

```text
LLM integration/
│
├── backend/
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── index.html
│   └── app.js
│
└── README.md
```

---

## ⚙️ Fraud Detection Rules

### Large Amount

Transaction amount greater than ₹1000

Score: +40

### Very Large Amount

Transaction amount greater than ₹5000

Score: +30

### Night Transaction

Transaction occurs between 00:00 and 04:59

Score: +20

### Suspicious Merchant

Merchant name is:

- unknown
- fake
- test
- temp

Score: +30

---

## 📊 Risk Classification

| Score Range | Risk Level |
|------------|------------|
| 0 - 39 | Low |
| 40 - 69 | Medium |
| 70+ | High |

---

## 🤖 AI Analysis

After rule evaluation, transaction details are sent to the local Mistral model.

The AI generates:

- Fraud explanation
- Risk reasoning
- Transaction assessment

---

## 🔧 Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-fraud-detection-system.git
cd ai-fraud-detection-system
```

### Install Dependencies

```bash
pip install -r backend/requirements.txt
```

### Install Ollama

Download and install Ollama:

https://ollama.com

Pull Mistral:

```bash
ollama pull mistral
```

---

## ▶️ Running the Project

### Start Ollama

```bash
ollama serve
```

### Start FastAPI

From the project root:

```bash
uvicorn backend.main:app --reload
```

Backend:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

### Open Frontend

Open:

```text
frontend/index.html
```

in your browser.

---

## 🧪 Sample Test Transaction

```json
{
  "amount": 7000,
  "merchant": "fake",
  "time": "02:30"
}
```

Expected Result:

```json
{
  "risk": "High",
  "risk_score": 120
}
```

---

## 📡 API Endpoint

### Check Transaction

```http
POST /api/check-transaction
```

Request:

```json
{
  "amount": 1500,
  "merchant": "Amazon",
  "time": "14:30"
}
```

Response:

```json
{
  "status": "ok",
  "risk": "Medium",
  "risk_score": 40,
  "rules_triggered": [
    "Large Amount"
  ],
  "llm_reason": "The transaction was classified as medium risk because..."
}
```

---

## 🔮 Future Improvements

- Transaction History Storage
- PostgreSQL Integration
- User Authentication
- Behavioral Analysis
- Machine Learning Fraud Detection
- Real-Time Monitoring Dashboard

---

## 👨‍💻 Author

Muhammed Nihal

NIT Calicut

AI-Powered Fraud Detection System using FastAPI and Mistral
