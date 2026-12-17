"""HP-227 correction: pipeline identified UniProt P20083 (E. coli ParE, K12)
but retrieved 0 ChEMBL ligands and SKIPPED docking (pdb_id None), although
PDB 1S14 is the E. coli topoisomerase IV ParE 24 kDa ATPase-domain fragment
co-crystallised with novobiocin itself (Bellon et al. 2004).
Corrected run: dock novobiocin (reference + co-crystallised ligand re-dock)
and verified comparators at the 1S14 ATP site, centred on chain-A NOV
A1300 via dock._ligand_center. SMILES/CIDs verified live from PubChem
2026-12-17. Ciprofloxacin is a ParC/GyrA cleavage-complex control, NOT an
ATP-site inhibitor, and is labelled as such. Caffeine is a weak/non-ParE
control.
"""
import json, sys
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams

COMPOUNDS = [
    ("novobiocin", 54675769,
     "CC1=C(C=CC2=C1OC(=O)C(=C2O)NC(=O)C3=CC(=C(C=C3)O)CC=C(C)C)O[C@H]4[C@@H]([C@@H]([C@H](C(O4)(C)C)OC)OC(=O)N)O",
     "reference; withdrawn aminocoumarin; co-crystallised ligand in 1S14 (re-dock control); weak vs topo IV (Flatman 2006)"),
    ("clorobiocin", 54706138,
     "CC1=CC=C(N1)C(=O)O[C@H]2[C@H]([C@@H](OC([C@@H]2OC)(C)C)OC3=C(C4=C(C=C3)C(=C(C(=O)O4)NC(=O)C5=CC(=C(C=C5)O)CC=C(C)C)O)Cl)O",
     "aminocoumarin; ~70x novobiocin vs E. coli topo IV decatenation, ~10x vs gyrase (Flatman 2006); never clinically tested"),
    ("coumermycin A1", 54675768,
     "CC1=CC=C(N1)C(=O)O[C@H]2[C@H]([C@@H](OC([C@@H]2OC)(C)C)OC3=C(C4=C(C=C3)C(=C(C(=O)O4)NC(=O)C5=CNC(=C5C)C(=O)NC6=C(C7=C(C(=C(C=C7)O[C@H]8[C@@H]([C@@H]([C@H](C(O8)(C)C)OC)OC(=O)C9=CC=C(N9)C)O)C)OC6=O)O)O)C)O",
     "dimeric aminocoumarin (MW 1110); potent gyrase/topo IV ATPase inhibitor class; box-size caveat"),
    ("ciprofloxacin", 2764,
     "C1CC1N2C=C(C(=O)C3=CC(=C(C=C32)N4CCNCC4)F)C(=O)O",
     "CONTROL, wrong site by design: fluoroquinolone traps ParC/GyrA-DNA cleavage complex; gyrase is major target in E. coli, topo IV secondary (Chen 1996; Khodursky 1995); NOT an ATP-site inhibitor"),
    ("caffeine", 2519,
     "CN1C=NC2=C1C(=O)N(C(=O)N2C)C",
     "weak/non-ParE control; no known ParE ATPase activity"),
    ("coumarin", 323,
     "C1=CC=C2C(=C1)C=CC(=O)O2",
     "weak fragment control; bare coumarin core without aminocoumarin substituents"),
]

params = FilterCatalogParams()
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_A)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_B)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_C)
catalog = FilterCatalog(params)

pdb_path = D._pdb_path("1S14")
center = D._ligand_center(pdb_path)
print("1S14 centre (dock._ligand_center):", center, flush=True)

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
    r = D.dock(smiles, "1S14", center, box_size=22.5)
    print(name, r, flush=True)
    results.append({"name": name, "pubchem_cid": cid, "smiles": smiles,
                    "literature": note, "descriptors": desc, "pains": pains,
                    "docking_1S14_ATP_site": r})

out = {
    "topic": "HP-227 E. coli ParE correction",
    "fault": "Pipeline: UniProt P20083 correct (E. coli K12 ParE) but 0 ChEMBL "
             "ligands retrieved and docking SKIPPED (pdb_id None), although "
             "1S14 (E. coli ParE 24kDa + novobiocin) and 1S16 (ParE 43kDa + "
             "ADPNP) exist. No surrogate was used in correction.",
    "structure": {"pdb_id": "1S14", "resolution_A_deposited": 2.00,
                  "protein": "Escherichia coli topoisomerase IV ParE 24 kDa "
                             "N-terminal ATPase fragment, UniProt P20083 "
                             "residues 1-217 (DBREF A1001-1217/B2001-2217), "
                             "engineered deletion UniProt 93-115",
                  "site": "ATP-binding site",
                  "centre": [round(c, 3) for c in center],
                  "centre_ligand": "NOV (novobiocin) chain A residue 1300, 44 atoms"},
    "protocol": "AutoDock Vina, box 22.5 A, exhaustiveness 8, 3 poses",
    "results": results,
}
with open("../hidden_files/dock-HP-227-2026-12-17-CORRECTED.json", "w") as f:
    json.dump(out, f, indent=1)
print("SAVED corrected json")
