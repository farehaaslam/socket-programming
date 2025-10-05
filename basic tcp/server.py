import socket

#socket object 
s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
# AF_INET correspond to ipv4
# sock stream -> tcp 

s.bind((socket.gethostname(),1234))

s.listen(5)

while True:
    clientsocket, address=s.accept()
    print(f"connection from {address} has been established")
    clientsocket.send(bytes("welcome to the server !","utf-8"))
    clientsocket.close()