"""Start the lab escape script with a real root UID from the lab's setuid Bash."""

import os

print(f"before: uid={os.getuid()} euid={os.geteuid()}", flush=True)
os.setuid(0)
print(f"after: uid={os.getuid()} euid={os.geteuid()}", flush=True)
os.execv("/bin/bash", ["/bin/bash", "/home/door/cave_escape.sh"])
