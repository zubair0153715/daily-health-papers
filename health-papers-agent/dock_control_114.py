"""HP-114 control re-dock on 3OCN (ceftazidime's own PBP3 structure).

The primary HP-114 benchmark ran on 7AU1 (benzoxaborole complex) — a
cross-dock for ceftazidime. This control re-docks ceftazidime (self
re-dock) and the two ChEMBL leads on PDB 3OCN, P. aeruginosa PBP3 in
complex with ceftazidime (Sainsbury et al. 2011), grid centred on the
co-crystallised (acylated) ceftazidime via dock._ligand_center.
Same protocol (Vina 1.2.7, box 22.5 A). If the ranking reverses here,
the 7AU1 result is discarded.
"""
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D

SRC = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-114-2026-12-01.json"
OUT = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-114-3OCN-2026-12-01.json"

center = D._ligand_center(D._pdb_path("3OCN"))
print("CENTER 3OCN (co-crystallised ceftazidime):", center, flush=True)

res = json.load(open(SRC))
leads = res["leads"]
results = []
for l in leads:
    r = D.dock(l["smiles"], "3OCN", center, box_size=22.5)
    r["label"] = l["label"]
    r["rank"] = l.get("rank")
    r["known_activity"] = l.get("known_activity")
    r["pains"] = l.get("pains")
    results.append(r)
    print("DOCK:", r.get("label"), r.get("affinity_kcal_mol"), r.get("ok"), flush=True)

results.sort(key=lambda x: x.get("affinity_kcal_mol", 999))
out = {
    "ok": True,
    "control": True,
    "target": "Pseudomonas aeruginosa PBP3 (UniProt G3XD46, FtsI)",
    "structure": "PDB 3OCN — P. aeruginosa PBP3 in complex with ceftazidime (X-ray; Sainsbury et al. 2011)",
    "center": center,
    "box_size": 22.5,
    "note": "Control re-dock: ceftazidime docked into its own co-crystal structure (self re-dock); the two leads are cross-docks here.",
    "results": results,
}
json.dump(out, open(OUT, "w"), indent=1)
print("SAVED:", OUT, flush=True)
