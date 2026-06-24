from Crypto.Cipher import AES
import base64
import os

KEY = b"1234567890123456"


def encrypt_message(message):
    iv = os.urandom(16)

    cipher = AES.new(KEY, AES.MODE_CBC, iv)

    pad_length = 16 - (len(message.encode()) % 16)
    padded_message = message + chr(pad_length) * pad_length

    encrypted = cipher.encrypt(padded_message.encode())

    return base64.b64encode(iv + encrypted).decode()


def decrypt_message(encrypted_message):
    data = base64.b64decode(encrypted_message)

    iv = data[:16]
    encrypted = data[16:]

    cipher = AES.new(KEY, AES.MODE_CBC, iv)

    decrypted = cipher.decrypt(encrypted)

    pad_length = decrypted[-1]

    return decrypted[:-pad_length].decode()