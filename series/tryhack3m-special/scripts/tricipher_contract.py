"""Resolve o contrato Solidity da Lab Machine TriCipher Summit.

Uso: python3 tricipher_contract.py <IP_DA_SALA>
Requer web3: python3 -m pip install web3
"""

import json
import sys
import urllib.request

from web3 import Web3


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Uso: python3 tricipher_contract.py <IP_DA_SALA>")

    ip = sys.argv[1]
    base = f"http://{ip}:3000"
    challenge = json.load(urllib.request.urlopen(base + "/challenge"))
    wallet = challenge["player_wallet"]
    player = Web3.to_checksum_address(wallet["address"])
    w3 = Web3(Web3.HTTPProvider(f"http://{ip}:8545"))
    if not w3.is_connected():
        raise SystemExit("RPC do laboratório inacessível")

    abi = [
        {"type": "function", "name": "owner", "inputs": [], "outputs": [{"type": "address"}], "stateMutability": "view"},
        {"type": "function", "name": "reset", "inputs": [{"name": "resetAddress", "type": "address"}], "outputs": [], "stateMutability": "nonpayable"},
        {"type": "function", "name": "transferDeposit", "inputs": [], "outputs": [], "stateMutability": "nonpayable"},
        {"type": "function", "name": "isSolved", "inputs": [], "outputs": [{"type": "bool"}], "stateMutability": "view"},
    ]
    contract = w3.eth.contract(address=Web3.to_checksum_address(challenge["contract_address"]), abi=abi)
    print("owner inicial:", contract.functions.owner().call())
    print("resolvido inicialmente:", contract.functions.isSolved().call())

    def send(function) -> None:
        transaction = function.build_transaction(
            {
                "from": player,
                "nonce": w3.eth.get_transaction_count(player),
                "chainId": w3.eth.chain_id,
                "gas": 200000,
                "gasPrice": w3.eth.gas_price,
            }
        )
        signed = w3.eth.account.sign_transaction(transaction, wallet["private_key"])
        receipt = w3.eth.wait_for_transaction_receipt(w3.eth.send_raw_transaction(signed.raw_transaction), timeout=30)
        print("status da transação:", receipt.status)
        if receipt.status != 1:
            raise SystemExit("A transação falhou")

    if not contract.functions.isSolved().call():
        send(contract.functions.reset(player))
        print("owner após reset:", contract.functions.owner().call())
        send(contract.functions.transferDeposit())
    print("resolvido:", contract.functions.isSolved().call())
    print("resposta:", urllib.request.urlopen(base + "/challenge/solve").read().decode())


if __name__ == "__main__":
    main()
