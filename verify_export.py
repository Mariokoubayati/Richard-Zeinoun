"""Verify every original website file against the export checksums."""
import hashlib
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
failures = []
expected = set()
for line in (root / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
    digest, name = line.split("  ", 1)
    expected.add(name)
    file = root / name
    if not file.is_file():
        failures.append(f"MISSING: {name}")
    elif hashlib.sha256(file.read_bytes()).hexdigest() != digest:
        failures.append(f"CHANGED: {name}")
actual = {p.relative_to(root).as_posix() for p in (root / "website").rglob("*") if p.is_file()}
failures.extend(f"EXTRA: {name}" for name in sorted(actual - expected))
if failures:
    print("\n".join(failures))
    sys.exit(1)
print(f"PASS: all {len(expected)} original website files are byte-for-byte unchanged.")
