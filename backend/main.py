from fastapi import FastAPI, WebSocket
from agent.agent import extract_intent
from scheduler.appointment_engine import *
from memory.redis_client import *
from utils.datetime_parser import parse_date, parse_time

import time
import uuid

app = FastAPI()

@app.get("/")
def home():
    return {"status": "running"}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    session_id = str(uuid.uuid4())

    while True:
        start = time.time()
        text = await websocket.receive_text()

        try:
            session_data = get_session(session_id) or {}
        except:
            session_data = {}

        try:
            intent_data = extract_intent(text)
            intent = intent_data.get("intent")
        except Exception as e:
            await websocket.send_text("Error processing request")
            continue

        if intent_data:
            session_data.update({k: v for k, v in intent_data.items() if v})

        if session_data.get("date"):
            session_data["date"] = parse_date(session_data["date"])

        if session_data.get("time"):
            session_data["time"] = parse_time(session_data["time"])

        if session_data.get("intent") == "book":

            if not session_data.get("doctor"):
                response = "Which doctor do you want?"

            elif not session_data.get("date"):
                response = "Which date?"

            elif not session_data.get("time"):
                slots = check_availability(session_data["doctor"], session_data["date"])
                response = f"Available slots: {slots}. Please select one."

            else:
                response = book_appointment(
                    session_id,
                    session_data["doctor"],
                    session_data["date"],
                    session_data["time"]
                )
                session_data = {}

        elif intent == "cancel":
            response = cancel_appointment(session_id)
            session_data = {}

        else:
            response = "Sorry, I didn't understand."

        save_session(session_id, session_data)

        latency = round((time.time() - start) * 1000, 2)
        await websocket.send_text(f"{response} (Latency: {latency} ms)")