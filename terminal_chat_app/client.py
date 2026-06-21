import socket,threading

server_ip = input("[+] Enter the server ip : ")
server_port = int(input("[+] Enter the server port : "))

address = (server_ip,server_port)

bytesize = 2048
encoder = 'utf-8'


client_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
client_socket.connect(address)

def send_message():
    while True:
        message = input("")
        client_socket.send(message.encode(encoder))

def receive_message():
    while True:
        try:
            message = client_socket.recv(bytesize).decode(encoder)

            if message == "NAME":
                name =  input("[+] Enter your name : ")
                client_socket.send(name.encode(encoder))
            else:
                print(message)
        
        except:
            print("[+] An Error has been occuerd...")
            client_socket.close()
            break

received_thread = threading.Thread(target=receive_message)
send_thread = threading.Thread(target=send_message)

received_thread.start()
send_thread.start()