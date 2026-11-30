"""Corrected re-dock for HP-120 (PfCRT / chloroquine).

The pipeline's find_pdb_for_uniprot only accepts X-ray <3.0 A, so it missed
the only experimental PfCRT structure: 6UKJ (cryo-EM, 3.3 A, 7G8 isoform,
Kim et al. Nature 2019, DOI 10.1038/s41586-019-1795-x). 6UKJ has NO bound
drug, so there is no ligand centroid to use. Grid centre = centroid of the
CA atoms of the nine resistance positions whose mutations the Nature paper
states line the central negatively charged cavity (the principal CQ/PPQ
interaction site): 7G8/Dd2 haplotype residues 72, 74, 75, 76, 220, 271, 326,
356, 371 in chain A. This is a cavity-proxy centre, documented as such in
the paper — not a ligand centroid.

IMPORTANT correction recorded here: the five ChEMBL "leads" are ELQ-337
analogues whose quoted IC50s (2.5-8.2 nM) are WHOLE-CELL antiplasmodial
activities from the ELQ-337 paper (ChEMBL document CHEMBL5727583, 2020),
not PfCRT binding. ELQs target cytochrome bc1 (Qo site). Docking them on
PfCRT therefore tests whether whole-cell actives fit the PfCRT cavity — it
does NOT test PfCRT inhibition. The paper states this plainly.
"""
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D  # noqa: E402

PDB = "6UKJ"
CAVITY_RESIDUES = [72, 74, 75, 76, 220, 271, 326, 356, 371]

path = D._pdb_path(PDB)
coords = []
found = []
with open(path) as f:
    for line in f:
        if not line.startswith("ATOM"):
            continue
        chain = line[21]
        name = line[12:16].strip()
        try:
            resseq = int(line[22:26])
        except ValueError:
            continue
        if chain == "A" and name == "CA" and resseq in CAVITY_RESIDUES:
            coords.append([float(line[30:38]), float(line[38:46]), float(line[46:54])])
            found.append(resseq)
print("CAVITY RESIDUES FOUND:", sorted(set(found)), flush=True)
assert len(coords) == len(CAVITY_RESIDUES), f"only {len(coords)} of {len(CAVITY_RESIDUES)} residues found"
center = [round(sum(c[i] for c in coords) / len(coords), 2) for i in range(3)]
print("CENTER:", center, flush=True)

src = json.load(open("/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-120-2026-11-30.json"))
leads = src["leads"][:6]  # rank 1 = query chloroquine + 5 ELQ leads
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

out = {"ok": True, "pdb_id": PDB, "resolution": 3.3, "method": "cryo-EM",
       "center": center, "centre_definition": "centroid of CA atoms of chain-A residues 72,74,75,76,220,271,326,356,371 (resistance positions lining the central cavity, Kim et al. Nature 2019)",
       "citation": "Kim et al., Nature 2019;576:315-320, DOI 10.1038/s41586-019-1795-x, PMID 31776516",
       "correction": "Lead IC50s are whole-cell antiplasmodial activities (ELQ-337 paper, ChEMBL doc CHEMBL5727583, 2020), NOT PfCRT binding. ELQs target cytochrome bc1.",
       "results": results}
json.dump(out, open("/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-120-2026-11-30-6UKJ.json", "w"), indent=1)
print("SAVED", flush=True)
