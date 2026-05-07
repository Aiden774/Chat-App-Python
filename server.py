import socket
import threading

server = socket.socket()
server.bind(("localhost", 9999))
server.listen()

print("Server started... Waiting for connections...")

clients = []
usernames = []

# 🔥 send message to all clients
def broadcast(message):
    for client in clients:
        try:
            client.send(message)
        except:
            pass

# 🔥 handle each client
def handle_client(client):
    while True:
        try:
            message = client.recv(1024)

            if not message:
                break

            decoded_msg = message.decode()

            # 🔥 detect if user is leaving
            if "left the chat" in decoded_msg:
                
                break

            broadcast(message)

        except:
            break

    # 🔥 remove client safely
    if client in clients:
        index = clients.index(client)
        clients.remove(client)
        client.close()

        username = usernames[index]
        usernames.remove(username)

        print(f"{username} disconnected.")
        broadcast(f"{username} left the chat!".encode())

# 🔥 accept new clients
def receive():
    while True:
        client, address = server.accept()
        print("Connected with", address)

        username = client.recv(1024).decode()

        usernames.append(username)
        clients.append(client)

        print(f"{username} joined the chat!")
        broadcast(f"{username} joined the chat!".encode())

        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

# 🔥 start server
receive()