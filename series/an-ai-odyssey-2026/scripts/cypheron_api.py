"""Query the authorized Nightmare n8n API with a locally generated token."""

import sys
import requests


host, token_path, route = sys.argv[1:4]
with open(token_path, encoding="ascii") as token_file:
    token = token_file.read().strip()

response = requests.get(
    f"http://{host}:5678{route}",
    cookies={"n8n-auth": token},
    timeout=15,
)
print(response.status_code)
print(response.text[:5000])
