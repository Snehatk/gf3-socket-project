import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import socket

from gf3.codec import GF3Repetition11
from gf3.utils import message_to_gf3

HOST = "127.0.0.1"
PORT = 5000

codec = GF3Repetition11()

message = input("Enter message to send: ")

symbols = message_to_gf3(message)

print("GF3 symbols:", symbols)

encoded = codec.encode(symbols)

print("Encoded symbols:", encoded)

data = ",".join(map(str, encoded))

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

s.connect((HOST, PORT))

s.send(data.encode())

print("Message sent successfully!")

s.close()