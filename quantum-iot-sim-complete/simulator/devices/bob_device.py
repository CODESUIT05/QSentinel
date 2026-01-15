from .device_base import DeviceBase
from ..utils.crypto_utils import derive_key, aes_gcm_decrypt
import json

class BobDevice(DeviceBase):
    def __init__(self, key_bits, hkdf_info=b'bb84-iot', key_bytes=16):
        self.key_bits = key_bits
        self.hkdf_info = hkdf_info
        self.key_bytes = key_bytes

    def get_key(self):
        return derive_key(self.key_bits, length=self.key_bytes, info=self.hkdf_info)

    def decrypt_message(self, msg: dict):
        try:
            key = self.get_key()
            iv = bytes.fromhex(msg['iv'])
            ct = bytes.fromhex(msg['ct'])
            tag = bytes.fromhex(msg['tag'])
            plaintext = aes_gcm_decrypt(key, iv, ct, tag)
            return json.loads(plaintext.decode())
        except Exception as e:
            print(f"[ERROR] BobDevice decryption failed: {e}")
            return None
