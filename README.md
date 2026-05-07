# Python GUI Chat Application

This is a real-time multi-client chat application built using Python. It uses socket programming for communication, threading for handling multiple clients, and Tkinter for the graphical user interface.

---

## Features

* Client-server architecture using sockets
* Real-time messaging between users
* Supports multiple clients (group chat)
* Uses threading for simultaneous sending and receiving
* GUI-based client using Tkinter
* Graceful handling of client disconnection

---

## Tech Stack

* Python
* Socket Programming
* Threading
* Tkinter

---

## Project Structure

```
chat_app_v2/
│
├── server.py   # Handles connections and message broadcasting
├── gui.py      # GUI client for chat interaction
└── README.md
```

---

## How to Run

### 1. Start the server

```
python server.py
```

### 2. Run the client

```
python gui.py
```

### 3. Open multiple clients

Run the client multiple times in separate terminals to simulate different users.

---

## How It Works

The server listens for incoming connections.
Each client connects to the server and sends a username.
Messages sent by a client are received by the server and broadcast to all connected clients.
The GUI handles user input and displays messages in real time.

---

## Possible Improvements

* Add a login screen for username input inside the GUI
* Support private messaging
* Improve message layout (left/right alignment)
* Add file sharing support
* Extend to work over a local network

---

## Author

Built as a learning project to understand networking and GUI integration in Python.
