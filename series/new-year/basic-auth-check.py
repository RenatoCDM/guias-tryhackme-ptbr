#!/usr/bin/env python3
"""Testa uma lista de senhas contra HTTP Basic Auth com concorrência limitada."""

import argparse
import asyncio
from pathlib import Path

import aiohttp


async def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="URL do recurso protegido")
    parser.add_argument("username", help="Nome do usuário")
    parser.add_argument("wordlist", type=Path, help="Arquivo com uma senha por linha")
    parser.add_argument("--concurrency", type=int, default=24)
    args = parser.parse_args()

    passwords = args.wordlist.read_text(errors="ignore").splitlines()
    queue: asyncio.Queue[str] = asyncio.Queue()
    for password in passwords:
        queue.put_nowait(password)

    found = asyncio.Event()
    attempts = 0
    timeout = aiohttp.ClientTimeout(total=8)
    connector = aiohttp.TCPConnector(limit=args.concurrency)
    async with aiohttp.ClientSession(timeout=timeout, connector=connector) as session:

        async def worker() -> None:
            nonlocal attempts
            while not found.is_set():
                try:
                    password = queue.get_nowait()
                except asyncio.QueueEmpty:
                    return
                try:
                    async with session.get(
                        args.url,
                        headers={
                            "Authorization": aiohttp.encode_basic_auth(
                                args.username, password
                            )
                        },
                    ) as response:
                        if response.status == 200:
                            print(f"status={response.status} usuario={args.username} senha={password}", flush=True)
                            found.set()
                except (aiohttp.ClientError, asyncio.TimeoutError):
                    pass
                finally:
                    attempts += 1
                    if attempts % 5000 == 0:
                        print(f"Testadas {attempts} senhas", flush=True)
                    queue.task_done()

        await asyncio.gather(*(worker() for _ in range(args.concurrency)))

    if not found.is_set():
        print("Nenhuma credencial encontrada na lista")


if __name__ == "__main__":
    asyncio.run(main())
