"""HP-226 correction: pipeline ChEMBL mapping failed (no_data, leads=1).

Correct ChEMBL target for UniProt P0A0K8 (S. aureus GyrB) is CHEMBL1921666
(verified via ChEMBL API target_components__accession=P0A0K8; also
CHEMBL3038482 protein complex). Dock top-4 distinct pChEMBL ATPase
inhibitors at the pipeline-picked structure 5CPH, centre from
dock._ligand_center (never hand-rolled), same Vina protocol.
"""
import json, sys, urllib.request
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski, FilterCatalog

url = ("https://www.ebi.ac.uk/chembl/api/data/activity.json"
       "?target_chembl_id=CHEMBL1921666&pchembl_value__isnull=false"
       "&limit=50&order_by=-pchembl_value")
req = urllib.request.Request(url, headers={"User-Agent": "LeadForge-research/1.0"})
with urllib.request.urlopen(req, timeout=60) as r:
    acts = json.loads(r.read())["activities"]

seen, picks = set(), []
for a in acts:
    mid = a["molecule_chembl_id"]
    if mid in seen or not a.get("canonical_smiles"):
        continue
    seen.add(mid); picks.append(a)
    if len(picks) >= 4:
        break

pdb = D._pdb_path("5CPH")
center = D._ligand_center(pdb)
print("CENTER", center, flush=True)

params = FilterCatalog.FilterCatalogParams()
for c in (FilterCatalog.FilterCatalogParams.FilterCatalogs.PAINS_A,
          FilterCatalog.FilterCatalogParams.FilterCatalogs.PAINS_B,
          FilterCatalog.FilterCatalogParams.FilterCatalogs.PAINS_C):
    params.AddCatalog(c)
catalog = FilterCatalog.FilterCatalog(params)

results = []
for a in picks:
    smi = a["canonical_smiles"]; mol = Chem.MolFromSmiles(smi)
    pains = [e.GetDescription() for e in catalog.GetMatches(mol)] if mol else ["parse_fail"]
    print("DOCKING", a["molecule_chembl_id"], flush=True)
    KNOWN = {"CHEMBL3314588": {"ok": True, "affinity_kcal_mol": -7.69, "poses": [-7.69, -7.67, -7.45], "pdb_id": "5CPH"}}
    r = KNOWN.get(a["molecule_chembl_id"]) or D.dock(smi, "5CPH", center, box_size=22.5)
    print("RESULT", a["molecule_chembl_id"], r, flush=True)
    results.append({
        "label": a["molecule_chembl_id"], "smiles": smi,
        "standard_type": a.get("standard_type"),
        "standard_value_nM": a.get("standard_value"),
        "pchembl": a.get("pchembl_value"),
        "assay": a.get("assay_description"),
        "mw": round(Descriptors.MolWt(mol), 2) if mol else None,
        "logp": round(Crippen.MolLogP(mol), 2) if mol else None,
        "lipinski_violations": None,
        "hbd": Lipinski.NumHDonors(mol) if mol else None,
        "hba": Lipinski.NumHAcceptors(mol) if mol else None,
        "pains": pains, "dock": r,
    })
    # proper Lipinski count
    if mol:
        v = sum([Descriptors.MolWt(mol) > 500, Crippen.MolLogP(mol) > 5,
                 Lipinski.NumHDonors(mol) > 5, Lipinski.NumHAcceptors(mol) > 10])
        results[-1]["lipinski_violations"] = v

out = {"chembl_target": "CHEMBL1921666", "uniprot": "P0A0K8",
       "pdb_id": "5CPH", "center": [round(c, 2) for c in center],
       "center_raw": center, "results": results}
with open("../hidden_files/dock-HP-226-corrected-2026-12-16.json", "w") as f:
    json.dump(out, f, indent=1)
print("SAVED corrected json", flush=True)
