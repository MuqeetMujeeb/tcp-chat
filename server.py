import socket

HOST = '0.0.0.0'   # Listen on all interfaces
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("Waiting for connection...")
conn, addr = server.accept()
print(f"Connected by {addr}")

while True:
    message = conn.recv(1024).decode()
    if not message:
        break
    print("Client:", message)

    reply = input("You: ")
    conn.send(reply.encode())

conn.close()