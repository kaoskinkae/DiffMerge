"""Compile the single-line UTF-8 PO entries used in this repository (Python 3)."""
import gettext
import io
import json
from pathlib import Path
import re
import struct

root = Path(__file__).resolve().parent
messages = {}
lines = (root / "es.po").read_text(encoding="utf-8").splitlines()
for line in lines:
    if line.startswith("msgid "):
        key = json.loads(line[6:])
    elif line.startswith("msgstr "):
        value = json.loads(line[7:])
        if key in messages or not value:
            raise ValueError(key)
        for pattern in [r"%[-+0-9.]*[a-zA-Z%]", r"\n", r"\t.*"]:
            if key and re.findall(pattern, key) != re.findall(pattern, value):
                raise ValueError((key, value))
        messages[key] = value
        key = None
    elif line and not line.startswith("#"):
        raise ValueError(line)
keys = sorted(messages)
count = len(keys)
offset = 28 + count * 16
tables = bytearray(struct.pack("<7I", 0x950412de, 0, count, 28, 28 + count*8, 0, 0))
data = bytearray()
for string in keys + [messages[key] for key in keys]:
    raw = string.encode("utf-8")
    tables.extend(struct.pack("<2I", len(raw), offset + len(data)))
    data.extend(raw + b"\0")
compiled = bytes(tables + data)
catalog = gettext.GNUTranslations(io.BytesIO(compiled))
for key in keys:
    if key and catalog.gettext(key) != messages[key]:
        raise ValueError(key)
(root / "diffmerge.mo").write_bytes(compiled)
print(count - 1, "mensajes verificados")
