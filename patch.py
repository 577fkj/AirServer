# -*- coding: utf-8 -*-
import random
import string

hexs = "230154DE4381C9C2D14031CFBB59DF2C4DDB8DBA6400AC6C5A14BA80241090930C985A80B23FAE154B7520AE30BBE6EDB02345A6CD38AB4522B5A3DB0D72DF092862DFF20A73FFFE7E5E010900000000"
bytes_data = bytes.fromhex(hexs)

def decrypt_data(data: bytes) -> tuple[bytes, bytes]:
    return bytes([x ^ y for x, y in zip(data[:40], data[40:80])]), data[40:80]

def encrypt_data(data: bytes, key: bytes) -> bytes:
    return bytes([x ^ y for x, y in zip(data, key)])

def get_random_bytes(length):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length)).encode()

decrypt, key = decrypt_data(bytes_data)

print("Decrypt:", decrypt)

replace_bytes = b'airserver'
decrypt = decrypt.replace(replace_bytes, get_random_bytes(len(replace_bytes)))
encrypt = encrypt_data(decrypt, key)

full = encrypt + key
print("New hex:", full.hex())

decrypt, key = decrypt_data(full)
print("Decrypt:", decrypt)

patchs = {
    hexs: full.hex(),
    "C7442440E2BDDE0A": "C7442440E2D3DE0A"
}

with open("AirServer.exe", "rb") as f:
    data = f.read()

with open("AirServer.exe.bak", "wb") as f:
    f.write(data)

for old, new in patchs.items():
    data = data.replace(bytes.fromhex(old), bytes.fromhex(new))

with open("AirServer.exe", "wb") as f:
    f.write(data)
