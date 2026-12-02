"""Surrogate-species re-dock for HP-119 (PfPKG).

AUDIT: the manual run docked on PDB 5E16, which is the N-terminal cGMP-
BINDING (regulatory) domain of PfPKG with cGMP bound — the grid was
centred on cGMP, not on the ATP-binding kinase site where ML10 binds.
Those scores (-7.37 to -7.67) are discarded; they measure fit in the
wrong pocket. The raw JSON is kept as dock-HP-119-2026-12-02.json with
its docking block marked wrong-site (see audit note appended there).

Correct structure: PDB 5EZR, P. vivax PKG kinase domain in complex with
ML10 (Baker et al. 2017, Nat Commun 8:430). The paper states the PvPKG
and PfPKG kinase domains are 92% identical in sequence and their apo
structures superpose with RMSD 0.3 A — the established surrogate, same
pattern as the MmpL3 6AJG surrogate paper (HP-115). Dock the same five
leads + ML10 (QUERY) on 5EZR, grid centred on the co-crystallised ML10
via dock._ligand_center — same protocol as run_docking.py.
"""
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D

BASE = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts"
SRC = BASE + "/hidden_files/dock-HP-119-2026-12-02.json"
OUT = BASE + "/hidden_files/dock-HP-119-5EZR-2026-12-02.json"

res = json.load(open(SRC))
leads = res["leads"]
center = D._ligand_center(D._pdb_path("5EZR"))
print("CENTER 5EZR (co-crystallised ML10):", center, flush=True)

top = [l for l in leads if l.get("label") != "QUERY"][:5]
query = next(l for l in leads if l.get("label") == "QUERY")
results = []
for l in top + [query]:
    r = D.dock(l["smiles"], "5EZR", center, box_size=22.5)
    r["label"] = l["label"]
    r["rank"] = l.get("rank")
    r["known_activity"] = l.get("known_activity")
    r["pains"] = l.get("pains")
    results.append(r)
    print("DOCK:", r.get("label"), r.get("affinity_kcal_mol"), r.get("ok"), flush=True)

results.sort(key=lambda x: x.get("affinity_kcal_mol", 999))
out = {
    "ok": True,
    "surrogate": True,
    "target": "Plasmodium falciparum cGMP-dependent protein kinase PfPKG (UniProt Q8I719)",
    "structure": "PDB 5EZR — P. vivax PKG kinase domain in complex with ML10 (X-ray, 2.5 A; Baker et al. 2017)",
    "center": center,
    "box_size": 22.5,
    "note": ("5E16 dock DISCARDED: that structure is the N-terminal cGMP-binding regulatory domain "
             "with cGMP bound, not the kinase domain; the grid sat on cGMP. 5EZR is the PvPKG kinase "
             "domain + ML10 co-crystal; kinase domains 92% identical, apo RMSD 0.3 A (Baker et al. 2017). "
             "All scores are cross-species surrogate docks, labelled as such in the paper."),
    "results": results,
}
json.dump(out, open(OUT, "w"), indent=1)
print("SAVED:", OUT, flush=True)
