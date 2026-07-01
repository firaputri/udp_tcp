import socket

HOST = 'localhost'
PORT = 9000

def start_udp_server():
    # socket (AF_INET, SOCK_DGRAM)
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
   
    # bind((HOST, PORT))
    server_socket.bind((HOST, PORT))
    print(f"UDP Server is running on {HOST}:{PORT}, menunggu datagram...")

    #loop
    while True:
        try:
            #data, addr = recvfrom(1024)
            data, addr = server_socket.recvfrom(1024)
            print(f"Menerima datagram dari client: {addr}: {data.decode('utf-8')}")

            #sock.sendto(data,addr)
            print(f"Mengirim balik (ech0) ke clien")
            server_socket.sendto(data, addr)

        except KeyboardInterrupt:
            print("\nServer dihentikan.")
            break
        
        server_socket.close()

if __name__ == "__main__":
    start_udp_server()










    pesan = "Halo Server UDP, ini paket datagram saya!"
    print(f"Mengirim ke {HOST}:{PORT} --> '{pesan}'")
    
    # sendto(pesan.encode(), (HOST, POST))
    client_socket.sendto(pesan, encode('utf-8'), (HOST, PORT))

    # data, addr = recvfrom(1024)
    data, addr = client_socket.recvfrom(1024)

    # print('Echo', data.decode())
    print(f"Echo dari server ({addr}): '{data.decode('utf-8')}'")

    # close()
    client_socket.close()

if __name__ == "__main__":
    start_echo_close()
