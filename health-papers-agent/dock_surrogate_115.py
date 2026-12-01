"""Surrogate-species dock for HP-115 (MmpL3).

No experimental M. tuberculosis MmpL3 structure exists (RCSB query by
UniProt P9WJV5 returned none). The published structures are all
M. smegmatis MmpL3, which the literature treats as a reliable surrogate
(ACS Omega 2024: "M. smegmatis MmpL3 is sufficient and reliable for
discovering inhibitors for the M. tuberculosis MmpL3 transporter").
Dock the top-5 ranked leads + SQ109 (query) on PDB 6AJG (M. smegmatis
MmpL3 in complex with SQ109), grid centred on the co-crystallised
SQ109 ligand via dock._ligand_center — same protocol as run_docking.py.
"""
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D

SRC = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-115-2026-12-01.json"
OUT = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-115-6AJG-2026-12-01.json"

res = json.load(open(SRC))
leads = res["leads"]
center = D._ligand_center(D._pdb_path("6AJG"))
print("CENTER 6AJG (co-crystallised SQ109):", center, flush=True)

# top 5 by rank excluding QUERY, plus QUERY itself
top = [l for l in leads if l.get("label") != "QUERY"][:5]
query = next(l for l in leads if l.get("label") == "QUERY")
results = []
for l in top + [query]:
    r = D.dock(l["smiles"], "6AJG", center, box_size=22.5)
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
    "target": "M. tuberculosis MmpL3 (UniProt P9WJV5)",
    "structure": "PDB 6AJG — M. smegmatis MmpL3 in complex with SQ109 (X-ray, 3.2 A)",
    "center": center,
    "box_size": 22.5,
    "note": "No M. tuberculosis MmpL3 experimental structure exists; 6AJG is the M. smegmatis surrogate used in the published literature (Zhang et al. 2019; Carbone et al. 2023; ACS Omega 2024). All scores are cross-species surrogate docks, labelled as such in the paper.",
    "results": results,
}
json.dump(out, open(OUT, "w"), indent=1)
print("SAVED:", OUT, flush=True)
