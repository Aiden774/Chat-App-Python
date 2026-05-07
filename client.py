import socket
import threading

client = socket.socket()
client.connect(("localhost", 9999))

# 🔥 take username
username = input("Enter your username: ")
client.send(username.encode())

# 🔥 receive messages
def receive_messages():
    while True:
        try:
            message = client.recv(1024).decode()
            if not message:
                break
            print(f"\n{message}")
        except:
            break

thread = threading.Thread(target=receive_messages)
thread.start()

# 🔥 send messages
while True:
    message = input("You: ")

    if message.lower() == "bye":
        break

    full_message = f"{username}: {message}"
    client.send(full_message.encode())

client.close()