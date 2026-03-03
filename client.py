import socket

SERVER_IP = ''  # write the ip of computer you want to connect here
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((SERVER_IP, PORT))

print("Connected to server")

while True:
    message = input("You: ")
    client.send(message.encode())

    reply = client.recv(1024).decode()
    print("Server:", reply)