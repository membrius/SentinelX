from Cryptodome.Cipher import AES
from Cryptodome.Random import get_random_bytes

data = b"Sensitive Security Log"

key = get_random_bytes(16)
cipher = AES.new(key, AES.MODE_EAX)

ciphertext, tag = cipher.encrypt_and_digest(data)

print("Encrypted Log:", ciphertext)