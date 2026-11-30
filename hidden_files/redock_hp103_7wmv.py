"""Corrected re-dock for HP-103 (SGLT1 / sotagliflozin).

The pipeline's find_pdb_for_uniprot only accepts X-ray <3.0 A, so it missed
the only human SGLT1 inhibitor-bound structure: 7WMV (cryo-EM, 3.2 A,
hSGLT1-MAP17 + LX2761, Niu et al. Nat Commun 2022, DOI
10.1038/s41467-022-33421-7). Dock the query (sotagliflozin) + top 5 ChEMBL
leads at the LX2761 (1YI) centroid via D._ligand_center.
"""
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D  # noqa: E402

PDB = "7WMV"
path = D._pdb_path(PDB)
center = D._ligand_center(path)
print("CENTER:", center, flush=True)

src = json.load(open("/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-103-2026-11-30.json"))
leads = src["leads"][:6]  # rank 1 = query sotagliflozin + 5 leads
results = []
for l in leads:
    r = D.dock(l["smiles"], PDB, center)
    print("DOCKED:", l.get("label"), r, flush=True)
    results.append({"label": l.get("label"), "smiles": l["smiles"],
                    "similarity": l.get("similarity"), "score": l.get("score"),
                    "known_activity": l.get("known_activity"),
                    "descriptors": l.get("descriptors"),
                    "pains": l.get("pains"), "tox": l.get("tox"),
                    "docking": r})

out = {"ok": True, "pdb_id": PDB, "resolution": 3.2, "method": "cryo-EM",
       "center": center, "centre_ligand": "1YI (LX2761)",
       "citation": "Niu et al., Nat Commun 2022, DOI 10.1038/s41467-022-33421-7, PMID 36307403",
       "results": results}
json.dump(out, open("/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-103-2026-11-30-7WMV.json", "w"), indent=1)
print("SAVED", flush=True)
