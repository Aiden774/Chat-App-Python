import socket
import threading
import tkinter as tk

# 🔥 connect to server
client = socket.socket()
client.connect(("localhost", 9999))

username = input("Enter your username: ")
client.send(username.encode())

# 🔥 GUI setup
window = tk.Tk()
window.title("Chat App")
window.geometry("400x500")

chat_area = tk.Text(window, height=20, width=50)
chat_area.pack(padx=10, pady=10)
chat_area.config(state=tk.DISABLED)

input_frame = tk.Frame(window)
input_frame.pack(pady=10)

input_area = tk.Entry(input_frame, width=30)
input_area.pack(side=tk.LEFT, padx=5)

# 🔥 safe UI update function
def display_message(message):
    chat_area.config(state=tk.NORMAL)
    chat_area.insert(tk.END, message + "\n")
    chat_area.see(tk.END)
    chat_area.config(state=tk.DISABLED)

# 🔥 receive messages (THREAD)
def receive():
    while True:
        try:
            message = client.recv(1024).decode()

            # 🔥 schedule UI update safely
            window.after(0, display_message, message)

        except:
            break

# 🔥 send message
def send_message():
    message = input_area.get()

    if message.strip() == "":
        return

    full_message = f"{username}: {message}"
    client.send(full_message.encode())

    input_area.delete(0, tk.END)

# 🔥 button
send_button = tk.Button(input_frame, text="Send", command=send_message)
send_button.pack(side=tk.LEFT)

# 🔥 Enter key
window.bind('<Return>', lambda event: send_message())

# 🔥 start thread
thread = threading.Thread(target=receive)
thread.daemon = True
thread.start()

# 🔥 run GUI
window.mainloop()