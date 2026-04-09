import socket
import threading
import os

HOST = "127.0.0.1"
PORT = 5000

def handle_client(conn, addr):
    print("Connected:", addr)

    filename = conn.recv(1024).decode().strip()

    if os.path.exists(filename):
        filesize = os.path.getsize(filename)
        conn.send(str(filesize).encode())

        with open(filename, "rb") as f:
            while True:
                data = f.read(1024)
                if not data:
                    break
                conn.send(data)

        print("File sent:", filename)

    else:
        conn.send("0".encode())

    conn.close()


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("Server listening on port", PORT)

while True:
    conn, addr = server.accept()
    thread = threading.Thread(target=handle_client, args=(conn, addr))
    thread.start()