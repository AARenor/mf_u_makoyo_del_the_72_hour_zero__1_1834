"""Write the make.fun bounty entry to the requested output folder."""

import os
import sys
from pathlib import Path

TEXT = "Sister's homework still on the table. LinkedIn DM to two realtors: 'Your bio has no way to book a call. Booking page, $250, live tonight, pay on delivery.' Both pay by Friday, homework untouched."

assert 1 <= len(TEXT) <= 280

configured_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if configured_dir is None:
    configured_dir = os.environ.get("OUTPUT_DIR")
if configured_dir is None:
    configured_dir = "/output"

output_dir = Path(configured_dir)
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))

print(len(TEXT), file=sys.stderr)
