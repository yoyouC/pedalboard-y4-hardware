"""Check public Y4 archive integrity and assembly references without loading the EDA editor."""
from collections import defaultdict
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
    records = z.read(source).splitlines()
    docs = [json.loads(line.split(b"||")[1][:-1]) for line in records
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


def board_pads(lines):
    """Resolve the latest PCB attributes and pad records, including deleted rows."""
    doc = None
    live = {}
    for line in lines:
        if not line.startswith((b'{"type":"DOCHEAD"', b'{"type":"ATTR"', b'{"type":"PAD_NET"')):
            continue
        head, payload = line.split(b"||", 1)
        head = json.loads(head)
        kind = head["type"]
        data = payload.removesuffix(b"|")
        if kind == "DOCHEAD":
            doc = json.loads(data)["docType"]
        elif doc == "PCB":
            key = kind, head["id"]
            if data:
                live[key] = json.loads(data)
            else:
                live.pop(key, None)
    refs = {v["parentId"]: v["value"] for (k, _), v in live.items()
            if k == "ATTR" and v["key"] == "Designator"}
    result = defaultdict(dict)
    for (kind, ident), data in live.items():
        if kind == "PAD_NET":
            _, parent, pad, *_ = json.loads(ident)
            pads = result[refs[parent]]
            assert pad not in pads or pads[pad] == data["padNet"]
            pads[pad] = data["padNet"]
    return result


pads = board_pads(records)
assert set(pads) == bom == cpl
routes = [(ref, pin, net) for ref, pins in pads.items() for pin, net in pins.items() if net]
assert len(routes) == 164 and len({net for _, _, net in routes}) == 38
assert pads["U3"]["22"] == "ADC_L" and pads["U3"]["27"] == "DAC_L"
assert pads["U3"]["21"] == pads["U3"]["28"] == ""
assert pads["J3"]["2"] == "GTR_TIP" and pads["J4"]["2"] == "AMP_TIP"
assert [pads["J2"][k] for k in "123"] == ["BOOT_PAD", "GND", "ESP_EN"]
assert [pads["J7"][k] for k in "12345678"] == [
    "GND", "3V3", "TFT_SCK", "TFT_MOSI", "TFT_RST", "TFT_DC", "TFT_CS", "TFT_BL"]
for n in (1, 2):
    assert pads[f"SW{n}"]["1"] == f"FS{n}_SW" and pads["U3"][str(n+3)] == f"FS{n}_N"
with (ROOT / "design/connected-pads.csv").open(encoding="utf-8", newline="") as fp:
    data = csv.reader(fp)
    assert next(data) == ["Designator", "Pad", "Net"]
    assert sorted(routes) == sorted(map(tuple, data))
print("PCB archive: 164 connected pads, 38 nets, J2/J3/J4/J7, U3 audio and two switches OK")
