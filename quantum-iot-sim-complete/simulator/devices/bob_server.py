from ..utils.crypto_utils import derive_key, aes_gcm_decrypt
import json

class BobServer:
    def __init__(self, key_bits, hkdf_info=b'bb84-iot', key_bytes=16):
        self.key_bits = key_bits
        self.hkdf_info = hkdf_info
        self.key_bytes = key_bytes

    def get_key(self):
        return derive_key(self.key_bits, key_bytes_len=self.key_bytes, info=self.hkdf_info)

    def on_message(self, topic, payload_bytes):
        payload_raw = payload_bytes.decode() if isinstance(payload_bytes, (bytes, bytearray)) else payload_bytes
        try:
            msg = json.loads(payload_raw)
            iv = bytes.fromhex(msg['iv'])
            ct = bytes.fromhex(msg['ct'])
            tag = bytes.fromhex(msg['tag'])
            key = self.get_key()
            pt = aes_gcm_decrypt(key, iv, ct, tag)
            return pt
        except Exception as e:
            return None
