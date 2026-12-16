#!/usr/bin/env python3
"""Генерация учебного архива samples_v01.zip с известными смещениями."""
import io, zipfile
from pathlib import Path

SIG = b"TMP{VIRUS}"
OUT = Path("samples_v01.zip")
buf = {}


def add(name, data):
    buf[name] = data


add("TMP{VIRUS}.txt", b"clean file, signature only in the name\n")
add("docs/notes.txt", b"# notes\n" + b"padding " * 6 + SIG + b"\ntail\n")
add("docs/letter_utf16.txt", "письмо с TMP{VIRUS} внутри\n".encode("utf-16"))
add("docs/readme.md", b"# readme\nnothing here\n")
add("bin/tool.dat", bytes(64) + SIG + bytes(64))

log = []
for i in range(120):
    log.append(b"line %d: timeout in request\n" % i if i % 2 == 0 else b"line %d: ok\n" % i)
add("logs/system.log", b"".join(log))

big = bytearray(700000)
big[400040:400040 + len(SIG)] = SIG
add("big/dump_large.bin", bytes(big))

trace = bytearray(400100)
step = (400040 - 92) // 1532
for i in range(1532):
    trace[92 + i * step:92 + i * step + 7] = b"timeout"
trace[400040:400047] = b"timeout"
add("big/trace_large.log", bytes(trace))

add("empty/zero.txt", b"")
add("nested/fake.zip", b"PKxx not a real archive")
inner = io.BytesIO()
with zipfile.ZipFile(inner, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("deep/payload.txt", b"start " + SIG + b" end\n")
add("docs/note2.txt", b"alpha " + SIG + b"\n")
add("docs/note3.txt", b"beta " + SIG + b"\n")
add("logs/errors.txt", b"gamma " + SIG + b"\n")
add("bin/readme.txt", b"delta " + SIG + b"\n")
add("nested/inner.zip", inner.getvalue())
add("tricky.bin", b"TMP{VI" + bytes(3) + b"RUS} TMP{TMP{VIRUS}} TMP{")

with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    for name, data in buf.items():
        z.writestr(name, data)
print(f"wrote {OUT} with {len(buf)} entries")
