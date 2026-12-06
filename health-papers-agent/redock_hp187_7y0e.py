"""Re-dock for HP-187 (2026-12-06): camostat + 4 ChEMBL TMPRSS2 inhibitors
on 7Y0E.

AUDIT: the pipeline's auto-pick was 8V04 (TMPRSS2, 1.58 A, acylated by
nafamostat) — a real TMPRSS2 structure — but every dock failed with
"pdb parse failed" (the acylated-Ser covalent adduct breaks the receptor
prep). The failure is preserved in dock-HP-187-2026-12-06.json and plays
no part in this paper.

Benchmark structure is 7Y0E: human TMPRSS2 in complex with camostat,
2.39 A (Wang et al., Nat Commun 2023, 14:7574, PMID 37990007). Centre =
centroid of the co-crystallised camostat fragment (GBS) via
dock._ligand_center (audit). Note: the pipeline's CHEMBL590799 IS
camostat (pref_name CAMOSTAT) — the same molecule as the QUERY written
in a different SMILES dialect — so both are docked here as a
same-molecule reproducibility check, as in the HP-095 DSM265 re-dock.
Camostat and nafamostat are COVALENT inhibitors (acyl-enzyme intermediate
at Ser441); rigid Vina docking cannot see the covalent bond, which is the
paper's central honesty limit.
"""
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D

PDB = "7Y0E"
GOAL = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts"
OUT = GOAL + "/hidden_files/dock-HP-187-2026-12-06-7y0e.json"

pdb_path = D._pdb_path(PDB)
CENTER = D._ligand_center(pdb_path)
print("CENTRE (camostat-GBS centroid via dock._ligand_center):", CENTER, flush=True)

pipe = json.load(open(GOAL + "/hidden_files/dock-HP-187-2026-12-06.json"))
by_label = {l["label"]: l for l in pipe["leads"]}
jobs = [("camostat (reference)", by_label["QUERY"]["smiles"])]
for lab in ["CHEMBL590799", "CHEMBL273264", "CHEMBL5619680", "CHEMBL3219102"]:
    l = by_label[lab]
    act = (l.get("known_activity") or {}).get("activity") or "no activity"
    jobs.append((f"{lab} ({act})", l["smiles"]))
    print("JOB:", jobs[-1][0], flush=True)

results = []
for label, smi in jobs:
    print("DOCKING:", label, flush=True)
    r = D.dock(smi, PDB, CENTER, box_size=22.5)
    r["label"] = label
    print("  ->", r.get("affinity_kcal_mol"), r.get("poses"), r.get("ok"), flush=True)
    results.append(r)
    with open(OUT, "w") as f:
        json.dump({"pdb_id": PDB, "center": CENTER, "resolution": 2.39,
                   "note": ("7Y0E human TMPRSS2 + camostat, 2.39 A; centre "
                            "= camostat-GBS centroid via dock._ligand_center; "
                            "replaces the pipeline's 8V04 auto-pick, whose "
                            "docks all failed with 'pdb parse failed'"),
                   "results": results}, f, indent=1)
print("SAVED:", OUT)
