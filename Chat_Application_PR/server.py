import socket
import threading
import sys

HOST = '127.0.0.1'  
PORT = 65432        
CLIENTS = []
locks = threading.Lock()




def handle_Client(conn, addr):
        print(f"Connected successfully by client: {addr}")
        first = "JOINED"
        conn.sendall(first.encode('utf-8'))
        with conn:
            try:

                while True:

                    data = conn.recv(1024)

                    if not data:

                        break

                    print(f"Message: {data.decode('utf-8')}")
                    with locks:
                        current = CLIENTS.copy()

                    for cl in current:
                        if cl != conn:
                            try:
                                cl.sendall(data)
                            except:
                                print(f"Error", file=sys.stderr)
            except OSError as e:
                print(f"Error: {e}", file=sys.stderr)
                pass
            finally:
                with locks:
                    CLIENTS.remove(conn)
                    print(f"Disconnected: {addr}")


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:

    server_socket.bind((HOST, PORT))
    
    server_socket.listen()
    print(f"Server is listening on {HOST}:{PORT}...")

    while True:
        conn, addr = server_socket.accept()
        with locks:
             CLIENTS.append(conn)

        threads = threading.Thread(target=handle_Client, args=(conn, addr))

        threads.start()




