import socket
import threading
from crypto_utils import encrypt_message, decrypt_message

HOST = "127.0.0.1"
PORT = 5555

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

print("Connected to Server")


def receive_messages():
    while True:
        try:
            encrypted_msg = client.recv(1024)

            encrypted_text = encrypted_msg.decode()

            print("\nEncrypted Received:")
            print(encrypted_text)

            decrypted_text = decrypt_message(encrypted_text)

            print("Decrypted Received:")
            print(decrypted_text)

        except:
            print("Disconnected")
            break


receive_thread = threading.Thread(
    target=receive_messages,
    daemon=True
)

receive_thread.start()

while True:
    message = input("You: ")

    encrypted_message = encrypt_message(message)

    print("Encrypted Sent:")
    print(encrypted_message)

    client.send(encrypted_message.encode())