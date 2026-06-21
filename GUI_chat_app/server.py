import threading,socket

# ip = socket.gethostbyname(socket.gethostname())
ip = '192.168.34.141'
port = 12345
encoder = 'utf-8'
bytesize = 2048
server_address = (ip,port)


server_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server_socket.bind(server_address)
server_socket.listen()

client_socket_list = []
client_name_list = []


def broadcast_message(message):
    for client in client_socket_list:
        client.send(message.encode(encoder))


def recieve_message(client_socket):
    while True:
        try:
            index = client_socket_list.index(client_socket)
            client_name = client_name_list[index]

            message = client_socket.recv(bytesize).decode()
            message = f"{client_name} : {message}"
            broadcast_message(message)
        except:
            index = client_socket_list.index(client_socket)
            client_name = client_name_list[index]

            client_socket_list.remove(client_socket)
            client_name_list.remove(client_name)

            client_socket.close()

            broadcast_message(f"[+]{client_name} has left the chat.")
            break


def connect_client():
    while True:
        client_socket,client_address = server_socket.accept()
        print(f"[+] Connection from {client_address}")

        client_socket.send("NAME".encode(encoder))
        client_name = client_socket.recv(bytesize).decode(encoder)

        client_socket_list.append(client_socket)
        client_name_list.append(client_name)

        print(f"[+] Client name is : {client_name}")
        client_socket.send(f"[+] You have been connected {client_name}".encode())
        broadcast_message(f"[+] {client_name} joined the chat.")

        recieve_thread = threading.Thread(target=recieve_message,args=(client_socket,))
        recieve_thread.start()

print(f"[+] Server is listening for connection in {ip} - {port}")
connect_client()
