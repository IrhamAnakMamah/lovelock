import hashlib
import hmac
import os
import struct

def scrypt_hash(password, salt=None, n=16384, r=8, p=1, dklen=32):
    """Implementasi Scrypt untuk hashing password"""
    if salt is None:
        salt = os.urandom(16)
    
    def pbkdf2(password, salt, iterations, dklen):
        key = password.encode() if isinstance(password, str) else password
        salt_bytes = salt.encode() if isinstance(salt, str) else salt
        result = b''
        i = 1
        while len(result) < dklen:
            u = hmac.new(key, salt_bytes + struct.pack('>I', i), hashlib.sha256).digest()
            result_block = u
            for _ in range(iterations - 1):
                u = hmac.new(key, u, hashlib.sha256).digest()
                result_block = bytes(x ^ y for x, y in zip(result_block, u))
            result += result_block
            i += 1
        return result[:dklen]
    
    return pbkdf2(password, salt, n // 100, dklen), salt

def verify_scrypt(password, hashed, salt):
    """Verifikasi password dengan Scrypt"""
    new_hash, _ = scrypt_hash(password, salt)
    return hmac.compare_digest(new_hash, hashed)