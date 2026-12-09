#!/usr/bin/env python3
"""Recria a chave de admin exposta por /debug na sala Signed Messages.

Uso: python3 signed_messages_forge.py http://IP_DA_LAB_MACHINE:5000
"""

import argparse
import hashlib
import re

import requests
import sympy
from bs4 import BeautifulSoup
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def derive_private_key(username: str):
    seed = f"{username}_lovenote_2026_valentine".encode()
    p = int(sympy.nextprime(int.from_bytes(hashlib.sha256(seed).digest(), "big")))
    q = int(sympy.nextprime(int.from_bytes(hashlib.sha256(seed + b"pki").digest(), "big")))
    e = 65537
    d = pow(e, -1, (p - 1) * (q - 1))
    numbers = rsa.RSAPrivateNumbers(
        p,
        q,
        d,
        rsa.rsa_crt_dmp1(d, p),
        rsa.rsa_crt_dmq1(d, q),
        rsa.rsa_crt_iqmp(p, q),
        rsa.RSAPublicNumbers(e, p * q),
    )
    return numbers.private_key()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base_url", help="URL base da LoveNote no laboratório")
    args = parser.parse_args()
    base = args.base_url.rstrip("/")

    page = BeautifulSoup(requests.get(base + "/messages", timeout=15).text, "html.parser")
    content = page.find(string=re.compile(r"Welcome to LoveNote! Send encrypted love messages"))
    if content is None:
        raise SystemExit("Mensagem pública de admin não encontrada; confira /messages.")
    message = str(content).strip()

    key = derive_private_key("admin")
    signature = key.sign(
        message.encode(),
        padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
        hashes.SHA256(),
    ).hex()
    response = requests.post(
        base + "/verify",
        data={"username": "admin", "message": message, "signature": signature},
        timeout=15,
    )
    response.raise_for_status()
    text = BeautifulSoup(response.text, "html.parser").get_text(" ", strip=True)
    print("Mensagem assinada:", message)
    print("Assinatura válida:", "Signature Valid" in text)
    flags = re.findall(r"THM\{[^}]+\}", text)
    for flag in flags:
        print("Flag:", flag)
    if not flags:
        print("Nenhuma flag na resposta. Confira a página /verify.")


if __name__ == "__main__":
    main()
