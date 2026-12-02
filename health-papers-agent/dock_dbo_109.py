"""DBO benchmark for HP-109 (CTX-M-15).

AUDIT: ChEMBL has no usable inhibitor potency set for CTX-M-15.
CHEMBL1667694 (Beta-lactamase AH27 CTX-M-15) has 0 bioactivities with
pChEMBL >= 5 (24 activities total, none usable); CHEMBL6131 (generic
CTX-M) has 2 with pChEMBL >= 5 and its 117 total activities are mostly
Km/Kcat substrate kinetics and % inhibition, not inhibitor potencies.
The standard pipeline route is therefore a dead end for this topic —
no ligand set to rank. The honest paper is a diazabicyclooctane (DBO)
benchmark instead: dock the five clinical/preclinical DBO inhibitors
(avibactam, relebactam, nacubactam, zidebactam, durlobactam) on PDB
4HBU (CTX-M-15 in complex with avibactam, 1.1 A), grid centred on the
co-crystallised avibactam (NXL) via dock._ligand_center. SMILES are
fetched live from PubChem by name — never hand-written.

Central caveat, stated in the paper: avibactam inhibits CTX-M-15
COVALENTLY (Ser70 acylation, reversible recyclization). Rigid
non-covalent Vina docking cannot model the covalent bond, so the
avibactam re-dock is itself the negative control for the method.
"""
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from app.discovery import sources as S
from app.discovery import chem as C

BASE = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts"
OUT = BASE + "/hidden_files/dock-HP-109-2026-12-02.json"

DBOS = ["avibactam", "relebactam", "nacubactam", "zidebactam", "durlobactam"]

center = D._ligand_center(D._pdb_path("4HBU"))
print("CENTER 4HBU (co-crystallised avibactam NXL):", center, flush=True)

results = []
compounds = []
for name in DBOS:
    pc = S.pubchem_by_name(name)
    if not pc.get("ok") or not pc.get("data"):
        print("PUBCHEM MISS:", name, flush=True)
        continue
    smi = pc["data"]["smiles"]
    cid = pc["data"].get("cid")
    pa = C.pains(smi)
    compounds.append({"name": name, "cid": cid, "smiles": smi, "pains": pa})
    r = D.dock(smi, "4HBU", center, box_size=22.5)
    r["label"] = name
    r["cid"] = cid
    r["pains"] = pa
    results.append(r)
    print("DOCK:", name, "CID", cid, r.get("affinity_kcal_mol"), r.get("ok"), "PAINS:", pa, flush=True)

results.sort(key=lambda x: x.get("affinity_kcal_mol", 999))
out = {
    "ok": True,
    "manual_override": True,
    "audit": ("ChEMBL has no usable CTX-M-15 inhibitor potency set (CHEMBL1667694: 0 bioactivities "
              "pChEMBL>=5; CHEMBL6131: 2, rest are Km/Kcat/%-inhibition records). Standard pipeline "
              "route not run. DBO benchmark instead: five diazabicyclooctanes docked on 4HBU, "
              "SMILES fetched live from PubChem by name."),
    "target": {"query": "CTX-M-15 beta-lactamase", "chembl_target": "CHEMBL1667694 (0 usable bioactivities); CHEMBL6131 (2)"},
    "structure": "PDB 4HBU — CTX-M-15 in complex with avibactam (X-ray, 1.1 A)",
    "center": center,
    "box_size": 22.5,
    "compounds": compounds,
    "results": results,
    "topic": {"target": "CTX-M-15 beta-lactamase", "reference": "avibactam"},
    "disclaimer": ("Computational research only. Avibactam inhibits CTX-M-15 covalently; rigid "
                   "non-covalent docking cannot model the Ser70 acyl bond. Scores are triage "
                   "heuristics, not efficacy or safety proof. Wet-lab validation required. "
                   "Not medical advice."),
}
json.dump(out, open(OUT, "w"), indent=1)
print("SAVED:", OUT, flush=True)
