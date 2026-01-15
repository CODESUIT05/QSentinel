from .device_base import DeviceBase
from ..utils.crypto_utils import derive_key, aes_gcm_encrypt
import json


class AliceDevice(DeviceBase):
    def __init__(self, key_bits, hkdf_info=b'bb84-iot', key_bytes=16):
        self.key_bits = key_bits
        self.hkdf_info = hkdf_info
        self.key_bytes = key_bytes

    def get_key(self):
        return derive_key(self.key_bits, length=self.key_bytes, info=self.hkdf_info)

    def encrypt_and_publish(self, mqtt_client, topic, payload: dict):
        key = self.get_key()
        plaintext = json.dumps(payload).encode()
        iv, ct, tag = aes_gcm_encrypt(key, plaintext)
        # publish as JSON containing iv/tag/ciphertext (hex)
        msg = {
            'iv': iv.hex(),
            'ct': ct.hex(),
            'tag': tag.hex()
        }
        mqtt_client.publish(topic, msg)
        return msg
