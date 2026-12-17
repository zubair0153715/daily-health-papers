"""HP-208 correction/audit: pipeline ChEMBL retrieval used CHEMBL2074
(maltase-glucoamylase, to verify live) and retrieved 0 ligands, although
human PLK1 (P53350) is CHEMBL3024. Corrected run docks verified PLK1
ATP-site inhibitors at the ATP site of human PLK1 kinase domain PDB 2YAC
(onvansertib/NMS-P937 complex, WT), centred on co-crystallised ligand 937
via dock._ligand_center. Compound identities fetched live from PubChem.
Rigosertib included ONLY as a labelled non-PLK1-specific/contested-mechanism
comparator; caffeine as weak control.
"""
import json, sys, urllib.request, urllib.parse, math
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams

NAMES = [
    ("volasertib", "reference; PLK1 IC50 0.87 nM, PLK2 5, PLK3 56 (Rudolph 2009); investigational, not approved"),
    ("onvansertib", "NMS-P937; PLK1 IC50 2 nM, >5000-fold vs PLK2/3; co-crystallised ligand in 2YAC (re-dock control)"),
    ("BI 2536", "PLK1 IC50 0.83 nM, PLK2 3.5, PLK3 9.0 (Steegmaier 2007); co-crystallised in 2RKU"),
    ("GSK461364", "PLK1 Ki(app) <0.5 nM, PLK2 860, PLK3 1000 (Gilmartin 2009)"),
    ("rigosertib", "LABELLED non-specific: contested mechanism, not a PLK1 ATP-site benchmark"),
    ("caffeine", "weak/non-PLK1 control"),
]

def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "health-papers-agent/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())

audit = {}
for tid in ["CHEMBL2074", "CHEMBL3024"]:
    try:
        d = get_json(f"https://www.ebi.ac.uk/chembl/api/data/target/{tid}.json")
        audit[tid] = {"pref_name": d.get("pref_name"), "organism": d.get("organism"),
                      "target_type": d.get("target_type"),
                      "components": [{"accession": c.get("accession"),
                                      "component_description": c.get("component_description")}
                                     for c in d.get("target_components", [])]}
    except Exception as e:
        audit[tid] = {"error": str(e)}
    print(tid, audit[tid], flush=True)

# PDB audit from deposited file
pdb_path = D._pdb_path("2YAC")
header = []
hets = {}
with open(pdb_path) as f:
    for line in f:
        if line.startswith(("HEADER","TITLE","COMPND","SOURCE","DBREF","SEQADV","HETNAM","REMARK   2")):
            header.append(line.rstrip())
        if line.startswith("HETATM"):
            res = line[17:20].strip(); chain = line[21]; seq = line[22:26].strip()
            try:
                xyz = (float(line[30:38]), float(line[38:46]), float(line[46:54]))
            except ValueError:
                continue
            hets.setdefault((res, chain, seq), []).append(xyz)
print("\n".join(header), flush=True)
centroids = {}
for k, pts in sorted(hets.items()):
    c = tuple(round(sum(p[i] for p in pts)/len(pts), 2) for i in range(3))
    centroids[str(k)] = {"n_atoms": len(pts), "centroid": c}
    print("HET", k, len(pts), c, flush=True)

center = D._ligand_center(pdb_path)
print("2YAC centre (dock._ligand_center):", center, flush=True)
for k, v in centroids.items():
    dist = round(math.dist(center, v["centroid"]), 2)
    v["distance_to_centre_A"] = dist
    print("DIST centre to", k, dist, flush=True)

params = FilterCatalogParams()
for cat in (FilterCatalogParams.FilterCatalogs.PAINS_A,
            FilterCatalogParams.FilterCatalogs.PAINS_B,
            FilterCatalogParams.FilterCatalogs.PAINS_C):
    params.AddCatalog(cat)
catalog = FilterCatalog(params)

results = []
for name, note in NAMES:
    q = urllib.parse.quote(name)
    url = (f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{q}"
           "/property/CanonicalSMILES,IsomericSMILES,MolecularFormula,MolecularWeight,InChIKey/JSON")
    props = get_json(url)["PropertyTable"]["Properties"][0]
    smiles = props.get("IsomericSMILES") or props.get("CanonicalSMILES") or props.get("ConnectivitySMILES")
    print(name, props, flush=True)
    mol = Chem.MolFromSmiles(smiles)
    pains = [e.GetDescription() for e in catalog.GetMatches(mol)] if mol else ["unparseable"]
    desc = {"mw": round(Descriptors.MolWt(mol), 2), "logp": round(Crippen.MolLogP(mol), 2),
            "hbd": Lipinski.NumHDonors(mol), "hba": Lipinski.NumHAcceptors(mol),
            "lipinski_violations": int(Descriptors.MolWt(mol) > 500) + int(Crippen.MolLogP(mol) > 5)
            + int(Lipinski.NumHDonors(mol) > 5) + int(Lipinski.NumHAcceptors(mol) > 10)}
    r = D.dock(smiles, "2YAC", center, box_size=22.5)
    print(name, r, flush=True)
    results.append({"name": name, "pubchem": props, "smiles_used": smiles,
                    "literature": note, "descriptors": desc, "pains": pains,
                    "docking_2YAC_ATP_site": r})
    with open("../hidden_files/dock-HP-208-2026-12-17-CORRECTED-partial.json", "w") as f:
        json.dump({"chembl_audit": audit, "centre": center, "results": results}, f, indent=1)

out = {"topic": "HP-208 PLK1 correction",
       "chembl_audit": audit,
       "structure": {"pdb_id": "2YAC", "resolution_A": 2.20,
                     "protein": "human PLK1 kinase domain (P53350), residues 36-345 per DBREF",
                     "site": "ATP site, co-crystallised onvansertib (937)",
                     "centre": [round(c, 2) for c in center],
                     "header_lines": header, "het_centroids": centroids},
       "protocol": "AutoDock Vina, box 22.5 A, exhaustiveness 8, 3 poses",
       "results": results}
with open("../hidden_files/dock-HP-208-2026-12-17-CORRECTED.json", "w") as f:
    json.dump(out, f, indent=1)
print("SAVED corrected json")
