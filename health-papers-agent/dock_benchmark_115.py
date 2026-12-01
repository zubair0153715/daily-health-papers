"""HP-115 salvage benchmark: dock literature MmpL3 inhibitors on 6AJG.

Why this exists (audit trail): the pipeline's first target pick was WRONG —
ChEMBL CHEMBL2074 is human maltase-glucoamylase, not MmpL3 (caught by
auditing the ChEMBL target record; the docked CHEMBL33494xx "leads" are
porcine maltase/sucrase inhibitors, not anti-TB compounds — those scores
were DISCARDED and are not reported in the paper). The true ChEMBL MmpL3
target is CHEMBL5465372 (M. smegmatis) with only 4 bioactivity records —
too thin for a ligand screen. No M. tuberculosis MmpL3 experimental
structure exists. So: benchmark the published MmpL3 inhibitors (SQ109,
AU1235, BM212, rimonabant, NITD-304 — SMILES fetched live from PubChem
by name, CIDs recorded) on PDB 6AJG (M. smegmatis MmpL3 + SQ109, 2.60 A),
grid centred on the co-crystallised SQ109 via dock._ligand_center.
All scores are surrogate-species cross-docks, labelled as such.
"""
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D

OUT = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-115-6AJG-benchmark-2026-12-01.json"

COMPOUNDS = [
    ("SQ109", "CC(=CCCC(=CCNCCNC1C2CC3CC(C2)CC1C3)C)C", 5274428,
     "reference; Phase 2b-3; KD vs Ms MmpL3 1.65 uM, vs Mtb MmpL3 1.2122 mM (Biochem Soc Trans 2020, Table 1)"),
    ("AU1235", "C1C2CC3CC1CC(C2)(C3)NC(=O)NC4=C(C(=C(C=C4)F)F)F", 54752297,
     "KD vs Ms MmpL3 0.29 uM, vs Mtb MmpL3 0.1322 mM (Biochem Soc Trans 2020, Table 1)"),
    ("BM212", "CC1=C(C=C(N1C2=CC=C(C=C2)Cl)C3=CC=C(C=C3)Cl)CN4CCN(CC4)C", 456926,
     "KD vs Mtb MmpL3 1.2844 mM (Biochem Soc Trans 2020, Table 1)"),
    ("rimonabant", "CC1=C(N(N=C1C(=O)NN2CCCCC2)C3=C(C=C(C=C3)Cl)Cl)C4=CC=C(C=C4)Cl", 104850,
     "co-crystallised in 6AJI; MmpL3 inhibitor (Zhang et al. 2019)"),
    ("NITD-304", "CC1(CCC(CC1)NC(=O)C2=CC3=C(N2)C=C(C=C3Cl)Cl)C", 72694224,
     "indole-2-carboxamide MmpL3 inhibitor, preclinical"),
]

center = D._ligand_center(D._pdb_path("6AJG"))
print("CENTER 6AJG:", center, flush=True)
results = []
for name, smi, cid, note in COMPOUNDS:
    r = D.dock(smi, "6AJG", center, box_size=22.5)
    r["label"] = name
    r["pubchem_cid"] = cid
    r["note"] = note
    results.append(r)
    print("DOCK:", name, r.get("affinity_kcal_mol"), r.get("ok"), flush=True)

results.sort(key=lambda x: x.get("affinity_kcal_mol", 999))
out = {
    "ok": True,
    "surrogate": True,
    "target": "M. tuberculosis MmpL3 (UniProt P9WJV5) — NO experimental structure; surrogate M. smegmatis MmpL3",
    "structure": "PDB 6AJG — M. smegmatis MmpL3 in complex with SQ109 (X-ray, 2.60 A)",
    "center": center,
    "box_size": 22.5,
    "audit": "Pipeline first pick CHEMBL2074 (human maltase-glucoamylase) was WRONG; true ChEMBL MmpL3 target CHEMBL5465372 has only 4 bioactivity records. Wrong-target dock scores discarded.",
    "results": results,
}
json.dump(out, open(OUT, "w"), indent=1)
print("SAVED:", OUT, flush=True)
