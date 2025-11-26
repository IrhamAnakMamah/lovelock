def vigenere_encrypt(plaintext, key):
    """Enkripsi Vigenere Cipher"""
    result = []
    key = key.upper()
    key_length = len(key)
    key_index = 0
    
    for char in plaintext:
        if char.isalpha():
            shift = ord(key[key_index % key_length]) - ord('A')
            if char.isupper():
                result.append(chr((ord(char) - ord('A') + shift) % 26 + ord('A')))
            else:
                result.append(chr((ord(char) - ord('a') + shift) % 26 + ord('a')))
            key_index += 1
        else:
            result.append(char)
    
    return ''.join(result)

def vigenere_decrypt(ciphertext, key):
    """Dekripsi Vigenere Cipher"""
    result = []
    key = key.upper()
    key_length = len(key)
    key_index = 0
    
    for char in ciphertext:
        if char.isalpha():
            shift = ord(key[key_index % key_length]) - ord('A')
            if char.isupper():
                result.append(chr((ord(char) - ord('A') - shift) % 26 + ord('A')))
            else:
                result.append(chr((ord(char) - ord('a') - shift) % 26 + ord('a')))
            key_index += 1
        else:
            result.append(char)
    
    return ''.join(result)