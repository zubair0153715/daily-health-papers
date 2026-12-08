"""Supplementary docking for HP-171 (PvDHFR): the LeadForge pipeline
retrieved no ChEMBL analogues (step 2: no_data), so the comparison set is
the published resistance story itself — pyrimethamine, its des-chloro
analogue Pyr20, cycloguanil and WR99210 — docked at the wild-type pocket
(PDB 2BL9, the pipeline's pick) and, for the resistance question, at the
SP21 double-mutant pocket (PDB 2BLA). Centres audited with the pipeline's
own _ligand_center routine. All provenance in the output JSON.
"""
import json, sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D  # noqa: E402
from rdkit import Chem  # noqa: E402
from rdkit.Chem import Descriptors, Lipinski  # noqa: E402
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams  # noqa: E402

WT_PDB = "2BL9"
WT_CENTER = [89.76, 12.9, 34.06]  # pipeline centre for 2BL9
MUT_PDB = "2BLA"  # SP21 double mutant (S58R + S117N) + pyrimethamine

COMPOUNDS = [
    {"label": "Pyrimethamine", "cid": 4993,
     "smiles": "CCC1=NC(N)=NC(N)=C1C1=CC=C(Cl)C=C1"},
    {"label": "Pyr20 (des-chloropyrimethamine)", "cid": 93114,
     "smiles": "CCC1=C(C(=NC(=N1)N)N)C2=CC=CC=C2"},
    {"label": "Cycloguanil", "cid": 9049,
     "smiles": "CC1(N=C(N=C(N1C2=CC=C(C=C2)Cl)N)N)C"},
    {"label": "WR99210", "cid": 121750,
     "smiles": "CC1(N=C(N=C(N1OCCCOC2=CC(=C(C=C2Cl)Cl)Cl)N)N)C"},
]

params = FilterCatalogParams()
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_A)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_B)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_C)
catalog = FilterCatalog(params)

def describe(smi):
    m = Chem.MolFromSmiles(smi)
    mw = Descriptors.MolWt(m)
    logp = Descriptors.MolLogP(m)
    hbd = Lipinski.NumHDonors(m)
    hba = Lipinski.NumHAcceptors(m)
    rot = Lipinski.NumRotatableBonds(m)
    viol = sum([mw > 500, logp > 5, hbd > 5, hba > 10])
    pains = [e.GetProp("Scope") for e in catalog.GetMatches(m)]
    return {"mw": round(mw, 2), "logp": round(logp, 2), "hbd": hbd,
            "hba": hba, "rotatable": rot, "lipinski_violations": viol,
            "pains": pains}

# mutant centre, audited the same way as the pipeline
mut_path = D._pdb_path(MUT_PDB)
mut_center = D._ligand_center(mut_path)
print("MUT_CENTER", MUT_PDB, mut_center, flush=True)

out = {"wt": {"pdb_id": WT_PDB, "center": WT_CENTER, "box_size": 22.5,
              "results": []},
       "mutant": {"pdb_id": MUT_PDB, "center": mut_center, "box_size": 22.5,
                  "results": []}}

# WT pocket: all four compounds
for c in COMPOUNDS:
    r = D.dock(c["smiles"], WT_PDB, WT_CENTER, box_size=22.5)
    r["label"] = c["label"]
    r["cid"] = c["cid"]
    r["descriptors"] = describe(c["smiles"])
    out["wt"]["results"].append(r)
    print("DOCK-WT", c["label"], r.get("affinity_kcal_mol"), r.get("ok"),
          flush=True)

# Mutant pocket: pyrimethamine and Pyr20 (the resistance question)
for c in COMPOUNDS[:2]:
    r = D.dock(c["smiles"], MUT_PDB, mut_center, box_size=22.5)
    r["label"] = c["label"]
    r["cid"] = c["cid"]
    r["descriptors"] = describe(c["smiles"])
    out["mutant"]["results"].append(r)
    print("DOCK-MUT", c["label"], r.get("affinity_kcal_mol"), r.get("ok"),
          flush=True)

json.dump(out, open("../hidden_files/dock-HP-171-supp-2026-12-08.json", "w"),
          indent=1)
print("SAVED ../hidden_files/dock-HP-171-supp-2026-12-08.json", flush=True)
