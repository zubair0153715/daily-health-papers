"""Cryo-EM re-dock for HP-180 (ATM).

AUDIT: the standard pipeline found no PDB (no_pdb_found) because its
picker only accepts X-ray structures < 3.0 A — and no X-ray ATM structure
exists. UniProt Q13315 lists 13 PDB cross-references: 12 cryo-EM (2.50-7.82 A)
plus one NMR fragment (6HKA). The correct structure is PDB 7NI5: human ATM
kinase with bound inhibitor KU-55933, 2.78 A cryo-EM. 7NI5 contains two
KU-55933 copies (residue UF8 3101, chains A and B, 27 atoms each — one per
active site of the ATM dimer); _ligand_center picks the chain-A copy.
Centre audited: pipeline (111.65, 150.22, 210.99) == direct centroid of the
27 chain-A UF8 atoms (111.65, 150.22, 210.99), distance 0.00 A.

Dock the top-5 ranked leads + AZD0156 (QUERY) on 7NI5, grid centred on the
co-crystallised KU-55933 via dock._ligand_center — same protocol as
run_docking.py. NOTE: CHEMBL3960662 is AZD0156 itself (Tanimoto 1.0, same
formula C26H31N5O3, MW 461.57, ChEMBL IC50 0.575 nM vs published 0.58 nM) —
docking both is an internal replicate of the same molecule, labelled as
such in the paper.
"""
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D

BASE = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts"
SRC = BASE + "/hidden_files/dock-HP-180-2026-12-11.json"
OUT = BASE + "/hidden_files/dock-HP-180-7NI5-2026-12-11.json"

res = json.load(open(SRC))
leads = res["leads"]
center = D._ligand_center(D._pdb_path("7NI5"))
print("CENTER 7NI5 (co-crystallised KU-55933, chain A):", center, flush=True)

top = [l for l in leads if l.get("label") != "QUERY"][:5]
query = next(l for l in leads if l.get("label") == "QUERY")
results = []
for l in top + [query]:
    r = D.dock(l["smiles"], "7NI5", center, box_size=22.5)
    r["label"] = l["label"]
    r["rank"] = l.get("rank")
    r["known_activity"] = l.get("known_activity")
    r["pains"] = l.get("pains")
    results.append(r)
    print("DOCK:", r.get("label"), r.get("affinity_kcal_mol"), r.get("ok"), flush=True)

results.sort(key=lambda x: x.get("affinity_kcal_mol", 999))
out = {
    "ok": True,
    "cryo_em": True,
    "target": "Serine-protein kinase ATM (UniProt Q13315)",
    "structure": "PDB 7NI5 — human ATM kinase with bound inhibitor KU-55933 (cryo-EM, 2.78 A)",
    "center": center,
    "box_size": 22.5,
    "note": ("Standard pipeline found no PDB (X-ray-only picker; no X-ray ATM structure exists; "
             "UniProt Q13315 lists 12 cryo-EM + 1 NMR structure). 7NI5 carries two KU-55933 copies "
             "(UF8 3101, chains A/B, 27 atoms each); centre on chain A, audited 0.00 A. "
             "CHEMBL3960662 is AZD0156 itself — internal replicate."),
    "results": results,
}
json.dump(out, open(OUT, "w"), indent=1)
print("SAVED:", OUT, flush=True)
