import socketio
import numpy as np
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

# Create Socket.IO server
sio = socketio.AsyncServer(
    async_mode="asgi",
    cors_allowed_origins="*"
)

# Create FastAPI app
app = FastAPI()

# ---------------- API ----------------
@app.get("/api/error-graph")
async def error_graph(message: str):

    # Fake data for BER vs SNR graph
    snr = np.arange(0, 10)
    ber = np.exp(-snr)

    return {
        "snr": snr.tolist(),
        "ber": ber.tolist()
    }

# ---------------- SOCKET EVENTS ----------------
@sio.event
async def connect(sid, environ):
    print("Client connected:", sid)

@sio.event
async def send_message(sid, data):

    message = data["message"]

    print("Received:", message)

    decoded_message = message

    await sio.emit(
        "receive_message",
        {
            "original": message,
            "decoded": decoded_message
        }
    )

@sio.event
async def disconnect(sid):
    print("Client disconnected:", sid)

# Serve frontend files
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")

# Combine Socket.IO + FastAPI
app = socketio.ASGIApp(sio, app)