#!/usr/bin/env python3
"""THE WORLD IN ONE DAY - news-image-20261127.

Copies the pre-rendered 1024x1024 broadsheet (entry.png: 40 verified
27 November 2026 stories across 9 regions, led by the Hong Kong fire,
the Gulf escalation and Black Friday) to the grader output directory.

Stdlib only (os, shutil). Deterministic: a byte copy, the same bytes
on every run. The image itself was drawn in-session with PIL from the
verified story list; this program only ships it to /output.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, DST)
size = os.path.getsize(DST)
assert size <= 1048576, "entry.png over 1 MiB: %d bytes" % size
print("wrote %s (%d bytes)" % (DST, size))
