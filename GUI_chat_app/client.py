import tkinter,threading,socket
from tkinter import DISABLED, VERTICAL, END, NORMAL

#-------------------root define--------------------
root = tkinter.Tk()
root.title("Chat App")
root.geometry('600x600')
root.resizable(0,0)

#------------------root constant-------------------
my_font = ('SimSun', 14)
black = "#010101"
light_green = "#1fc742"
root.config(bg=black)

#------------------socket constant-------------------
Encoder = 'utf-8'
bytesize = 2048
global client_socket


#--------------------function--------------------
def connect():
    global client_socket

    my_listbox.delete(0,END)

    ip = ip_entry.get()
    port = port_entry.get()
    name = name_entry.get()
    

    if ip and port and name:
        my_listbox.insert(0,f'{name} is waitting to connect to {ip} - {port}')

        client_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        client_socket.connect((ip,int(port)))

        verify_connection(name)
    else:
        my_listbox.insert(0,"[+] Invalid input for connection")
    


def verify_connection(name):
    global client_socket

    flag = client_socket.recv(bytesize).decode(Encoder)

    if flag == 'NAME':
        client_socket.send(name.encode(Encoder))
        message = client_socket.recv(bytesize).decode(Encoder)
        
        if message:
            my_listbox.insert(0,message)

            connect_btn.config(state=DISABLED)
            disconnect_btn.config(state=NORMAL)
            send_btn.config(state=NORMAL)

            ip_entry.config(state=DISABLED)
            port_entry.config(state=DISABLED)
            name_entry.config(state=DISABLED)

            send_btn.config(state=NORMAL)

            recieve_thread = threading.Thread(target=recieve_message)
            recieve_thread.start()
        else:
            my_listbox.insert(0,"[+] Connection refuesed.")
            client_socket.close()


def disconnect():
    global client_socket

    client_socket.close()

    connect_btn.config(state=NORMAL)
    disconnect_btn.config(state=DISABLED)
    send_btn.config(state=DISABLED)

    ip_entry.config(state=NORMAL)
    port_entry.config(state=NORMAL)
    name_entry.config(state=NORMAL)

    send_btn.config(state=DISABLED)


def send_message():
    global client_socket

    message = message_entry.get()
    client_socket.send(message.encode(Encoder))

    message_entry.delete(0,END)


def recieve_message():
    global client_socket

    while True:
        try:
            message = client_socket.recv(bytesize).decode(Encoder)
            my_listbox.insert(0,message)
        except:
            my_listbox.insert(0,"[+] Closing the connection.")
            disconnect()
            break


#--------------------root frame----------------------
info_frame = tkinter.Frame(root,bg=black)
output_frame = tkinter.Frame(root,bg=black)
input_frame = tkinter.Frame(root,bg=black)

info_frame.pack()
output_frame.pack(pady=10)
input_frame.pack()

#--------------------info frame----------------------
ip_label = tkinter.Label(info_frame,text="ip : ",font=my_font,fg=light_green,bg=black)
ip_entry = tkinter.Entry(info_frame,borderwidth=3,font=my_font)
port_label = tkinter.Label(info_frame,text="port : ",font=my_font,fg=light_green,bg=black)
port_entry = tkinter.Entry(info_frame,borderwidth=3,font=my_font,width=10)
name_lable = tkinter.Label(info_frame,text="name : ",font=my_font,fg=light_green,bg=black)
name_entry = tkinter.Entry(info_frame,borderwidth=3,font=my_font)
connect_btn = tkinter.Button(info_frame,text="connect",font=my_font,fg=light_green,bg=black,borderwidth=5,width=10,command=connect)
disconnect_btn = tkinter.Button(info_frame,text="disconnect",font=my_font,fg=light_green,bg=black,borderwidth=5,width=10,command=disconnect,state=DISABLED)

ip_label.grid(row=0,column=0,padx=2,pady=10)
ip_entry.grid(row=0,column=1,padx=2,pady=10)
port_label.grid(row=0,column=2,padx=2,pady=10)
port_entry.grid(row=0,column=3,padx=2,pady=10)
name_lable.grid(row=1,column=0,padx=2,pady=10)
name_entry.grid(row=1,column=1,padx=2,pady=10)
connect_btn.grid(row=1,column=2,padx=2,pady=5)
disconnect_btn.grid(row=1,column=3,padx=2,pady=5)

#-----------------------------output frame----------------------------
my_scrollbar = tkinter.Scrollbar(output_frame,orient=VERTICAL)
my_listbox = tkinter.Listbox(output_frame,height=14,width=55,borderwidth=3,bg=black,fg=light_green,font=my_font,yscrollcommand=my_scrollbar.set)
my_scrollbar.config(command=my_listbox.yview)

my_listbox.grid(row=0,column=0)
my_scrollbar.grid(row=0,column=1,sticky="NS")

#-----------------------------input frame----------------------------
message_lable = tkinter.Label(input_frame,text='message : ',font=my_font,fg=light_green,bg=black)
message_entry = tkinter.Entry(input_frame,borderwidth=3,font=my_font,width=30)
send_btn = tkinter.Button(input_frame,text="send",font=my_font,fg=light_green,bg=black,borderwidth=5,width=10,command=send_message,state=DISABLED)

message_lable.grid(row=0,column=0,padx=2,pady=5)
message_entry.grid(row=0,column=1,padx=2,pady=5)
send_btn.grid(row=0,column=2,padx=2,pady=5)

root.mainloop()
