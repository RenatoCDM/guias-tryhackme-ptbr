"""Reproduz o cliente OTP da Lab Machine TriCipher Summit.

Uso: python3 tricipher_otp.py <IP_DA_SALA> <OTP>
Requer pycryptodome: python3 -m pip install pycryptodome
"""

import base64
import codecs
import os
import re
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request

from Crypto.Cipher import AES
from Crypto.Hash import SHA256
from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Util.Padding import pad, unpad


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("Uso: python3 tricipher_otp.py <IP_DA_SALA> <OTP>")

    ip, otp = sys.argv[1:]
    base = f"https://{ip}:5000"
    context = ssl._create_unverified_context()  # certificado próprio da VM do laboratório
    source = urllib.request.urlopen(base + "/static/form-submit2.js", context=context).read().decode()
    match = re.search(r"const privkey = `([^`]+)`", source)
    if match is None:
        raise SystemExit("Chave RSA não encontrada no JavaScript")

    private_key = RSA.import_key(base64.b64decode(match.group(1)))
    aes_key = os.urandom(16)
    iv = b"0000000000000000"
    plaintext = f"otp={otp}".encode()
    body = urllib.parse.urlencode(
        {
            "mac": codecs.encode(base64.b64encode(aes_key).decode(), "rot_13"),
            "data": base64.b64encode(AES.new(aes_key, AES.MODE_CBC, iv).encrypt(pad(plaintext, 16))).decode(),
            "sign": base64.b64encode(pkcs1_15.new(private_key).sign(SHA256.new(plaintext))).decode(),
        }
    ).encode()
    request = urllib.request.Request(base + "/supersecretotp", body, method="POST")
    try:
        response = urllib.request.urlopen(request, context=context)
    except urllib.error.HTTPError as error:
        response = error

    raw = response.read().decode()
    print("HTTP", response.status)
    if not raw.startswith("result="):
        print(raw)
        return
    ciphertext = base64.b64decode(urllib.parse.unquote(raw[7:]))
    message = unpad(AES.new(aes_key, AES.MODE_CBC, iv).decrypt(ciphertext), 16).decode()
    print(message)


if __name__ == "__main__":
    main()
