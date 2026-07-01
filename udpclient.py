import socket
import threading

HOST = "127.0.0.1"
PORT = 9000

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# WAJIB bind agar punya port sendiri
client.bind(("127.0.0.1", 0))


def receive():
    while True:
        data, addr = client.recvfrom(1024)
        print("\nServer :", data.decode())

threading.Thread(target=receive, daemon=True).start()

while True:
    pesan = input("Client : ")

    client.sendto(pesan.encode(), (HOST, PORT))

    if pesan.lower() == "exit":
        break

client.close()