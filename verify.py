"""Check public Y4 archive integrity and assembly references without loading the EDA editor."""
import csv
import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for row in (ROOT / "SHA256SUMS").read_text().splitlines():
    digest, path = row.split("  ", 1)
    if hashlib.sha256((ROOT / path).read_bytes()).hexdigest() != digest:
        raise ValueError(f"Unexpected content in {path}")

with zipfile.ZipFile(ROOT / "design/Y4-60x75.epro2") as z:
    assert z.testzip() is None
    source, = [p for p in z.namelist() if p.endswith(".epru")]
    docs = [json.loads(line.split(b"||")[1][:-1]) for line in z.read(source).splitlines()
            if line.startswith(b'{"type":"DOCHEAD"}')]
    assert {"SCH_PAGE", "PCB"} <= {d["docType"] for d in docs}
    assert all(not d["user"] for d in docs)
fab = ROOT / "fabrication"
with zipfile.ZipFile(next(fab.glob("*Gerber.zip"))) as z:
    assert z.testzip() is None
    assert {".GKO", ".GTL", ".GBL", ".DRL"} <= {Path(p).suffix for p in z.namelist()}


def table(kind):
    with next(fab.glob(f"*-{kind}.csv")).open(encoding="utf-8-sig", newline="") as fp:
        return list(csv.DictReader(fp))


bom = set()
for part in table("BOM"):
    refs = part["Designator"].split(",")
    assert len(refs) == int(part["Quantity"])
    assert not bom.intersection(refs)
    bom.update(refs)
    if not part["LCSC Part #"]:
        print("Check sourcing and assembly:", refs, part["Comment"])
placements = table("CPL")
cpl = {part["Designator"] for part in placements}
assert len(cpl) == len(placements)
assert {"U3", "J3", "J4", "J7", "SW1", "SW2"} <= bom
assert not cpl-bom, cpl-bom
print(f"BOM: {len(bom)} parts, CPL: {len(cpl)} placements, BOM-only: {sorted(bom-cpl)}")
