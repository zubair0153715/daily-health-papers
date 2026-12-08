"""Supplementary docking for HP-170 (plasmepsin II): the LeadForge pipeline
retrieved no ChEMBL analogues (step 2: no_data), so the comparison set is
built the way the ACLY paper did it — PubChem fastsimilarity_2d (>=80%)
around KNI-10006 (CID 9895503) — and docked at the same 5YIC centre with
the identical Vina protocol. All provenance recorded in the output JSON.
"""
import json, sys, urllib.request, urllib.parse

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D  # noqa: E402
from rdkit import Chem  # noqa: E402
from rdkit.Chem import Descriptors, Lipinski  # noqa: E402
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams  # noqa: E402

CENTER = [-24.32, 17.25, -10.99]
PDB = "5YIC"
QUERY_CID = 9895503
CIDS = [5481481, 456040, 5488192, 6326379, 6326380, 6326385, 5743201, 5743203,
        5743204, 5743205, 5743206, 5743208, 5743210, 5743211, 6326378, 6326381,
        9872768, 16075548, 16075549]

def get_json(url):
    return json.load(urllib.request.urlopen(url, timeout=60))

# 1. fetch properties (accept CanonicalSMILES or ConnectivitySMILES)
props = {}
for cid in CIDS:
    u = (f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/"
         f"property/Title,IsomericSMILES,CanonicalSMILES,MolecularFormula/JSON")
    j = get_json(u)
    p = j["PropertyTable"]["Properties"][0]
    smi = p.get("IsomericSMILES") or p.get("CanonicalSMILES") or p.get("ConnectivitySMILES")
    props[cid] = {"title": p.get("Title"), "smiles": smi,
                  "formula": p.get("MolecularFormula")}
    print("FETCH", cid, props[cid]["title"], flush=True)

# 2. RDKit descriptors + PAINS
params = FilterCatalogParams()
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_A)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_B)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_C)
catalog = FilterCatalog(params)

def describe(smi):
    m = Chem.MolFromSmiles(smi)
    if m is None:
        return None
    mw = Descriptors.MolWt(m)
    logp = Descriptors.MolLogP(m)
    hbd = Lipinski.NumHDonors(m)
    hba = Lipinski.NumHAcceptors(m)
    rot = Lipinski.NumRotatableBonds(m)
    viol = sum([mw > 500, logp > 5, hbd > 5, hba > 10])
    pains = [e.GetProp("Scope") for e in catalog.GetMatches(m)]
    return {"mw": round(mw, 2), "logp": round(logp, 2), "hbd": hbd, "hba": hba,
            "rotatable": rot, "lipinski_violations": viol, "pains": pains,
            "fp": Chem.RDKFingerprint(m)}

qmol = Chem.MolFromSmiles(
    "CC1=C(C(=CC=C1)C)OCC(=O)NC(CC2=CC=CC=C2)C(C(=O)N3CSC(C3C(=O)NC4C(CC5=CC=CC=C45)O)(C)C)O")
from rdkit import DataStructs
qfp = Chem.RDKFingerprint(qmol)

cands = []
for cid, p in props.items():
    d = describe(p["smiles"])
    if d is None:
        print("SKIP bad smiles", cid, flush=True)
        continue
    sim = DataStructs.FingerprintSimilarity(qfp, d["fp"])
    p.update(d)
    p["similarity_to_kni10006"] = round(sim, 3)
    del p["fp"]
    cands.append((cid, p))
    print("DESC", cid, p["title"], "sim", p["similarity_to_kni10006"],
          "MW", p["mw"], "logP", p["logp"], "viol", p["lipinski_violations"],
          "PAINS", p["pains"], flush=True)

# 3. pick 4: highest similarity first, but require pairwise Tanimoto < 0.85
#    for diversity (skip near-duplicates of an already-picked one)
cands.sort(key=lambda x: -x[1]["similarity_to_kni10006"])
picked = []
fps = {}
for cid, p in cands:
    m = Chem.MolFromSmiles(p["smiles"])
    fp = Chem.RDKFingerprint(m)
    if all(DataStructs.FingerprintSimilarity(fp, f2) < 0.85 for f2 in fps.values()):
        picked.append((cid, p))
        fps[cid] = fp
    if len(picked) == 4:
        break
print("PICKED:", [c for c, _ in picked], flush=True)

# 4. dock each at the same centre/protocol as the QUERY run
results = []
for cid, p in picked:
    r = D.dock(p["smiles"], PDB, CENTER, box_size=22.5)
    r["label"] = f"CID-{cid}"
    r["cid"] = cid
    r["title"] = p["title"]
    r["similarity_to_kni10006"] = p["similarity_to_kni10006"]
    r["descriptors"] = {k: p[k] for k in
                        ("mw", "logp", "hbd", "hba", "rotatable",
                         "lipinski_violations", "pains", "formula")}
    results.append(r)
    print("DOCK", cid, r.get("affinity_kcal_mol"), r.get("ok"), flush=True)

out = {"pdb_id": PDB, "center": CENTER, "box_size": 22.5,
       "query": {"label": "KNI-10006", "cid": QUERY_CID,
                 "affinity_kcal_mol": -9.12, "poses": [-9.12, -8.94, -8.89]},
       "analogues": results,
       "candidates_screened": cands}
json.dump(out, open("../hidden_files/dock-HP-170-supp-2026-12-08.json", "w"), indent=1)
print("SAVED ../hidden_files/dock-HP-170-supp-2026-12-08.json", flush=True)
