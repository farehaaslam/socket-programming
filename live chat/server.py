import socket
server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
PORT=1234
server.bind((socket.gethostname(),PORT))
server.listen(5)
clientsocket, address=server.accept()
print(f"connection from {address} has been established")
while True:
    msg=clientsocket.recv(1000).decode("utf-8")
    if msg== "bye":
        break;
    print("client : ",msg)
    reply=input(" server:")
    clientsocket.send(bytes(reply,"utf-8"))

clientsocket.close()    