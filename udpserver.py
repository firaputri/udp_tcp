import socket
import threading

HOST = "127.0.0.1"
PORT = 9000

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST, PORT))

print("Server aktif...")

client_addr = None

def receive():
    global client_addr
    while True:
        data, addr = server.recvfrom(1024)
        client_addr = addr
        print("\nClient :", data.decode())

threading.Thread(target=receive, daemon=True).start()

while True:
    if client_addr is None:
        continue

    pesan = input("Server : ")
    server.sendto(pesan.encode(), client_addr)