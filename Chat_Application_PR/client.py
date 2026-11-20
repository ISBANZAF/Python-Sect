import socket
import threading

HOST = '127.0.0.1'  
PORT = 65432  
      




def Recieve(socket):
    while True:
        data = socket.recv(1024)

        if not data:
            break
        print(f"\nMessage: {data.decode('utf-8')}")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
    client_socket.connect((HOST, PORT))
    thread = threading.Thread(target=Recieve, args=(client_socket,))

    thread.start()

    while True:
        message = input("Input a message: ")
        client_socket.sendall(message.encode('utf-8'))