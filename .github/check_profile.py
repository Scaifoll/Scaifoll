"""Check the profile's two translations and local assets without network access."""
from pathlib import Path
import re
from xml.etree import ElementTree


def links(path):
    targets = set(re.findall(r"\]\(([^)]+)\)", Path(path).read_text(encoding="utf-8")))
    for target in targets:
        if not target.startswith("https://") and not Path(target).is_file():
            raise SystemExit(f"Broken local link in {path} — {target}")
    return {link for link in targets if link.startswith("https://")}


ElementTree.parse("assets/horizon.svg")
english, russian = links("README.md"), links("README.ru.md")
if not english or english != russian:
    raise SystemExit(f"Different destinations in the two profiles — {english ^ russian}")
print(f"Verified the artwork and {len(english)} shared destinations")
