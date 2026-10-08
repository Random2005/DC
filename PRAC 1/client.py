import socket
HOST = '127.0.0.1'
PORT = 5000
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    client.connect((HOST, PORT))
except ConnectionRefusedError:
    print(f"Unable to connect to {HOST}:{PORT}. Start server.py first.")
    client.close()
    raise SystemExit(1)

print("Connected to Server")
try:
    while True:
        msg = input("Enter Message : ")
        client.sendall(msg.encode())
        if msg.lower() == "exit":
            break
        data = client.recv(1024)
        print("Server Echo :", data.decode())
finally:
    client.close()