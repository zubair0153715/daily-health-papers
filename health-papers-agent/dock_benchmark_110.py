"""HP-110 re-dock with the CORRECTED grid centre.

Audit: the first 6JED dock used centre (16.09, -9.17, 24.88), which is the
centroid of EPE (HEPES buffer) — the _ligand_center picker chose it because
the true co-crystallised inhibitor MCR has only 5 atoms (< 6 threshold).
The active site (Zn301/Zn302 + MCR) sits ~6.4 A away, so the first scores
are unreliable and are DISCARDED. This script re-docks the two leads on
6JED with the grid centred on the MCR ligand centroid (18.48, -3.53, 23.16),
computed directly from the PDB HETATM records. Taniborbactam is retried
to confirm the boron failure (Vina: 'Atom type B is not a valid AutoDock
type').
"""
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D

SRC = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-110-2026-12-01.json"
OUT = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-110-6JED-corrected-2026-12-01.json"

CENTER = [18.48, -3.53, 23.16]  # MCR ligand centroid in 6JED (active site, next to Zn301/Zn302)

res = json.load(open(SRC))
leads = res["leads"]
results = []
for l in leads:
    r = D.dock(l["smiles"], "6JED", CENTER, box_size=22.5)
    r["label"] = l["label"]
    r["rank"] = l.get("rank")
    r["known_activity"] = l.get("known_activity")
    r["pains"] = l.get("pains")
    results.append(r)
    print("DOCK:", r.get("label"), r.get("affinity_kcal_mol"), r.get("ok"),
          (r.get("error") or "")[:100], flush=True)

results.sort(key=lambda x: x.get("affinity_kcal_mol", 999))
out = {
    "ok": True,
    "corrected_centre": True,
    "target": "Imipenemase 1 (IMP-1) metallo-beta-lactamase (UniProt P52699, Serratia marcescens)",
    "structure": "PDB 6JED — IMP-1 in complex with MCR (X-ray, 1.57 A)",
    "center": CENTER,
    "center_note": "MCR ligand centroid (active site, adjacent to catalytic Zn301/Zn302). First run used the HEPES buffer centroid by mistake; those scores are discarded.",
    "box_size": 22.5,
    "results": results,
}
json.dump(out, open(OUT, "w"), indent=1)
print("SAVED:", OUT, flush=True)
