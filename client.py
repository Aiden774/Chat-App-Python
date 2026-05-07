import socket

client = socket.socket()
client.connect(("localhost", 9999))

# 🔥 Send messages continuously
while True:
    message = input("You: ")

    if message.lower() == "bye":
        break

    client.send(message.encode())

client.close()