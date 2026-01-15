from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import os

def derive_key(key_bits, length=16, info=b'bb84-iot'):
    """
    Derive a symmetric key from a list of bits using HKDF.
    """
    # Convert list of bits to bytes
    bit_string = ''.join(str(b) for b in key_bits)
    total_bytes = (len(bit_string) + 7) // 8  # ceiling division
    key_material = int(bit_string, 2).to_bytes(total_bytes, byteorder='big')

    hkdf = HKDF(
        algorithm=hashes.SHA256(),
        length=length,
        salt=None,
        info=info,
    )
    return hkdf.derive(key_material)


def aes_gcm_encrypt(key, plaintext):
    """
    Encrypt plaintext using AES-GCM.
    Returns (iv, ciphertext, tag)
    """
    iv = os.urandom(12)
    encryptor = Cipher(algorithms.AES(key), modes.GCM(iv)).encryptor()
    ct = encryptor.update(plaintext) + encryptor.finalize()
    return iv, ct, encryptor.tag


def aes_gcm_decrypt(key, iv, ct, tag):
    """
    Decrypt AES-GCM ciphertext.
    Returns plaintext bytes.
    """
    decryptor = Cipher(algorithms.AES(key), modes.GCM(iv, tag)).decryptor()
    return decryptor.update(ct) + decryptor.finalize()
