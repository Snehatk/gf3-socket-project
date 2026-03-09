import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import socket
import numpy as np

from gf3.codec import GF3Repetition11
from gf3.utils import gf3_to_message

HOST = "0.0.0.0"
PORT = 5000

codec = GF3Repetition11()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))

server.listen(1)

print("Receiver waiting for connection...")

conn, addr = server.accept()

print("Connected with:", addr)

data = conn.recv(100000).decode()

symbols = np.array(list(map(int, data.split(","))))

print("Encoded symbols received:", symbols)

# simulate channel noise
noisy = codec.add_noise(symbols, error_rate=0.15)

print("After noise:", noisy)

decoded = codec.decode(noisy)

message = gf3_to_message(decoded)

print("Decoded message:", message)

conn.close()