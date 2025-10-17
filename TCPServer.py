from socket import *
serverPort = 12000
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('localhost',serverPort))
serverSocket.listen(1)

print("Server opened a socket.")

user2 = input('Input user2 name: ')

connectionSocket, addr = serverSocket.accept()
connectionSocket.send(user2.encode())

user1 = connectionSocket.recv(1024).decode()
print("Now chatting with:", user1)

while True:
    print(user1 + ": ")
    inMessage = connectionSocket.recv(1024).decode()
    print(inMessage)
    if (inMessage == "bye"):
        break
    outMessage = input(f"{user2}:\n")
    connectionSocket.send(outMessage.encode())
    if (outMessage == "bye"):
        break

connectionSocket.close()
print("Server closed socket.")
