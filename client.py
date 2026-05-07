import socket
import threading

client = socket.socket()
client.connect(("localhost", 9999))

username = input("Enter your username: ")
client.send(username.encode())

def receive():
    while True:
        try:
            message = client.recv(1024).decode()
            print(message)
        except:
            print("\nDisconnected from server.")

            break

def write():
    while True:
        message = input()

        if message.lower() == "bye":
            client.send(f"{username} left the chat!".encode())
            client.close()
            break

        full_message = f"{username}: {message}"
        client.send(full_message.encode())

thread1 = threading.Thread(target=receive)
thread1.start()

thread2 = threading.Thread(target=write)
thread2.start()