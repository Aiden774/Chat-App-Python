import socket
import threading

client = socket.socket()
client.connect(("localhost", 9999))

# 🔥 Receive messages
def receive_messages():
    while True:
        try:
            message = client.recv(1024).decode()
            if not message:
                break
            print("\nServer:", message)
        except:
            break

# 🔥 Start receiving thread
thread = threading.Thread(target=receive_messages)
thread.start()

# 🔥 Send messages
while True:
    message = input("You: ")

    if message.lower() == "bye":
        break

    client.send(message.encode())

client.close()