"""HP-223 correction/supplement: pipeline identified UniProt O76083 (human
PDE9A) correctly but queried ChEMBL target CHEMBL2074 (maltase-glucoamylase,
O43451 -- wrong target) and retrieved 0 ligands, so only the query compound
was ranked/docked. Corrected comparator run: dock PF-04447943 + verified
literature PDE9 inhibitors/controls at the catalytic site of human PDE9A
PDB 4Y86 (racemic C33 complex, 2.01 A; same structure/centre the
pipeline auto-picked), centred on co-crystallised (S)-C33 (49D chain A 601,
25 atoms) via
dock._ligand_center. SMILES/CIDs verified live from PubChem 2026-12-17.
NOTE metal handling: dock._prep_receptor keeps ATOM records only, so the
catalytic Zn2+/Mg2+ ions (and waters) are stripped before Vina; scores are
therefore metal-free approximations of a metalloenzyme site.
"""
import json, sys
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams

COMPOUNDS = [
    ("PF-04447943", 135564558,
     "C[C@@H]1CN(C[C@H]1C2=NC3=C(C=NN3C4CCOCC4)C(=O)N2)CC5=NC=CC=N5",
     "query; human PDE9 Ki 2.8 nM (Hutson 2011); phase 2 AD negative (Schwam 2014)"),
    ("BAY 73-6691", 135541419,
     "C[C@H](CC1=NC2=C(C=NN2C3=CC=CC=C3Cl)C(=O)N1)C(F)(F)F",
     "co-crystallised in 3K3E as (R)-enantiomer; human PDE9 IC50 55 nM, (R) 22 nM / (S) 88 nM (Wunder 2005; Wang 2010)"),
    ("BI 409306", 135908617,
     "C1COCCC1N2C3=C(C=N2)C(=O)NC(=N3)CC4=CC=CC=N4",
     "human PDE9A IC50 65 nM; phase 2 prodromal/mild AD negative (Frolich 2019)"),
    ("PF-04449613", 135873861,
     "C[C@H](C1=NC2=C(C=NN2C3CCOCC3)C(=O)N1)N4CC(C4)OC5=CC=CC=C5",
     "PDE9A IC50 22 nM (vendor/secondary, Claffey 2012 series); research compound"),
    ("(S)-C33", 135567003,
     "C[C@@H](C1=CC=C(C=C1)Cl)NC2=NC3=C(C=NN3C4CCCC4)C(=O)N2",
     "co-crystallised ligand in 4Y86 (49D chain A); PDE9 IC50 11 nM (Huang 2015)"),
    ("sildenafil", 135398744,
     "CCCC1=NN(C2=C1N=C(NC2=O)C3=C(C=CC(=C3)S(=O)(=O)N4CCN(CC4)C)OCC)C",
     "approved PDE5 inhibitor, PDE5-selective control; PDE9 IC50 2.6-11 uM, >700-fold PDE5-selective (label; Wunder 2005)"),
    ("zaprinast", 135399235,
     "CCCOC1=CC=CC=C1C2=NC3=NNN=C3C(=O)N2",
     "weak nonselective cGMP-PDE control; PDE9 IC50 29-46 uM (Wunder 2005)"),
    ("IBMX", 3758,
     "CC(C)CN1C2=C(C(=O)N(C1=O)C)NC=N2",
     "nonselective PDE inhibitor to which PDE9 is insensitive (Wunder 2005); weak/negative control"),
]

COMPOUNDS = COMPOUNDS[5:]  # sildenafil, zaprinast, IBMX (resume after SIGTERM)
params = FilterCatalogParams()
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_A)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_B)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_C)
catalog = FilterCatalog(params)

pdb_path = D._pdb_path("4Y86")
center = D._ligand_center(pdb_path)
print("4Y86 centre (dock._ligand_center):", center, flush=True)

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
    r = D.dock(smiles, "4Y86", center, box_size=22.5)
    print(name, r, flush=True)
    results.append({"name": name, "pubchem_cid": cid, "smiles": smiles,
                    "literature": note, "descriptors": desc, "pains": pains,
                    "docking_4Y86_catalytic_site": r})

out = {
    "topic": "HP-223 PDE9A correction",
    "fault": "Pipeline: UniProt O76083 correct, but ChEMBL target CHEMBL2074 "
             "(maltase-glucoamylase, O43451) queried instead of a PDE9A target; "
             "0 ligands retrieved, similarity skipped, only query ranked.",
    "structure": {"pdb_id": "4Y86", "resolution_A": 2.01,
                  "protein": "human PDE9A (O76083, chains A/B, SEQRES 533 residues/chain)",
                  "site": "catalytic site, racemic C33 complex ((S)-C33 chain A, (R)-C33 chain B)",
                  "centre": [round(c, 2) for c in center],
                  "centre_ligand": "49D chain A residue 601, 25 atoms, (S)-C33; centroid identical to pipeline centre",
                  "metals": "Zn A602 + Mg A603 in deposited file (10.18/11.05 A from ligand centroid); STRIPPED by receptor prep (ATOM-only), Vina run is metal-free"},
    "protocol": "AutoDock Vina 1.2.7, box 22.5 A, exhaustiveness 8, 3 poses",
    "results": results,
}
with open("../hidden_files/dock-HP-223-2026-12-17-CORRECTED-WEAK.json", "w") as f:
    json.dump(out, f, indent=1)
print("SAVED corrected json")
