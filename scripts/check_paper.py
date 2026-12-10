"""Check that a paper's main.tex contains exactly the tables and plotted values produced by
make_tables.py.  Usage: python scripts/check_paper.py path/to/main.tex"""
import re
import sys
from pathlib import Path

tex = Path(sys.argv[1]).read_text()
norm = lambda s: re.sub(r"\s+", "", s)
T = norm(tex)
bad = 0
for f in sorted(Path("results/tables").glob("*.tex")):
    rows = [l for l in f.read_text().splitlines() if l.rstrip().endswith(r"\\") and re.search(r"\d", l)]
    for r in rows:
        if norm(r) not in T:
            print(f"MISSING in {f.name}: {r}"); bad += 1
for l in Path("results/tables/pgfplots_coordinates.txt").read_text().splitlines():
    key, c = l.split("\t")
    if norm("coordinates " + c) not in T:
        print(f"MISSING series {key}: {c}"); bad += 1
print("OK: paper matches generated tables and coordinates" if not bad else f"{bad} mismatches")
sys.exit(1 if bad else 0)
