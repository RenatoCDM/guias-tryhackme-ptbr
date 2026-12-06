#!/usr/bin/env python3
"""Listener IRC local mínimo para observar o PRIVMSG do ELF recuperado."""

import socket

with socket.socket() as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(('127.0.0.1', 6667))
    server.listen(1)
    print('Aguardando conexão IRC em 127.0.0.1:6667', flush=True)
    client, address = server.accept()
    with client:
        client.settimeout(12)
        print('Conexão:', address, flush=True)
        while True:
            try:
                data = client.recv(4096)
            except socket.timeout:
                break
            if not data:
                break
            print(data.decode('utf-8', 'replace'), flush=True)
            if b'NICK ' in data:
                client.sendall(b':irc.cct 001 cct :Welcome\r\n:irc.cct 376 cct :End of MOTD\r\n')
            if b'JOIN ' in data:
                client.sendall(b':cct!user@localhost JOIN #flag\r\n')
