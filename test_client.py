import asyncio
import websockets

async def test():
    uri = "ws://127.0.0.1:8000/ws"
    async with websockets.connect(uri) as websocket:

        messages = [
            "Book appointment",
            "Cardiologist",
            "Tomorrow",
            "10:00"
        ]

        for msg in messages:
            print(f"Sending: {msg}")
            await websocket.send(msg)
            response = await websocket.recv()
            print(f"Response: {response}")

asyncio.run(test())