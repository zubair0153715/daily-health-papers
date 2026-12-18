"""Dock named comparators (PubChem-verified SMILES) at a given PDB centre.
Usage: venv python dock_comparators_2026-12-18.py <PDB> <cx,cy,cz> <out.json> name1|name2|...
Same protocol as pipeline: D.dock (Vina 1.2.7, box 22.5, exhaustiveness 8, 3 poses).
"""
import json, sys, urllib.request, urllib.parse
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams

pdb, center_s, out = sys.argv[1], sys.argv[2], sys.argv[3]
names = sys.argv[4].split("|")
center = [float(x) for x in center_s.split(",")]

params = FilterCatalogParams()
for c in (FilterCatalogParams.FilterCatalogs.PAINS_A,
          FilterCatalogParams.FilterCatalogs.PAINS_B,
          FilterCatalogParams.FilterCatalogs.PAINS_C):
    params.AddCatalog(c)
catalog = FilterCatalog(params)

def pubchem(name):
    q = urllib.parse.quote(name)
    url = (f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{q}"
           "/property/CanonicalSMILES,ConnectivitySMILES/JSON")
    with urllib.request.urlopen(url, timeout=60) as r:
        d = json.load(r)
    p = d["PropertyTable"]["Properties"][0]
    return p["CID"], p.get("CanonicalSMILES") or p.get("ConnectivitySMILES")

results = []
for name in names:
    try:
        cid, smiles = pubchem(name)
    except Exception as e:
        print(name, "PUBCHEM FAIL", e, flush=True)
        results.append({"name": name, "error": f"pubchem: {e}"}); continue
    mol = Chem.MolFromSmiles(smiles)
    pains = [e.GetDescription() for e in catalog.GetMatches(mol)] if mol else ["unparseable"]
    desc = {"mw": round(Descriptors.MolWt(mol), 2), "logp": round(Crippen.MolLogP(mol), 2),
            "hbd": Lipinski.NumHDonors(mol), "hba": Lipinski.NumHAcceptors(mol)} if mol else {}
    r = D.dock(smiles, pdb, center, box_size=22.5)
    print(name, cid, r, flush=True)
    results.append({"name": name, "pubchem_cid": cid, "smiles": smiles,
                    "descriptors": desc, "pains": pains, "docking": r})

json.dump({"pdb_id": pdb, "center": center,
           "protocol": "AutoDock Vina 1.2.7 via dock.dock, box 22.5 A, exhaustiveness 8, 3 poses; receptor ATOM-only prep (HETATM stripped)",
           "results": results}, open(out, "w"), indent=1)
print("SAVED", out)
