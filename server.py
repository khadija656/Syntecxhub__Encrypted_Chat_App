import socket
import threading
from datetime import datetime
from crypto_utils import decrypt_message

HOST = "127.0.0.1"
PORT = 5555

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []


def log_message(message):
    with open("chat.log", "a") as file:
        file.write(f"{datetime.now()} - {message}\n")


def broadcast(message, sender):
    for client in clients:
        if client != sender:
            try:
                client.send(message)
            except:
                pass


def handle_client(client):
    while True:
        try:
            encrypted_msg = client.recv(1024)

            if not encrypted_msg:
                break

            encrypted_text = encrypted_msg.decode()

            print("\n-------------------------")
            print("Encrypted Message:")
            print(encrypted_text)

            decrypted_text = decrypt_message(encrypted_text)

            print("Decrypted Message:")
            print(decrypted_text)
            print("-------------------------")

            log_message(decrypted_text)

            broadcast(encrypted_msg, client)

        except Exception as e:
            print("Error:", e)

            if client in clients:
                clients.remove(client)

            client.close()
            break


print("Server Started")
print(f"Listening on {HOST}:{PORT}")

while True:
    client, address = server.accept()

    print(f"New Client Connected: {address}")

    clients.append(client)

    thread = threading.Thread(
        target=handle_client,
        args=(client,)
    )

    thread.start()