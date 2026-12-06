#!/usr/bin/env python3
"""Expande os comprimentos de séries binárias da parte 1c da CCT2019."""

import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('arquivo', type=Path)
args = parser.parse_args()
runs = args.arquivo.read_text().split('\n\n', 1)[1].strip()
bits = ''.join(('0' if i % 2 == 0 else '1') * int(length) for i, length in enumerate(runs))
if len(bits) % 8:
    raise ValueError('Número de bits não é múltiplo de oito')
print(bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits), 8)).decode('utf-8'))
