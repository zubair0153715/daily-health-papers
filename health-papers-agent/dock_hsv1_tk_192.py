"""HSV-1 thymidine kinase benchmark for HP-192.

AUDIT: single-assay benchmark. All seven ID50 values come from ONE table
in ONE paper: De Clercq 1982, Antimicrob Agents Chemother 21:661-663,
Table 1, Vero-cell column, HSV-1 strain KOS, 50% inhibitory dose
(ID50, ug/ml) against virus-induced cytopathogenicity:
  brivudin (BVDU) 0.1, cytarabine (AraC) 0.15, FIAC 0.2,
  idoxuridine (IDU) 0.7, acyclovir (ACV) 0.9, vidarabine (AraA) 70,
  BVaraU 200.
The paper's own text confirms the rank order BVDU > FIAC > ACV in most
cell lines including Vero. uM equivalents in the paper use the compounds'
molecular weights (BVDU 333.1, AraC 243.2, FIAC 371.1, IDU 354.1,
ACV 225.2, AraA 267.2, BVaraU 347.2).
Structure: PDB 1KI2 — HSV-1 thymidine kinase in complex with ganciclovir,
X-ray, 2.37 A (Champness et al. 1998, Proteins 32:350-361). Grid centred
on the co-crystallised ganciclovir via the audited _ligand_center.
SMILES fetched live from PubChem by name (with synonym fallbacks) — never
hand-written. Caveat, stated in the paper: these are TK substrates /
prodrugs, not TK inhibitors — acyclovir is explicitly "a relatively poor
substrate for thymidine kinase" (Champness et al.); cell ID50 conflates
TK phosphorylation with downstream DNA-polymerase inhibition, and AraC
(cytarabine) is phosphorylated mainly by cellular kinases, so the
benchmark tests whether TK active-site binding rank predicts antiviral
rank, not a direct inhibition mechanism. BVaraU is the paper's own
near-inactive control in Vero cells (ID50 200 ug/ml).
"""
import json
import sys
import time

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from app.discovery import sources as S
from app.discovery import chem as C

BASE = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts"
OUT = BASE + "/hidden_files/dock-HP-192-2026-12-04.json"

# (display name, [PubChem name synonyms], ID50 ug/ml, De Clercq 1982 Table 1 Vero)
INHIBITORS = [
    ("brivudin", ["brivudin", "BVDU"], 0.1),
    ("cytarabine", ["cytarabine", "AraC"], 0.15),
    ("FIAC", ["FIAC", "2'-fluoro-5-iodoaracytidine", "fluoroiodoaracytosine"], 0.2),
    ("idoxuridine", ["idoxuridine", "IDU"], 0.7),
    ("acyclovir", ["acyclovir"], 0.9),
    ("vidarabine", ["vidarabine", "AraA"], 70),
    ("BVaraU", ["BVaraU", "(E)-5-(2-bromovinyl)-1-beta-D-arabinofuranosyluracil"], 200),
]


def pubchem_retry(names, tries=3):
    for name in names:
        for i in range(tries):
            try:
                pc = S.pubchem_by_name(name)
                if pc.get("ok") and pc.get("data"):
                    return pc
            except Exception as e:
                print(f"PUBCHEM retry {i+1} {name}: {e}", flush=True)
            time.sleep(5)
    return {"ok": False}


pdb_path = D._pdb_path("1KI2")
center = D._ligand_center(pdb_path)
print("CENTER 1KI2 (co-crystallised ganciclovir):", center, flush=True)
assert center, "no ligand centre found in 1KI2"

results = []
compounds = []
for name, synonyms, id50_ugml in INHIBITORS:
    pc = pubchem_retry(synonyms)
    if not pc.get("ok") or not pc.get("data"):
        print("PUBCHEM MISS:", name, flush=True)
        continue
    smi = pc["data"]["smiles"]
    cid = pc["data"].get("cid")
    pa = C.pains(smi)
    compounds.append({"name": name, "cid": cid, "smiles": smi,
                      "id50_ug_ml": id50_ugml, "pains": pa})
    r = D.dock(smi, "1KI2", center, box_size=22.5)
    r["label"] = name
    r["cid"] = cid
    r["id50_ug_ml"] = id50_ugml
    r["pains"] = pa
    results.append(r)
    print("DOCK:", name, "CID", cid, "ID50", id50_ugml, "ug/ml ->",
          r.get("affinity_kcal_mol"), r.get("ok"), "PAINS:", pa, flush=True)

results.sort(key=lambda x: x.get("affinity_kcal_mol", 999))
out = {
    "ok": True,
    "manual_override": True,
    "audit": ("Single-assay benchmark: all seven ID50s from De Clercq 1982 "
              "AAC 21:661-663 Table 1, Vero column, HSV-1 KOS (brivudin 0.1, "
              "cytarabine 0.15, FIAC 0.2, idoxuridine 0.7, acyclovir 0.9, "
              "vidarabine 70, BVaraU 200 ug/ml). Docked on PDB 1KI2 (HSV-1 TK "
              "with ganciclovir, X-ray 2.37 A, Champness et al. 1998), grid on "
              "co-crystallised ganciclovir via _ligand_center. SMILES from "
              "PubChem by name. These are TK substrates/prodrugs, not TK "
              "inhibitors; cell ID50 conflates TK phosphorylation with "
              "downstream polymerase inhibition; AraC is phosphorylated mainly "
              "by cellular kinases. BVaraU is the paper's near-inactive Vero "
              "control."),
    "target": {"query": "Herpes simplex virus type 1 thymidine kinase",
               "uniprot": "P0DTH5"},
    "structure": "PDB 1KI2 — HSV-1 thymidine kinase with ganciclovir (X-ray, 2.37 A)",
    "center": center,
    "box_size": 22.5,
    "compounds": compounds,
    "results": results,
    "topic": {"target": "Herpes simplex virus type 1 thymidine kinase (TK)", "reference": "acyclovir"},
    "disclaimer": ("Computational research only. Scores are triage heuristics, "
                   "not efficacy or safety proof. Wet-lab validation required. "
                   "Not medical advice."),
}
json.dump(out, open(OUT, "w"), indent=1)
print("SAVED:", OUT, flush=True)
