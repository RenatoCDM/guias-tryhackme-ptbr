#!/usr/bin/env python3
"""Aplica a configuração Enigma do desafio for1 ao texto corrigido da sala."""

import enigma.plugboard
from enigma.machine import EnigmaMachine

enigma.plugboard.MAX_PAIRS = 13  # A configuração fornecida usa treze pares.
machine = EnigmaMachine.from_key_sheet(
    rotors='Gamma VI VII VIII',
    reflector='C-Thin',
    ring_settings='R I N G',
    plugboard_settings='AM BY CH DR EL FX GO IV JN KU PS QT WZ',
)
machine.set_display('AMTU')
ciphertext = 'JHSL PGLW YSQO DQVL PFAO TPCY KPUD TF'.replace(' ', '')
print(machine.process_text(ciphertext))
