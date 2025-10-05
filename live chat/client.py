import socket
client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
client.connect((socket.gethostname(),1234))

while True:
    msg=input("client: ")
    client.send(bytes(msg,"utf-8"))
    if msg=="bye":
        break
    reply=client.recv(100).decode()
    print("server : ",reply)

client.close()