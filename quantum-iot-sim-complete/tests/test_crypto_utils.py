from simulator.utils.crypto_utils import bits_to_bytes, derive_key

def test_bits_to_bytes():
    b = bits_to_bytes([1,0,1,0,1,0,1,0])
    assert b == bytes([0b10101010])

def test_derive_key_length():
    key = derive_key([1,0,1,1,0,0,1,0], key_bytes_len=16)
    assert len(key) == 16
