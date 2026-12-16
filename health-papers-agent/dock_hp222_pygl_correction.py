"""HP-222 correction: pipeline docked CP-91149 (indole-site inhibitor) at the
AMP site of 3DDS (anthranilimide 26B centroid) and retrieved 0 ChEMBL ligands
(chembl_targets=[]) although CHEMBL2568 exists for P06737.
Corrected run: dock verified indole-site series at the indole/new allosteric
site of human liver GPa 1EXV, centred on co-crystallised CP-403700 (700 A862)
via dock._ligand_center. SMILES/CIDs verified live from PubChem 2026-12-16.
"""
import json, sys
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams

COMPOUNDS = [
    # name, PubChem CID, isomeric SMILES (PubChem), literature note
    ("CP-91149", 9843900, "CN(C)C(=O)[C@H](O)[C@H](Cc1ccccc1)NC(=O)c1cc2cc(Cl)ccc2[nH]1",
     "HLGPa IC50 0.13 uM +7.5mM glucose (Martin 1998)"),
    ("CP-316819", 10273347, "CN(C(=O)[C@@H]([C@H](CC1=CC=CC=C1)NC(=O)C2=CC3=C(N2)C=CC(=C3)Cl)O)OC",
     "indole analogue, GP IC50 ~100 nM (Baker 2005)"),
    ("ingliforib", 6451325, "C1[C@H]([C@H](CN1C(=O)[C@@H]([C@H](CC2=CC=CC=C2)NC(=O)C3=CC4=C(N3)C=CC(=C4)Cl)O)O)O",
     "indole GP inhibitor, phase II reported; not approved"),
    ("CP-320626", 444746, "C1CN(CCC1O)C(=O)[C@H](CC2=CC=C(C=C2)F)NC(=O)C3=CC4=C(N3)C=CC(=C4)Cl",
     "HLGPa IC50 0.205 uM +glucose (Oikonomakos 2000)"),
    ("CP-403700", 445459, "C1C(CN1C(=O)[C@H](CC2=CC=CC=C2)NC(=O)C3=CC4=C(N3)C=CC(=C4)Cl)C(=O)O",
     "co-crystallised ligand in 1EXV (re-dock control)"),
    ("caffeine", 2519, "CN1C=NC2=C1C(=O)N(C(=O)N2C)C",
     "weak inhibitor-site ligand, HLGPa IC50 ~26 uM (Martin 1998)"),
]

params = FilterCatalogParams()
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_A)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_B)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_C)
catalog = FilterCatalog(params)

pdb_path = D._pdb_path("1EXV")
center = D._ligand_center(pdb_path)
print("1EXV centre (dock._ligand_center):", center, flush=True)

results = []
for name, cid, smiles, note in COMPOUNDS:
    mol = Chem.MolFromSmiles(smiles)
    pains = [e.GetDescription() for e in catalog.GetMatches(mol)] if mol else ["unparseable"]
    desc = {
        "mw": round(Descriptors.MolWt(mol), 2),
        "logp": round(Crippen.MolLogP(mol), 2),
        "hbd": Lipinski.NumHDonors(mol),
        "hba": Lipinski.NumHAcceptors(mol),
        "lipinski_violations": int(Descriptors.MolWt(mol) > 500) + int(Crippen.MolLogP(mol) > 5)
        + int(Lipinski.NumHDonors(mol) > 5) + int(Lipinski.NumHAcceptors(mol) > 10),
    }
    r = D.dock(smiles, "1EXV", center, box_size=22.5)
    print(name, r, flush=True)
    results.append({"name": name, "pubchem_cid": cid, "smiles": smiles,
                    "literature": note, "descriptors": desc, "pains": pains,
                    "docking_1EXV_indole_site": r})

out = {
    "topic": "HP-222 PYGL correction",
    "fault": "Pipeline: chembl_targets=[] (0 ligands) despite CHEMBL2568=P06737; "
             "auto-picked 3DDS AMP-site anthranilimide centroid for indole-site "
             "inhibitor CP-91149; CP-91149 scored -9.42 kcal/mol at the wrong site.",
    "structure": {"pdb_id": "1EXV", "resolution_A": 2.40,
                  "protein": "human liver glycogen phosphorylase a (PYGL, P06737)",
                  "site": "indole / new allosteric site (dimer interface)",
                  "centre": [round(c, 2) for c in center],
                  "centre_ligand": "700 (CP-403700) chain A residue 862, 30 atoms"},
    "protocol": "AutoDock Vina, box 22.5 A, exhaustiveness 8, 3 poses",
    "results": results,
}
with open("../hidden_files/dock-HP-222-2026-12-16-CORRECTED.json", "w") as f:
    json.dump(out, f, indent=1)
print("SAVED corrected json")
