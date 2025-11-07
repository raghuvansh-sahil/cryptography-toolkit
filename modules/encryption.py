import secrets 
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

# Symmetric Encryption
def AES_EncryptionDecryption(message):
    key = secrets.token_bytes(32)
    nonce = secrets.token_bytes(12)
    aes = AESGCM(key)

    ciphertext = nonce + aes.encrypt(nonce, message.encode(), None)
    plaintext = aes.decrypt(ciphertext[:12], ciphertext[12:], None)
    return key.hex(), ciphertext.hex(), plaintext.decode()

# Asymmetric Encryption
def RSA_EncryptionDecryption(message):
    privateKey = rsa.generate_private_key(public_exponent = 65537, key_size = 2048)
    publicKey = privateKey.public_key()

    ciphertext = publicKey.encrypt(
        message.encode(), 
        padding.OAEP(
            mgf = padding.MGF1(algorithm = hashes.SHA256()), 
            algorithm = hashes.SHA256(), 
            label = None
        )
    )
    plaintext = privateKey.decrypt(
        ciphertext,
        padding.OAEP(
            mgf = padding.MGF1(algorithm = hashes.SHA256()), 
            algorithm = hashes.SHA256(), 
            label = None
        )
    )
    return ciphertext.hex(), plaintext.decode()

if __name__ == '__main__':
    print(AES_EncryptionDecryption('Hello, AES!'))
    print(RSA_EncryptionDecryption('Hello, RSA!'))