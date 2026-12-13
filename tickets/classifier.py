import json
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv(Path(__file__).resolve().parent.parent / ".env")
client = genai.Client()  # reads GEMINI_API_KEY from .env

SYSTEM_PROMPT = """You classify customer support tickets.
Return a JSON object in this format:
{"category": "billing|technical|account|feature|other",
 "urgency": "low|medium|high",
 "summary": "one sentence summary"}"""

VALID_CATEGORIES = {"billing", "technical", "account", "feature", "other"}
VALID_URGENCIES = {"low", "medium", "high"}


def classify_ticket(title, description):
    try:
        response = client.models.generate_content(
           model="gemini-3.5-flash-lite",
            contents=f"Title: {title}\n\n{description}",
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                response_mime_type="application/json",
            ),
        )
        data = json.loads(response.text)
        category = data.get("category", "other")
        urgency = data.get("urgency", "medium")
        if category not in VALID_CATEGORIES:
            category = "other"
        if urgency not in VALID_URGENCIES:
            urgency = "medium"
        return category, urgency, data.get("summary", "")[:300]
    except Exception as e:
        print("Classification failed:", e)
        raise