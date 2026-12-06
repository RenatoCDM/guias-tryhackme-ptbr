"""Update only the lab's built-in internal workflow and invoke its webhook."""

import sys
import requests


host, token_path, command = sys.argv[1:4]
with open(token_path, encoding="ascii") as token_file:
    token = token_file.read().strip()

base = f"http://{host}:5678"
session = requests.Session()
session.cookies.set("n8n-auth", token)
workflow_id = "dtcGODz9L699bB7f"
response = session.get(f"{base}/rest/workflows/{workflow_id}", timeout=15)
response.raise_for_status()
workflow = response.json()["data"]
nodes = workflow["nodes"]
run_node = next(node for node in nodes if node["name"] == "Run")
print("Previous command length:", len(run_node["parameters"]["command"]))
run_node["parameters"]["command"] = command
body = {
    "name": workflow["name"],
    "nodes": nodes,
    "connections": workflow["connections"],
    "settings": workflow["settings"],
    "staticData": workflow["staticData"],
}
response = session.patch(f"{base}/rest/workflows/{workflow_id}", json=body, timeout=15)
print("Patch:", response.status_code)
response.raise_for_status()
response = session.post(f"{base}/webhook/secret-webhook", json={}, timeout=30)
print("Webhook:", response.status_code, response.text[:3000])
