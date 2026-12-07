#!/usr/bin/env python3
"""Encaminha conexões TCP com uma instância temporária de socketserver."""

import argparse
import select
import socket
import socketserver


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("listen_port", type=int)
    parser.add_argument("target_host")
    parser.add_argument("target_port", type=int)
    args, _ = parser.parse_known_args()

    class Handler(socketserver.BaseRequestHandler):
        def handle(self) -> None:
            try:
                upstream = socket.create_connection((args.target_host, args.target_port), 5)
            except OSError:
                return
            with upstream:
                peers = (self.request, upstream)
                while True:
                    readable, _, _ = select.select(peers, [], [], 30)
                    if not readable:
                        continue
                    for source in readable:
                        data = source.recv(65536)
                        if not data:
                            return
                        destination = upstream if source is self.request else self.request
                        destination.sendall(data)

    class Server(socketserver.ThreadingTCPServer):
        allow_reuse_address = True
        daemon_threads = True

    with Server(("0.0.0.0", args.listen_port), Handler) as server:
        print(f"0.0.0.0:{args.listen_port} -> {args.target_host}:{args.target_port}", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    main()
