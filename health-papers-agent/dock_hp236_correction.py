"""HP-236 benchmark: pipeline CORRECT this time -- UniProt P24941 (human
CDK2), ChEMBL target CHEMBL301 verified live 2026-12-20 as human CDK2
(component accession P24941), PDB 6Q4G (human CDK2 + FragLite37/HJK,
0.98 A, centre = HJK centroid via dock._ligand_center, identical to
pipeline centre [-0.67,-6.23,-25.36]). Weakness: similarity ranking put
dinaciclib stereoisomers/near-analogues at ranks 2-5, so 'leads' are not
diverse. Benchmark run at identical centre/protocol: dinaciclib + 4
diverse CHEMBL301 actives (pipeline ranks 6-9, recorded sub-nM activities
flagged unverified) + 3 named comparators (alvocidib, seliciclib --
investigational pan-CDK; palbociclib -- approved CDK4/6, selectivity
control) + FragLite37 co-crystal ligand re-dock. Comparator SMILES/CIDs
verified live from PubChem 2026-12-20.
NOTE: 6Q4G is monomeric CDK2 without cyclin; receptor prep strips waters.
HJK appears with alternate locations (40 HETATM records for 20 heavy
atoms); centroid recomputed over all records matches pipeline centre.
"""
import json, sys
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski, rdMolDescriptors
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams

COMPOUNDS = [
    ("dinaciclib", 46926350,
     "CCC1=C2N=C(C=C(N2N=C1)NCC3=C[N+](=CC=C3)[O-])N4CCCC[C@H]4CCO",
     "reference; investigational CDK1/2/5/9 inhibitor, NOT approved"),
    ("CHEMBL3890528", None,
     "O=C1NCC2(CCCCC2)n2c1cc1cnc(Nc3ccc(N4CCNCC4)cn3)nc12",
     "CHEMBL301 diverse active; recorded IC50 1.08 nM pChEMBL 8.97 (unverified)"),
    ("CHEMBL4446357", None,
     "C[C@@]1(O)CCC[C@H]1n1c(=O)c(C(F)F)cc2cnc(NC3CCN(S(C)(=O)=O)CC3)nc21",
     "CHEMBL301 diverse active; recorded Ki 0.09 nM pChEMBL 10.05 (assay-floor, unverified)"),
    ("CHEMBL384304", None,
     "COc1ccc(F)c(F)c1C(=O)c1cnc(NC2CCN(S(C)(=O)=O)CC2)nc1N",
     "CHEMBL301 diverse active; recorded Kd 0.53 nM pChEMBL 9.28 (unverified)"),
    ("CHEMBL1964259", None,
     "O=C1Nc2ccc3ncsc3c2/C1=C/Nc1ccc(S(=O)(=O)NCCOCCO)cc1",
     "CHEMBL301 diverse active; recorded IC50 0.54 nM pChEMBL 9.27 (unverified)"),
    ("alvocidib (flavopiridol)", 5287969,
     "CN1CC[C@@H]([C@@H](C1)O)C2=C(C=C(C3=C2OC(=CC3=O)C4=CC=CC=C4Cl)O)O",
     "investigational pan-CDK inhibitor, not approved"),
    ("seliciclib (roscovitine)", 160355,
     "CC[C@H](CO)NC1=NC(=C2C(=N1)N(C=N2)C(C)C)NCC3=CC=CC=C3",
     "investigational pan-CDK inhibitor, not approved"),
    ("palbociclib", 5330286,
     "CC1=C(C(=O)N(C2=NC(=NC=C12)NC3=NC=C(C=C3)N4CCNCC4)C5CCCC5)C(=O)C",
     "approved CDK4/6 inhibitor (FDA 2015); CDK2 selectivity control"),
    ("FragLite37 (HJK)", None,
     "NC1=NC(=C2C(=N1)N=CN2)C3=CC=CC(=C3)CC(=O)O",
     "co-crystallised fragment in 6Q4G (HJK A301), re-dock control; SMILES constructed from deposited chemical name, formula checked in script"),
]

params = FilterCatalogParams()
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_A)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_B)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_C)
catalog = FilterCatalog(params)

pdb_path = D._pdb_path("6Q4G")
center = D._ligand_center(pdb_path)
print("6Q4G centre (dock._ligand_center):", center, flush=True)

results = []
for name, cid, smiles, note in COMPOUNDS:
    mol = Chem.MolFromSmiles(smiles)
    formula = rdMolDescriptors.CalcMolFormula(mol) if mol else None
    print(name, "formula", formula, flush=True)
    pains = [e.GetDescription() for e in catalog.GetMatches(mol)] if mol else ["unparseable"]
    desc = {
        "mw": round(Descriptors.MolWt(mol), 2),
        "logp": round(Crippen.MolLogP(mol), 2),
        "hbd": Lipinski.NumHDonors(mol),
        "hba": Lipinski.NumHAcceptors(mol),
        "formula": formula,
        "lipinski_violations": int(Descriptors.MolWt(mol) > 500) + int(Crippen.MolLogP(mol) > 5)
        + int(Lipinski.NumHDonors(mol) > 5) + int(Lipinski.NumHAcceptors(mol) > 10),
    }
    r = D.dock(smiles, "6Q4G", center, box_size=22.5)
    print(name, r, flush=True)
    results.append({"name": name, "pubchem_cid": cid, "smiles": smiles,
                    "literature": note, "descriptors": desc, "pains": pains,
                    "docking_6Q4G_ATP_site": r})

out = {
    "topic": "HP-236 CDK2 benchmark",
    "audit": "Pipeline correct: UniProt P24941, ChEMBL CHEMBL301 (human CDK2, component P24941, verified live 2026-12-20), PDB 6Q4G human CDK2. Weakness: ranks 2-5 are dinaciclib stereoisomers/near-analogues (similarity ranking), not diverse leads. Benchmark adds diverse actives + named comparators + co-crystal fragment at identical centre/protocol.",
    "structure": {"pdb_id": "6Q4G", "resolution_A": 0.98,
                  "protein": "human CDK2 monomer (no cyclin), chain A, expression tag, Q5E conflict vs P24941 per validation report",
                  "site": "ATP site, FragLite37 (HJK) complex (Wood et al. J Med Chem 2019, PMID 30860382)",
                  "centre": [round(c, 2) for c in center],
                  "centre_ligand": "HJK chain A residue 301 (40 HETATM records incl. altlocs); identical to pipeline centre",
                  "waters": "214 waters in deposited file; STRIPPED by receptor prep (ATOM-only)"},
    "protocol": "AutoDock Vina 1.2.7, box 22.5 A, exhaustiveness 8, 3 poses",
    "results": results,
}
with open("../hidden_files/dock-HP-236-2026-12-20-CORRECTED.json", "w") as f:
    json.dump(out, f, indent=1)
print("SAVED corrected json")
