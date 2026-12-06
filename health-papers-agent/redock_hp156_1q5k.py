"""Re-dock for HP-156 (2026-12-06): tideglusib + 4 ChEMBL GSK-3beta analogues
on 1Q5K.

AUDIT: the pipeline's auto-pick was 1O6L, which is NOT GSK-3beta — it is
an activated Akt/PKB-PIF chimera ternary complex with AMP-PNP and a GSK3
substrate peptide (Yang et al., Nat Struct Biol 2002). Docking GSK-3beta
inhibitors into Akt's ATP pocket would be meaningless, so the 1O6L scores
were discarded (kept in dock-HP-156-2026-12-06-1o6l-audit-failed.json)
and the same five compounds were re-docked here.

Benchmark structure is 1Q5K: human GSK-3beta in complex with AR-A014418
(TMU), 1.94 A (Bhat et al., J Biol Chem 2003, 278:45937, PMID 12928438).
Centre = centroid of the co-crystallised AR-A014418 via
dock._ligand_center (audit). Tideglusib is a NON-ATP-competitive,
irreversible inhibitor that binds near Cys199, not the ATP pocket — so
its score at this ATP site is reported as a deliberately mismatched
control, not as a potency estimate.
"""
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D

PDB = "1Q5K"
GOAL = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts"
OUT = GOAL + "/hidden_files/dock-HP-156-2026-12-06-1q5k.json"

pdb_path = D._pdb_path(PDB)
CENTER = D._ligand_center(pdb_path)
print("CENTRE (AR-A014418 centroid via dock._ligand_center):", CENTER, flush=True)

pipe = json.load(open(GOAL + "/hidden_files/dock-HP-156-2026-12-06.json"))
by_label = {l["label"]: l for l in pipe["leads"]}
jobs = [("tideglusib (reference)", by_label["QUERY"]["smiles"])]
for lab in ["CHEMBL564450", "CHEMBL4077376", "CHEMBL491647", "CHEMBL5407971"]:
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
        json.dump({"pdb_id": PDB, "center": CENTER, "resolution": 1.94,
                   "note": ("1Q5K human GSK-3beta + AR-A014418, 1.94 A; "
                            "centre = AR-A014418 centroid via "
                            "dock._ligand_center; replaces the pipeline's "
                            "wrong 1O6L (Akt) auto-pick"),
                   "results": results}, f, indent=1)
print("SAVED:", OUT)
