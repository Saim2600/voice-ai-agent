from openai import OpenAI
from dotenv import load_dotenv
import json
import os

load_dotenv()

client = OpenAI()

USE_OPENAI = False  # 🔥 set True only if billing is active

def extract_intent(text):
    text_lower = text.lower()

    # ✅ MOCK MODE (for demo without API cost)
    if not USE_OPENAI:
        if "book" in text_lower:
            return {"intent": "book", "doctor": None, "date": None, "time": None}
        elif "cardio" in text_lower:
            return {"intent": "book", "doctor": "cardiologist", "date": None, "time": None}
        elif "derma" in text_lower:
            return {"intent": "book", "doctor": "dermatologist", "date": None, "time": None}
        elif "tomorrow" in text_lower:
            return {"intent": "book", "doctor": None, "date": "tomorrow", "time": None}
        elif "10" in text_lower:
            return {"intent": "book", "doctor": None, "date": None, "time": "10:00"}
        elif "cancel" in text_lower:
            return {"intent": "cancel"}
        else:
            return {"intent": "unknown"}

    # 🔥 REAL AI MODE (optional)
    prompt = f"""
Return ONLY JSON.

Format:
{{
  "intent": "book | cancel | reschedule | unknown",
  "doctor": null,
  "date": null,
  "time": null
}}

User: {text}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
    )

    content = response.choices[0].message.content

    try:
        start = content.find("{")
        end = content.rfind("}") + 1
        return json.loads(content[start:end])
    except:
        return {"intent": "unknown"}