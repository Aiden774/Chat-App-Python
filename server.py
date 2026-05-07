import socket

server = socket.socket()

server.bind(("localhost", 9999))

server.listen(1)

print("Waiting for connection...")

client_socket, address = server.accept()

print("Connected to:", address)

client_socket.close()
server.close()