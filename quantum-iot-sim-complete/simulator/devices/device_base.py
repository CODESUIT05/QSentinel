class DeviceBase:
    def __init__(self, name):
        self.name = name
        self.key = None

    def set_key(self, key):
        self.key = key

    def encrypt(self, plaintext):
        from ..utils.crypto_utils import aes_gcm_encrypt
        return aes_gcm_encrypt(self.key, plaintext)

    def decrypt(self, ciphertext):
        from ..utils.crypto_utils import aes_gcm_decrypt
        return aes_gcm_decrypt(self.key, ciphertext)
