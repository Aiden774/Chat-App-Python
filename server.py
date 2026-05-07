import socket
import threading

server = socket.socket()
server.bind(("localhost", 9999))
server.listen(1)

print("Waiting for connection...")

client_socket, address = server.accept()
print("Connected to:", address)

# 🔥 receive username first
username = client_socket.recv(1024).decode()
print(f"{username} joined the chat!")

# 🔥 receive messages
def receive_messages():
    while True:
        try:
            message = client_socket.recv(1024).decode()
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

    full_message = f"Server: {message}"
    client_socket.send(full_message.encode())

client_socket.close()
server.close()