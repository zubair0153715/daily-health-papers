"""Corrected HP-201 docking: the pipeline run resolved the target to CALCA
(the CGRP peptide precursor, P08149/P06881) so docking was skipped
('no_pdb_found') — the receptor is CALCRL/RAMP1, not the peptide. The
retrieved ChEMBL ligands ARE genuine gepants, but the paper needs a real
receptor structure. This script docks five NAMED gepants at the audited
telcagepant site of the CLR/RAMP1 ectodomain structure 3N7R (2.90 A;
chain-B N7R centroid), SMILES from PubChem (live), Ki values from ChEMBL
activities vs CHEMBL5293 (live)."""
import json
import sys
import urllib.parse
import urllib.request

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D  # noqa: E402

NAMES = ["rimegepant", "atogepant", "ubrogepant", "telcagepant", "olcegepant"]
CENTRE = [29.19, 6.17, 88.20]
PDB = "3N7R"


def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Lapis-health-papers/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def pubchem_smiles(name):
    url = ("https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/"
           + urllib.parse.quote(name) + "/property/CanonicalSMILES,IsomericSMILES,MolecularFormula/JSON")
    d = get_json(url)["PropertyTable"]["Properties"][0]
    return (d.get("IsomericSMILES") or d.get("SMILES")
            or d.get("CanonicalSMILES") or d.get("ConnectivitySMILES")), d.get("MolecularFormula")


def chembl_ki(name):
    """Best-effort Ki lookup: molecule by name, then activities vs CHEMBL5293."""
    try:
        m = get_json("https://www.ebi.ac.uk/chembl/api/data/molecule.json?q="
                     + urllib.parse.quote(name) + "&limit=5")
        mols = m.get("molecules", [])
        if not mols:
            return None
        cid = mols[0]["molecule_chembl_id"]
        a = get_json("https://www.ebi.ac.uk/chembl/api/data/activity.json?molecule_chembl_id="
                     + cid + "&target_chembl_id=CHEMBL5293&standard_type=Ki&limit=20")
        vals = []
        for act in a.get("activities", []):
            v = act.get("standard_value")
            u = (act.get("standard_units") or "").lower()
            if v is None:
                continue
            v = float(v)
            if u == "nm":
                vals.append(v)
            elif u == "um":
                vals.append(v * 1000.0)
            elif u == "pm":
                vals.append(v / 1000.0)
        if not vals:
            return {"chembl_id": cid, "ki_nM": None, "n": 0}
        vals.sort()
        return {"chembl_id": cid, "ki_nM": vals[len(vals) // 2], "min_nM": vals[0],
                "max_nM": vals[-1], "n": len(vals)}
    except Exception as e:  # noqa: BLE001
        return {"error": str(e)[:120]}


def main():
    out = {"ok": True, "pdb_id": PDB, "resolution": 2.90,
           "center": CENTRE,
           "note": ("corrected run; pipeline run resolved target to CALCA peptide "
                    "and skipped docking (no_pdb_found)"),
           "results": []}
    for name in NAMES:
        smi, formula = pubchem_smiles(name)
        ki = chembl_ki(name)
        r = D.dock(smi, PDB, CENTRE, box_size=22.5)
        r["label"] = name
        r["smiles"] = smi
        r["pubchem_formula"] = formula
        r["chembl_ki"] = ki
        print("DOCK:", name, r.get("affinity_kcal_mol"), r.get("poses"), r.get("ok"),
              "| Ki:", ki, flush=True)
        out["results"].append(r)
    try:
        from rdkit import Chem
        from rdkit.Chem import FilterCatalog
        params = FilterCatalog.FilterCatalogParams()
        params.AddCatalog(FilterCatalog.FilterCatalogParams.FilterCatalogs.PAINS_A)
        params.AddCatalog(FilterCatalog.FilterCatalogParams.FilterCatalogs.PAINS_B)
        params.AddCatalog(FilterCatalog.FilterCatalogParams.FilterCatalogs.PAINS_C)
        cat = FilterCatalog.FilterCatalog(params)
        for res in out["results"]:
            m = Chem.MolFromSmiles(res.get("smiles")) if res.get("smiles") else None
            res["pains"] = ([e.GetDescription() for e in cat.GetMatches(m)]
                            if m else ["parse_failed"])
            print("PAINS:", res["label"], res["pains"], flush=True)
    except Exception as e:  # noqa: BLE001
        print("PAINS failed:", e, flush=True)
    out["results"].sort(key=lambda x: x.get("affinity_kcal_mol", 999))
    json.dump(out, open("../hidden_files/dock-HP-201-2026-12-09-CORRECTED.json", "w"), indent=1)
    print("SAVED corrected JSON", flush=True)


if __name__ == "__main__":
    main()
