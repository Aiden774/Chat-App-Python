import socket

server = socket.socket()
server.bind(("localhost", 9999))
server.listen(1)

print("Waiting for connection...")

client_socket, address = server.accept()
print("Connected to:", address)

# 🔥 Receive messages continuously
while True:
    message = client_socket.recv(1024).decode()

    if not message:
        break

    print("Client:", message)

client_socket.close()
server.close()