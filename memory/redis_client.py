import redis
import json

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

def save_session(session_id, data):
    r.set(session_id, json.dumps(data))

def get_session(session_id):
    data = r.get(session_id)
    return json.loads(data) if data else {}