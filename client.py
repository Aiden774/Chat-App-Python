
import socket

client = socket.socket()

client.connect(("localhost", 9999))

print("Connected to server!")

client.close()