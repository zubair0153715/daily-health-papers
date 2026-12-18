"""HP-228: pipeline auto-pick found no PDB for RSV L (UniProt Q9IWW8) although
L-P cryo-EM structures exist (6PZK/6UEN). Corrected run: dock PC786 + named
comparators + top ChEMBL leads into PDB 6PZK centred on Tyr1631 (chain A),
the PC786/AZ-27 resistance-mutation residue (Coates et al. 2017). This is a
resistance-defined site, NOT a co-crystal ligand site - stated in the paper.
Same Vina protocol via dock.dock (box 22.5, exhaustiveness 8, 3 poses).
Receptor prep keeps ATOM only (P tetramer chains remain; HETATM stripped).
"""
import json, sys, urllib.request, urllib.parse
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams

params = FilterCatalogParams()
for c in (FilterCatalogParams.FilterCatalogs.PAINS_A,
          FilterCatalogParams.FilterCatalogs.PAINS_B,
          FilterCatalogParams.FilterCatalogs.PAINS_C):
    params.AddCatalog(c)
catalog = FilterCatalog(params)

pdb_path = D._pdb_path("6PZK")
# Inspect chains / Tyr1631
chains, tyr = {}, []
for line in open(pdb_path):
    if line.startswith("ATOM"):
        chains.setdefault(line[21], [10**9, -1])
        rn = int(line[22:26]); chains[line[21]][0] = min(chains[line[21]][0], rn)
        chains[line[21]][1] = max(chains[line[21]][1], rn)
        if line[17:20].strip() == "TYR" and rn == 1631:
            tyr.append((line[21], line[12:16].strip(),
                        float(line[30:38]), float(line[38:46]), float(line[46:54])))
print("chains:", chains)
print("TYR1631 atoms:", tyr)
chain_a = [t for t in tyr if t[0] == "A"]
assert chain_a, "Tyr1631 not found in chain A of 6PZK"
center = [round(sum(t[i] for t in chain_a) / len(chain_a), 2) for i in (2, 3, 4)]
print("centre (Tyr1631 chain A centroid):", center, flush=True)

def pubchem(name):
    q = urllib.parse.quote(name)
    url = (f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{q}"
           "/property/CanonicalSMILES,ConnectivitySMILES/JSON")
    with urllib.request.urlopen(url, timeout=60) as r:
        d = json.load(r)
    p = d["PropertyTable"]["Properties"][0]
    return p["CID"], p.get("CanonicalSMILES") or p.get("ConnectivitySMILES")

compounds = []
for name in ["PC786", "ribavirin", "lumicitabine"]:
    try:
        cid, smi = pubchem(name); compounds.append((name, cid, smi, "named comparator"))
    except Exception as e:
        print(name, "PUBCHEM FAIL", e, flush=True)
pipe = json.load(open("../hidden_files/dock-HP-228-2026-12-18.json"))
for lead in pipe["leads"][1:5]:
    compounds.append((lead["label"], None, lead["smiles"],
                      f"ChEMBL lead, recorded {lead.get('known_activity')}"))

results = []
for name, cid, smiles, note in compounds:
    mol = Chem.MolFromSmiles(smiles)
    pains = [e.GetDescription() for e in catalog.GetMatches(mol)] if mol else ["unparseable"]
    desc = {"mw": round(Descriptors.MolWt(mol), 2), "logp": round(Crippen.MolLogP(mol), 2),
            "hbd": Lipinski.NumHDonors(mol), "hba": Lipinski.NumHAcceptors(mol)} if mol else {}
    r = D.dock(smiles, "6PZK", center, box_size=22.5)
    print(name, cid, r, flush=True)
    results.append({"name": name, "pubchem_cid": cid, "smiles": smiles, "note": note,
                    "descriptors": desc, "pains": pains, "docking": r})

out = {"topic": "HP-228 RSV L correction",
       "fault": "Pipeline: UniProt Q9IWW8, ChEMBL CHEMBL6195764 (22 activities), "
                "but dock_leads returned no_pdb_found although RSV L-P cryo-EM "
                "structures exist (6PZK, 3.2 A, Gilman et al. Cell 2019).",
       "structure": {"pdb_id": "6PZK", "resolution_A": 3.2,
                     "protein": "RSV polymerase L + tetrameric phosphoprotein P",
                     "site": "Tyr1631 (chain A) centroid - PC786/AZ-27 resistance "
                             "mutation residue, NOT a co-crystal ligand site",
                     "centre": center, "chains": chains},
       "protocol": "AutoDock Vina 1.2.7 via dock.dock, box 22.5 A, exhaustiveness 8, "
                   "3 poses; receptor ATOM-only prep",
       "results": results}
json.dump(out, open("../hidden_files/dock-HP-228-2026-12-18-CORRECTED.json", "w"), indent=1)
print("SAVED corrected json")
