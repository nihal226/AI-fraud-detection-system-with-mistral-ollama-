from fastapi import FastAPI
app = FastAPI()
from pydantic import BaseModel
import requests
import json
class Transaction(BaseModel):
    amount: float
    merchant: str
    time: str
@app.get("/")
def home():
    return {
        "project": "AI Fraud Detection System",
        "version": "1.0"
    }

@app.get("/health")
def health():
    return {
        "status": "running",
        "llm_model": "mistral"
    }

@app.post("/api/check-transaction")
def check_transaction(transaction: Transaction):
    # Placeholder for transaction checking logic
    amount = transaction.amount
    time = transaction.time
    score = 0
    rules_triggered = []

# Large transaction
    if amount > 1000:
        score += 40
        rules_triggered.append("Large Amount")

# Very large transaction
    if amount > 5000:
        score += 30
        rules_triggered.append("Very Large Amount")

# Night transaction
    hour = int(time.split(":")[0])

    if hour >= 0 and hour <= 4:
        score += 20
        rules_triggered.append("Night Transaction")

# Suspicious merchants
    suspicious_merchants = [
        "unknown",
        "fake",
        "test",
        "temp"
    ]

    if transaction.merchant.lower() in suspicious_merchants:
        score += 30
        rules_triggered.append("Suspicious Merchant")

# Final classification
    if score >= 70:
        risk = "High"
    elif score >= 40:
        risk = "Medium"
    else:
        risk = "Low"

    # Build a concise prompt for the local LLM
    prompt = f"""
    You are a fraud detection analyst.

    Transaction Details:
    Amount: ${amount}
    Merchant: {transaction.merchant}
    Time: {time}

    Rule-Based Analysis:
    Risk Score: {score}
    Risk Level: {risk}

    Triggered Rules:
    {", ".join(rules_triggered) if rules_triggered else "None"}

    Explain in 2-3 sentences why this transaction received this risk level.
    """

    llm_reason = "Pending LLM analysis"
    try:
        url = "http://127.0.0.1:11434/api/generate"
        payload = {
            "model": "mistral",
            "prompt": prompt,
            "stream": False
        }
        resp = requests.post(url, json=payload, timeout=10)
        # Try to parse JSON response; otherwise use raw text
        try:
            body = resp.json()
            # Ollama responses vary; attempt common fields
            if isinstance(body, dict):
                # Look for text in common keys
                for key in ("text", "response", "output", "result", "data"):
                    if key in body and isinstance(body[key], str):
                        llm_reason = body[key]
                        break
                else:
                    # Fallback to stringified JSON
                    llm_reason = json.dumps(body)
            else:
                llm_reason = str(body)
        except ValueError:
            llm_reason = resp.text[:1000]
    except Exception as e:
        llm_reason = f"LLM call failed: {e}"

    return {
    "status": "ok",
    "risk": risk,
    "risk_score": score,
    "rules_triggered": rules_triggered,
    "llm_reason": llm_reason,
    "data": transaction.model_dump()
    }