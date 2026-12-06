#!/usr/bin/env python3
"""Decifra a parte 1b da CCT2019 com cinco trilhos, começando de baixo."""

import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('arquivo', type=Path)
args = parser.parse_args()
text = args.arquivo.read_text().split('\n\n', 1)[1].strip()
count = 5
zigzag = list(range(count)) + list(range(count - 2, 0, -1))
rails = [zigzag[(i + count - 1) % len(zigzag)] for i in range(len(text))]
lengths = [rails.count(i) for i in range(count)]
pieces = {}
cursor = 0
for rail in range(count):
    pieces[rail] = iter(text[cursor:cursor + lengths[rail]])
    cursor += lengths[rail]
print(''.join(next(pieces[rail]) for rail in rails))
