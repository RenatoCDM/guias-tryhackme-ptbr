#!/usr/bin/env python3
"""Extrai o ZIP do USB e um fluxo TCP do material da sala CCT2019."""

import argparse
import subprocess
from pathlib import Path


def tshark(*args: str) -> str:
    return subprocess.check_output(['tshark', *args], text=True)


def usb(pcap: Path, output: Path) -> None:
    lines = tshark('-r', str(pcap), '-T', 'fields', '-e', 'frame.number', '-e', 'usb.capdata')
    chunks = []
    for line in lines.splitlines():
        fields = line.split('\t')
        if len(fields) < 2 or not fields[1] or int(fields[0]) < 2:
            continue
        chunks.append(bytes.fromhex(fields[1].replace(':', '')))
    stream = b''.join(chunks)
    start = stream.find(b'PK\x03\x04')
    if start < 0:
        raise ValueError('Cabeçalho ZIP não encontrado no fluxo USB')
    end_record = stream.rfind(b'PK\x05\x06')
    if end_record < 0:
        raise ValueError('Fim do diretório central ZIP não encontrado')
    end = end_record + 22 + int.from_bytes(stream[end_record+20:end_record+22], 'little')
    output.write_bytes(stream[start:end])
    print(f'{output}: ZIP entre os deslocamentos {start} e {end}; {end-start} bytes')


def tcp(pcap: Path, stream: int, source: str, output: Path) -> None:
    lines = tshark('-r', str(pcap), '-Y', f'tcp.stream == {stream} && ip.src == {source} && tcp.len > 0',
                   '-T', 'fields', '-e', 'tcp.seq', '-e', 'tcp.payload')
    pieces = {}
    for line in lines.splitlines():
        seq, payload = line.split('\t', 1)
        pieces[int(seq)] = bytes.fromhex(payload.replace(':', ''))
    if not pieces:
        raise ValueError('Nenhum payload TCP encontrado')
    base = min(pieces)
    size = max(seq + len(part) for seq, part in pieces.items()) - base
    result = bytearray(size)
    seen = bytearray(size)
    for seq, part in sorted(pieces.items()):
        pos = seq - base
        for i, byte in enumerate(part):
            if seen[pos+i] and result[pos+i] != byte:
                raise ValueError(f'Sobreposição TCP divergente na sequência {seq+i}')
            result[pos+i] = byte
            seen[pos+i] = 1
    if not all(seen):
        raise ValueError('O fluxo TCP contém lacunas')
    output.write_bytes(result)
    print(f'{output}: {len(result)} bytes reconstruídos')


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action', required=True)
    for name in ('usb', 'tcp'):
        command = sub.add_parser(name)
        command.add_argument('pcap', type=Path)
        command.add_argument('output', type=Path)
        if name == 'tcp':
            command.add_argument('--stream', type=int, required=True)
            command.add_argument('--source', required=True)
    args = parser.parse_args()
    if args.action == 'usb':
        usb(args.pcap, args.output)
    else:
        tcp(args.pcap, args.stream, args.source, args.output)


if __name__ == '__main__':
    main()
