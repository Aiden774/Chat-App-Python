import socket

client = socket.socket()
client.connect(("localhost", 9999))

# 🔥 Send ONE message
client.send("Hello Server!".encode())

client.close()