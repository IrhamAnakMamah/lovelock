def rc4_ksa(key):
    """Key Scheduling Algorithm untuk RC4"""
    key_length = len(key)
    S = list(range(256))
    j = 0
    for i in range(256):
        j = (j + S[i] + key[i % key_length]) % 256
        S[i], S[j] = S[j], S[i]
    return S

def rc4_prga(S, data_length):
    """Pseudo-Random Generation Algorithm untuk RC4"""
    i = 0
    j = 0
    key_stream = []
    for _ in range(data_length):
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        K = S[(S[i] + S[j]) % 256]
        key_stream.append(K)
    return key_stream

def rc4_encrypt_decrypt(data, key):
    """Enkripsi/Dekripsi menggunakan RC4"""
    key_bytes = key.encode() if isinstance(key, str) else key
    data_bytes = data.encode() if isinstance(data, str) else data
    
    S = rc4_ksa(key_bytes)
    key_stream = rc4_prga(S, len(data_bytes))
    
    result = bytes([data_bytes[i] ^ key_stream[i] for i in range(len(data_bytes))])
    return result