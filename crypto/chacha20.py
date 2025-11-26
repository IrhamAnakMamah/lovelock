import struct
import os
import hashlib

def rotl32(v, c):
    """Rotate left 32-bit"""
    return ((v << c) & 0xffffffff) | (v >> (32 - c))

def quarter_round(state, a, b, c, d):
    """ChaCha20 quarter round"""
    state[a] = (state[a] + state[b]) & 0xffffffff
    state[d] ^= state[a]
    state[d] = rotl32(state[d], 16)
    
    state[c] = (state[c] + state[d]) & 0xffffffff
    state[b] ^= state[c]
    state[b] = rotl32(state[b], 12)
    
    state[a] = (state[a] + state[b]) & 0xffffffff
    state[d] ^= state[a]
    state[d] = rotl32(state[d], 8)
    
    state[c] = (state[c] + state[d]) & 0xffffffff
    state[b] ^= state[c]
    state[b] = rotl32(state[b], 7)

def chacha20_block(key, counter, nonce):
    """Generate ChaCha20 block"""
    constants = [0x61707865, 0x3320646e, 0x79622d32, 0x6b206574]
    
    state = constants.copy()
    state.extend(struct.unpack('<8I', key))
    state.append(counter)
    state.extend(struct.unpack('<3I', nonce))
    
    working_state = state.copy()
    
    for _ in range(10):
        quarter_round(working_state, 0, 4, 8, 12)
        quarter_round(working_state, 1, 5, 9, 13)
        quarter_round(working_state, 2, 6, 10, 14)
        quarter_round(working_state, 3, 7, 11, 15)
        
        quarter_round(working_state, 0, 5, 10, 15)
        quarter_round(working_state, 1, 6, 11, 12)
        quarter_round(working_state, 2, 7, 8, 13)
        quarter_round(working_state, 3, 4, 9, 14)
    
    for i in range(16):
        working_state[i] = (working_state[i] + state[i]) & 0xffffffff
    
    return b''.join(struct.pack('<I', x) for x in working_state)

def chacha20_encrypt_decrypt(data, key):
    """Enkripsi/Dekripsi menggunakan ChaCha20"""
    key_bytes = hashlib.sha256(key.encode()).digest()
    nonce = os.urandom(12)
    
    result = nonce
    counter = 0
    
    for i in range(0, len(data), 64):
        key_stream = chacha20_block(key_bytes, counter, nonce)
        block = data[i:i+64]
        result += bytes([block[j] ^ key_stream[j] for j in range(len(block))])
        counter += 1
    
    return result