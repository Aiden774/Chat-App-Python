import socket

server = socket.socket()
server.bind(("localhost", 9999))
server.listen(1)

print("Waiting for connection...")

client_socket, address = server.accept()
print("Connected to:", address)

# 🔥 Receive ONE message
message = client_socket.recv(1024).decode()
print("Client says:", message)

client_socket.close()
server.close()