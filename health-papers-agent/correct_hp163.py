"""Corrected HP-163 docking.

Pipeline audit failure: target resolved to Gibberella zeae CYP51A (I1RJR2),
ChEMBL target CHEMBL2074 = human maltase-glucoamylase, leads were
iminosugars/silicon compounds, docking skipped (no_pdb_found).
No experimental Aspergillus fumigatus CYP51A structure exists (homology
models only). Closest same-species structure: A. fumigatus CYP51B
(59% identity to CYP51A) in complex with voriconazole itself, PDB 4UYM.
Dock a named azole panel there. Centre via dock._ligand_center only;
centroid verified numerically as audit. NOTE: _prep_receptor keeps ATOM
records only, so the haem (HEM) and its Fe are absent from the receptor.
"""
import json, math, sys, urllib.parse, urllib.request
from collections import defaultdict
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D

NAMES = ["voriconazole", "itraconazole", "posaconazole", "isavuconazole",
         "fluconazole", "miconazole"]
PDB = "4UYM"

def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Lapis-health-papers/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)

def pubchem(name):
    url = ("https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/"
           + urllib.parse.quote(name) +
           "/property/CanonicalSMILES,IsomericSMILES,MolecularFormula,MolecularWeight/JSON")
    d = get_json(url)["PropertyTable"]["Properties"][0]
    smi = (d.get("IsomericSMILES") or d.get("SMILES") or d.get("CanonicalSMILES")
           or d.get("ConnectivitySMILES"))
    return smi, d.get("CID"), d.get("MolecularFormula"), d.get("MolecularWeight")

def main():
    pdb_path = D._pdb_path(PDB)
    centre = D._ligand_center(pdb_path)
    # audit: HETATM groups + header facts
    groups = defaultdict(list); header = []
    with open(pdb_path) as f:
        for line in f:
            if line.startswith(("TITLE", "COMPND", "SOURCE", "REMARK   2 RESOLUTION")):
                header.append(line.rstrip())
            if line.startswith("HETATM"):
                res = (line[17:20].strip(), line[21].strip(), line[22:26].strip())
                groups[res].append((float(line[30:38]), float(line[38:46]), float(line[46:54])))
    audit = {}
    for res, xs in groups.items():
        c = [sum(p[i] for p in xs)/len(xs) for i in range(3)]
        audit[str(res)] = {"atoms": len(xs), "centroid": [round(v,3) for v in c],
                           "dist_to_centre": round(math.dist(c, centre), 4)}
    print("CENTRE", centre); print("HETATM AUDIT", json.dumps(audit, indent=1))
    print("\n".join(header[:25]))
    out = {"ok": True, "pdb_id": PDB, "center": [round(c,3) for c in centre],
           "hetatm_audit": audit, "header": header,
           "note": ("corrected run; pipeline resolved Gibberella zeae CYP51A + human "
                    "maltase-glucoamylase CHEMBL2074, docking skipped. No A. fumigatus "
                    "CYP51A experimental structure; docked at same-species paralogue "
                    "CYP51B voriconazole complex 4UYM. Receptor prep strips HEM/haem Fe."),
           "results": []}
    from rdkit import Chem
    from rdkit.Chem import Descriptors, Crippen, Lipinski, FilterCatalog
    params = FilterCatalog.FilterCatalogParams()
    for c in ("PAINS_A","PAINS_B","PAINS_C"):
        params.AddCatalog(getattr(FilterCatalog.FilterCatalogParams.FilterCatalogs, c))
    cat = FilterCatalog.FilterCatalog(params)
    for name in NAMES:
        smi, cid, formula, mw = pubchem(name)
        r = D.dock(smi, PDB, centre, box_size=22.5)
        m = Chem.MolFromSmiles(smi)
        r.update({"label": name, "smiles": smi, "pubchem_cid": cid,
                  "pubchem_formula": formula, "pubchem_mw": mw,
                  "mw": round(Descriptors.MolWt(m),2), "logp": round(Crippen.MolLogP(m),2),
                  "hbd": Lipinski.NumHDonors(m), "hba": Lipinski.NumHAcceptors(m),
                  "rotatable": Lipinski.NumRotatableBonds(m),
                  "lipinski_violations": sum([Descriptors.MolWt(m)>500, Crippen.MolLogP(m)>5,
                                              Lipinski.NumHDonors(m)>5, Lipinski.NumHAcceptors(m)>10]),
                  "pains": [e.GetDescription() for e in cat.GetMatches(m)]})
        print("DOCK:", name, cid, formula, r.get("affinity_kcal_mol"), r.get("poses"),
              r.get("ok"), r.get("error",""), "PAINS", r["pains"], flush=True)
        out["results"].append(r)
    out["results"].sort(key=lambda x: x.get("affinity_kcal_mol", 999))
    json.dump(out, open("../hidden_files/dock-HP-163-2026-12-13-CORRECTED.json","w"), indent=1)
    print("SAVED corrected JSON")

if __name__ == "__main__":
    main()
