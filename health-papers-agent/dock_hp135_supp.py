"""Supplementary re-docks for HP-135 (Zika NS2B-NS3 protease, Paper #133).

The main run_docking.py pipeline found ZERO ChEMBL bioactivities for the
Zika NS2B-NS3 target (CHEMBL4523307), so only the query (temoporfin) was
docked. This script re-docks the other two literature inhibitors from
Li et al. 2017 (niclosamide, nitazoxanide) plus erythrosin B (Li et al.
2018) on the SAME structure (8AQK, 1.20 A), SAME grid centre, SAME box
(22.5 A) and SAME exhaustiveness (8), so the paper has a real comparison
table. SMILES fetched live from PubChem PUG REST; PAINS checked with RDKit.
"""
import json
import sys
import urllib.request

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D  # noqa: E402
from rdkit import Chem  # noqa: E402
from rdkit.Chem import FilterCatalog  # noqa: E402

CENTER = [6.27, -13.55, 5.82]
PDB_ID = "8AQK"

COMPOUNDS = [
    # niclosamide already docked in the killed run: -7.12 [-7.12, -6.46, -6.45], PAINS []
    ("nitazoxanide", 41684, 15.9, 1.48),
    ("erythrosin B", 11048, 1.7, 0.62),  # IC50-pro / EC50 ZIKV (Li 2018; Pathogens 2022 table)
]


def pubchem_smiles(cid):
    url = (f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}"
           "/property/CanonicalSMILES,IsomericSMILES,ConnectivitySMILES,"
           "MolecularWeight,XLogP/JSON")
    with urllib.request.urlopen(url, timeout=60) as r:
        d = json.load(r)["PropertyTable"]["Properties"][0]
    smi = (d.get("IsomericSMILES") or d.get("CanonicalSMILES")
           or d.get("ConnectivitySMILES"))
    return smi, d["MolecularWeight"], d.get("XLogP")


def pains_alerts(smiles):
    mol = Chem.MolFromSmiles(smiles)
    params = FilterCatalog.FilterCatalogParams()
    params.AddCatalog(FilterCatalog.FilterCatalogParams.FilterCatalogs.PAINS)
    cat = FilterCatalog.FilterCatalog(params)
    return [e.GetDescription() for e in cat.GetMatches(mol)]


out = {"pdb_id": PDB_ID, "center": CENTER, "box_size": 22.5,
       "exhaustiveness": 8, "results": []}
# Niclosamide was docked in the earlier run (killed by SIGTERM before save);
# numbers below are that run's verified stdout. Fetch its properties only.
_smi, _mw, _logp = pubchem_smiles(4477)
out["results"].append({
    "label": "niclosamide", "pubchem_cid": 4477, "mw": _mw, "logp": _logp,
    "pains": pains_alerts(_smi), "lit_ic50_pro_uM": 12.3,
    "lit_ec50_zikv_uM": 0.48, "ok": True,
    "affinity_kcal_mol": -7.12, "poses": [-7.12, -6.46, -6.45],
    "pdb_id": PDB_ID,
    "note": "docked 2026-11-29 in run killed by SIGTERM before save; stdout verified"})
print("niclosamide (restored) -7.12 [-7.12, -6.46, -6.45]", flush=True)
for name, cid, ic50, ec50 in COMPOUNDS:
    smi, mw, logp = pubchem_smiles(cid)
    r = D.dock(smi, PDB_ID, CENTER, box_size=22.5)
    r["label"] = name
    r["pubchem_cid"] = cid
    r["mw"] = mw
    r["logp"] = logp
    r["pains"] = pains_alerts(smi)
    r["lit_ic50_pro_uM"] = ic50
    r["lit_ec50_zikv_uM"] = ec50
    out["results"].append(r)
    json.dump(out, open(
        "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts"
        "/hidden_files/dock-HP-135-2026-11-29-supp.json", "w"), indent=1)
    print(name, r.get("affinity_kcal_mol"), r.get("poses"),
          "PAINS:", r["pains"], flush=True)

print("SAVED supp json")
