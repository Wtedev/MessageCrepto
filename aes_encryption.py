from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import base64

class AESEncryption:
    def __init__(self, key=None):
        if key is None:
            self.key = get_random_bytes(16)
        else:
            self.key = key

    def encrypt(self, plaintext):
        cipher = AES.new(self.key, AES.MODE_EAX)
        ciphertext, tag = cipher.encrypt_and_digest(plaintext.encode('utf-8'))

        return base64.b64encode(cipher.nonce + tag + ciphertext).decode('utf-8')

    def decrypt(self, encrypted_text):
        data = base64.b64decode(encrypted_text)
        nonce, tag, ciphertext = data[:16], data[16:32], data[32:]
        cipher = AES.new(self.key, AES.MODE_EAX, nonce=nonce)
        return cipher.decrypt_and_verify(ciphertext, tag).decode('utf-8')
