from socket import *
serverName = 'localhost'
serverPort = 12000
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))

print("Client opened a socket.")

user2 = clientSocket.recv(1024).decode()
print("Now chatting with:", user2)

user1 = input('Input user1 name: ')
clientSocket.send(user1.encode())

while True:
    outMessage = input(f"{user1}:\n")
    clientSocket.send(outMessage.encode())
    if (outMessage == "bye"):
        break
    print(user2 + ":")
    inMessage = clientSocket.recv(1024).decode()
    print(inMessage)
    if (inMessage == "bye"):
        break

clientSocket.close()
print("Client closed socket.")
