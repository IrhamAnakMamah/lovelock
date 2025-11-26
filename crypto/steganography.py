from PIL import Image
from .rc4 import rc4_encrypt_decrypt

def lsb_encode(image, message, key):
    """Encode message ke dalam image menggunakan LSB"""
    encrypted_message = rc4_encrypt_decrypt(message.encode(), key)
    binary_message = ''.join(format(byte, '08b') for byte in encrypted_message)
    binary_message = format(len(encrypted_message), '032b') + binary_message
    
    img = image.copy()
    pixels = list(img.getdata())
    
    if len(binary_message) > len(pixels) * 3:
        raise ValueError("Pesan terlalu panjang untuk gambar ini")
    
    new_pixels = []
    msg_index = 0
    
    for pixel in pixels:
        if msg_index < len(binary_message):
            r, g, b = pixel
            if msg_index < len(binary_message):
                r = (r & 0xFE) | int(binary_message[msg_index])
                msg_index += 1
            if msg_index < len(binary_message):
                g = (g & 0xFE) | int(binary_message[msg_index])
                msg_index += 1
            if msg_index < len(binary_message):
                b = (b & 0xFE) | int(binary_message[msg_index])
                msg_index += 1
            new_pixels.append((r, g, b))
        else:
            new_pixels.append(pixel)
    
    img.putdata(new_pixels)
    return img

def lsb_decode(image, key):
    """Decode message dari image menggunakan LSB"""
    pixels = list(image.getdata())
    binary_message = ''
    
    for i in range(32):
        pixel_index = i // 3
        channel_index = i % 3
        pixel = pixels[pixel_index]
        binary_message += str(pixel[channel_index] & 1)
    
    message_length = int(binary_message, 2)
    binary_message = ''
    
    total_bits = message_length * 8
    for i in range(32, 32 + total_bits):
        pixel_index = i // 3
        channel_index = i % 3
        pixel = pixels[pixel_index]
        binary_message += str(pixel[channel_index] & 1)
    
    encrypted_bytes = bytes([int(binary_message[i:i+8], 2) for i in range(0, len(binary_message), 8)])
    decrypted_message = rc4_encrypt_decrypt(encrypted_bytes, key)
    return decrypted_message.decode()