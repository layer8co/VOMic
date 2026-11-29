import json
import argparse
import urllib.request
from pathlib import Path


parser = argparse.ArgumentParser("VOMic installer")
parser.add_argument(
    "--nightly",
    action="store_true",
    help="Install the nightly build",
)
args = parser.parse_args()

# The binary name which resides in the client's system.
BINARY = "vomic"

release_url = "https://api.github.com/repos/layer8co/VOMic/releases/latest"

if args.nightly:
    release_url = "https://api.github.com/repos/layer8co/VOMic/releases/tags/nightly"



if args.nightly:
    print("Going to install vomic nightly.")
else:
    print("Going to install vomic stable.")

with open("/dev/tty") as tty:
    print("Proceed? Press Enter to continue")
    tty.readline()

with urllib.request.urlopen(release_url) as response:
    release = json.load(response)

asset = next(
    a for a in release["assets"]
    if a["name"] == "vomic-linux-amd64"
)

install_dir = Path.home() / ".local/bin"
install_dir.mkdir(parents=True, exist_ok=True)

destination = install_dir / BINARY

print(f"Downloading asset: {asset["browser_download_url"]}")
urllib.request.urlretrieve(asset["browser_download_url"], destination)
destination.chmod(0o755)

print(f"Installed {BINARY} to {destination}")
