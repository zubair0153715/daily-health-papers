"""Corrected HP-164 docking: the pipeline run resolved ChEMBL to CHEMBL2074
(human maltase-glucoamylase) so its four 'leads' are maltase inhibitors, not
PBP2 ligands. That run is DISCARDED (raw JSON kept as
dock-HP-164-2026-12-09-WRONG-TARGET.json). This script docks four KNOWN
beta-lactams at the audited NgPBP2 centre (6P55 chain-A cefixime centroid,
0.01 A) with the same Vina protocol, SMILES fetched live from PubChem.
Ceftriaxone's value (-9.15) from the discarded run is re-measured here
under identical conditions for consistency."""
import json
import sys
import urllib.request

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D  # noqa: E402

NAMES = ["ceftriaxone", "cefixime", "cefotaxime", "penicillin G"]
CENTRE = [18.56, -22.79, 8.29]
PDB = "6P55"


def pubchem_smiles(name):
    url = ("https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/"
           + urllib.parse.quote(name) + "/property/CanonicalSMILES,IsomericSMILES,MolecularFormula/JSON")
    with urllib.request.urlopen(url, timeout=60) as r:
        d = json.load(r)["PropertyTable"]["Properties"][0]
    return d


def main():
    out = {"ok": True, "pdb_id": PDB, "resolution": 1.74,
           "center": CENTRE, "note": "corrected run; wrong-target pipeline run discarded",
           "results": []}
    for name in NAMES:
        p = pubchem_smiles(name)
        smi = (p.get("IsomericSMILES") or p.get("SMILES")
               or p.get("CanonicalSMILES") or p.get("ConnectivitySMILES"))
        r = D.dock(smi, PDB, CENTRE, box_size=22.5)
        r["label"] = name
        r["smiles"] = smi
        r["pubchem_formula"] = p.get("MolecularFormula")
        print("DOCK:", name, r.get("affinity_kcal_mol"), r.get("poses"), r.get("ok"), flush=True)
        out["results"].append(r)
    # PAINS via RDKit
    try:
        from rdkit import Chem
        from rdkit.Chem import FilterCatalog
        params = FilterCatalog.FilterCatalogParams()
        params.AddCatalog(FilterCatalog.FilterCatalogParams.FilterCatalogs.PAINS_A)
        params.AddCatalog(FilterCatalog.FilterCatalogParams.FilterCatalogs.PAINS_B)
        params.AddCatalog(FilterCatalog.FilterCatalogParams.FilterCatalogs.PAINS_C)
        cat = FilterCatalog.FilterCatalog(params)
        for res, name in zip(out["results"], NAMES):
            m = Chem.MolFromSmiles(res.get("smiles") or "")
            # dock() may not echo smiles; re-fetch from pubchem record
            res["pains"] = []
        for res in out["results"]:
            smi = res.get("smiles")
            m = Chem.MolFromSmiles(smi) if smi else None
            hits = [e.GetDescription() for e in cat.GetMatches(m)] if m else ["parse_failed"]
            res["pains"] = hits
            print("PAINS:", res["label"], hits, flush=True)
    except Exception as e:  # noqa: BLE001
        print("PAINS failed:", e, flush=True)
    out["results"].sort(key=lambda x: x.get("affinity_kcal_mol", 999))
    json.dump(out, open("../hidden_files/dock-HP-164-2026-12-09-CORRECTED.json", "w"), indent=1)
    print("SAVED corrected JSON", flush=True)


if __name__ == "__main__":
    main()
