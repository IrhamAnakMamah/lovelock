import base64
from .vigenere import vigenere_encrypt, vigenere_decrypt
from .aes import aes_encrypt, aes_decrypt

def super_encrypt(plaintext, vigenere_key, aes_key):
    """Super enkripsi: Vigenere kemudian AES"""
    vigenere_encrypted = vigenere_encrypt(plaintext, vigenere_key)
    aes_encrypted = aes_encrypt(vigenere_encrypted, aes_key)
    return base64.b64encode(aes_encrypted).decode()

def super_decrypt(ciphertext, vigenere_key, aes_key):
    """Super dekripsi: AES kemudian Vigenere"""
    aes_encrypted = base64.b64decode(ciphertext)
    aes_decrypted = aes_decrypt(aes_encrypted, aes_key).decode()
    vigenere_decrypted = vigenere_decrypt(aes_decrypted, vigenere_key)
    return vigenere_decrypted