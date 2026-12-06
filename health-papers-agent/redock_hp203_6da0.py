"""Re-dock for HP-203 (2026-12-06): NfGlck inhibitors on 6DA0.

AUDIT: the pipeline's target identification FAILED for this topic. It
resolved "Naegleria fowleri glucokinase" to ChEMBL CHEMBL2074, human
maltase-glucoamylase (Homo sapiens), UniProt A0A6A5BM07 ("SIS
domain-containing protein") — the wrong enzyme in the wrong organism.
Its 55 "ligands" are human maltase-glucoamylase inhibitors (iminosugars)
and play no part in this paper; the failed run is preserved in
dock-HP-203-2026-12-06.json. ChEMBL has no Naegleria fowleri
glucokinase target, so the benchmark set is built instead from the
single-assay inhibitor panel of Milanes et al. 2019 (AAC 63:e02410-18,
Table 2), all measured under one protocol.

Benchmark structure is 6DA0: N. fowleri glucokinase (NfGlck) + glucose
(BGC) + AMPPNP (ANP), 2.2 A (Milanes et al. 2019). CENTRE CHOICE: the
pipeline's dock._ligand_center picks the ANP (ATP-site) centroid
[75.59, 43.70, 7.43]. This script instead centres on the glucose (BGC)
centroid [71.00, 54.57, 9.25], computed directly from the PDB file,
because the substrate pocket is the canonical inhibitor site for
glucokinase inhibitors (glucosamine, the known competitive inhibitor,
binds there; the paper's structural analysis centres on glucose binding
via Thr127/His231). The 22.5 A box still partly covers the ATP site.
Caveat (stated in the paper): the two MMV compounds are mixed
inhibitors with respect to ATP and may bind at the ATP site or
allosterically, so a poor glucose-site score for them is a centre
question as well as a scoring question; an ATP-site re-dock is a listed
follow-up.

Compounds (all IC50s vs NfGlck, Milanes 2019 Table 2, single assay):
  MMV688271  0.70 +/- 0.09 uM (most potent; HsGlck 2.6 uM, poorly selective)
  ebselen    0.88 +/- 0.06 uM (toxic to N. fowleri, EC50 6.2 uM; promiscuous)
  MMV688179  2.02 +/- 0.31 uM (selective: HsGlck >10 uM)
  ML205      >10 uM (negative control: potent vs TbHK1, inactive vs NfGlck)
  miltefosine: clinical reference — CDC-recommended PAM drug, NOT an
    NfGlck inhibitor (no NfGlck IC50). Docked as a control: a good score
    here would be a false-positive signal.
SID162211080 (2.9 uM) could not be docked: its PubChem SID is not
resolvable via PUG REST ("Unrecognized identifier namespace") and no
SMILES is available from a verified source.
"""
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D

PDB = "6DA0"
GOAL = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts"
OUT = GOAL + "/hidden_files/dock-HP-203-2026-12-06-6da0.json"

pdb_path = D._pdb_path(PDB)

# Glucose (BGC) centroid, computed directly from the PDB file.
pts = []
with open(pdb_path) as f:
    for line in f:
        if line.startswith("HETATM") and line[17:20].strip() == "BGC":
            pts.append((float(line[30:38]), float(line[38:46]), float(line[46:54])))
CENTER = [round(sum(c[i] for c in pts) / len(pts), 2) for i in range(3)]
print("CENTRE (glucose/BGC centroid, %d atoms):" % len(pts), CENTER, flush=True)
print("NOTE: dock._ligand_center picks the ANP centroid [75.59, 43.70, 7.43];",
      "glucose site used instead — see module docstring.", flush=True)

jobs = [
    ("MMV688271 (IC50 0.70 uM)",
     "C1=CC(=C(C=C1C2=CC=C(O2)C3=CC(=C(C=C3)N=C(N)N)Cl)Cl)N=C(N)N"),
    ("ebselen (IC50 0.88 uM)",
     "C1=CC=C(C=C1)N2C(=O)C3=CC=CC=C3[Se]2"),
    ("MMV688179 (IC50 2.02 uM)",
     "C1=CC(=C(C=C1N=C(N)N)Cl)C2=CC=C(O2)C3=C(C=C(C=C3)N=C(N)N)Cl"),
    ("ML205 (IC50 >10 uM, negative control)",
     "CC(C)(C)C1=CC=C(C=C1)C(=O)NC2=CC(=C(C=C2C(=O)O)Br)Cl"),
    ("miltefosine (clinical ref, no NfGlck IC50)",
     "CCCCCCCCCCCCCCCCOP(=O)([O-])OCC[N+](C)(C)C"),
]

results = []
for label, smi in jobs:
    print("DOCKING:", label, flush=True)
    r = D.dock(smi, PDB, CENTER, box_size=22.5)
    r["label"] = label
    print("  ->", r.get("affinity_kcal_mol"), r.get("poses"), r.get("ok"), flush=True)
    results.append(r)
    with open(OUT, "w") as f:
        json.dump({"pdb_id": PDB, "center": CENTER, "resolution": 2.2,
                   "note": ("6DA0 N. fowleri glucokinase + glucose + AMPPNP, "
                            "2.2 A; centre = glucose (BGC) centroid computed "
                            "from the PDB file; replaces the pipeline run, "
                            "whose target resolved to human maltase-"
                            "glucoamylase (CHEMBL2074) and which found no PDB"),
                   "results": results}, f, indent=1)
print("SAVED:", OUT)
