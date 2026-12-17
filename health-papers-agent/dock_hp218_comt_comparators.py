"""HP-218 COMT comparator docking.

Pipeline audit (2026-12-17): UniProt P21964 Homo sapiens correct; ChEMBL
CHEMBL2074 known-ligand retrieval returned 0 (no_data) so only lead was the
query opicapone itself. Pipeline auto-picked PDB 3BWY (1.30 A, human soluble
COMT 108M variant, DBREF A2-215 -> Q6ICE6 52-265, i.e. S-COMT not MB-COMT)
and centred on DNC (3,5-dinitrocatechol, A302, 14 atoms) centroid
(-3.77,-12.17,-17.95) -- the catechol site, correct. SAM (A301, 27 atoms,
centroid 8.8 A away) was excluded by dock._CENTRE_EXCLUDE; Mg (A300, 4.3 A
away) and MPD buffer (8 atoms) were not picked.
CAVEAT: dock._prep_receptor keeps protein ATOM records only, so SAM and
Mg2+ are ABSENT from the receptor used for docking. Nitrocatechol binding
in vivo chelates Mg2+ next to SAM; scores here lack that chemistry.
This script docks opicapone + 5 verified comparators at the same centre,
same protocol (Vina, box 22.5 A, exhaustiveness 8, 3 poses), PAINS RDKit.
SMILES/CIDs verified live from PubChem 2026-12-17.
"""
import json, sys
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams

COMPOUNDS = [
    ("opicapone", 135565903,
     "CC1=C(C(=[N+](C(=C1Cl)C)[O-])Cl)C2=NOC(=N2)C3=CC(=C(C(=C3)O)O)[N+](=O)[O-]",
     "reference; FDA-approved 2020 adjunct to levodopa/carbidopa, peripheral"),
    ("entacapone", 5281081,
     "CCN(CC)C(=O)C(=CC1=CC(=C(C(=C1)O)O)[N+](=O)[O-])C#N",
     "approved peripheral COMT inhibitor; human liver IC50 151 nM (1998)"),
    ("tolcapone", 4659569,
     "CC1=CC=C(C=C1)C(=O)C2=CC(=C(C(=C2)O)O)[N+](=O)[O-]",
     "approved central+peripheral; hepatotoxicity, restricted; liver IC50 773 nM (1998)"),
    ("nebicapone", 9838389,
     "C1=CC=C(C=C1)CC(=O)C2=CC(=C(C(=C2)O)O)[N+](=O)[O-]",
     "investigational, never marketed; transaminase elevations in trial"),
    ("3,5-dinitrocatechol", 3870203,
     "C1=C(C=C(C(=C1[N+](=O)[O-])O)O)[N+](=O)[O-]",
     "co-crystallised ligand DNC in 3BWY (re-dock control), substrate analogue"),
    ("levodopa", 6047,
     "C1=CC(=C(C=C1C[C@@H](C(=O)O)N)O)O",
     "substrate control (isomeric SMILES from PubChem)"),
]

params = FilterCatalogParams()
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_A)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_B)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_C)
catalog = FilterCatalog(params)

pdb_path = D._pdb_path("3BWY")
center = D._ligand_center(pdb_path)
print("3BWY centre (dock._ligand_center):", center, flush=True)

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
    r = D.dock(smiles, "3BWY", center, box_size=22.5)
    print(name, r, "PAINS:", pains, flush=True)
    results.append({"name": name, "pubchem_cid": cid, "smiles": smiles,
                    "literature": note, "descriptors": desc, "pains": pains,
                    "docking_3BWY_catechol_site": r})

out = {
    "topic": "HP-218 COMT comparators",
    "pipeline_fault": "ChEMBL CHEMBL2074 known-ligand retrieval returned 0 "
                      "(no_data); only lead was query opicapone itself. "
                      "Centre/structure audit PASSED (see script docstring).",
    "structure": {"pdb_id": "3BWY", "resolution_A": 1.30,
                  "protein": "human soluble COMT (S-COMT) 108M variant, "
                             "chain A residues 2-215, DBREF Q6ICE6 52-265; "
                             "NOT membrane-bound COMT",
                  "site": "catechol site",
                  "centre": [round(c, 2) for c in center],
                  "centre_ligand": "DNC (3,5-dinitrocatechol) chain A residue 302, 14 atoms",
                  "sam_centroid_distance_A": 8.8,
                  "mg_distance_A": 4.3,
                  "receptor_caveat": "SAM and Mg2+ stripped by receptor prep; absent in docking"},
    "protocol": "AutoDock Vina, box 22.5 A, exhaustiveness 8, 3 poses",
    "results": results,
}
with open("../hidden_files/dock-HP-218-2026-12-17-COMPARATORS.json", "w") as f:
    json.dump(out, f, indent=1)
print("SAVED comparators json")
