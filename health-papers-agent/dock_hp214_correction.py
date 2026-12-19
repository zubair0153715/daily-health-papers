"""HP-214 correction: pipeline identified UniProt Q9Y233 (human PDE10A)
correctly and auto-picked PDB 2OUR (human PDE10A2 catalytic domain,
D674A mutant, cAMP complex, 1.45 A; centre = co-crystallised cAMP CMP
A778 centroid via dock._ligand_center), BUT queried ChEMBL target
CHEMBL2074 (maltase-glucoamylase, O43451 -- wrong target; verified live
2026-12-19) instead of human PDE10A CHEMBL4409. Its 'leads' are silyl
iminosugars (maltase ligands), invalid for PDE10A. Corrected run: dock
papaverine + 4 diverse top CHEMBL4409 actives + 3 named investigational
PDE10A comparators + cAMP re-dock at the same 2OUR centre/protocol.
SMILES: leads from ChEMBL CHEMBL4409 activity records (pChEMBL>=9 query,
2026-12-19; recorded Ki/IC50 at/below assay floor, flagged unverified);
comparators verified live from PubChem 2026-12-19.
NOTE: 2OUR is a D674A catalytic mutant; receptor prep keeps ATOM records
only, so Mg2+ and waters are stripped -- metal-free approximation.
"""
import json, sys
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams

COMPOUNDS = [
    ("papaverine", 4680,
     "COC1=C(C=C(C=C1)CC2=NC=CC3=CC(=C(C=C32)OC)OC)OC",
     "query/reference; non-selective PDE inhibitor, NOT an approved selective PDE10A drug"),
    ("CHEMBL3746993", None,
     "Cc1nc(C)c(CNc2nc(OCC3CC3c3ccc4ccccc4n3)nc(Cl)c2C)s1",
     "CHEMBL4409 lead; recorded Ki 0.01 nM pChEMBL 11.0 (assay-floor, unverified)"),
    ("CHEMBL3627846", None,
     "Cc1ccc2c(=O)n(-c3ccc4c(cnn4C)c3)c(CCN3C(=O)c4ccccc4C3=O)nc2c1",
     "CHEMBL4409 lead; recorded Ki 0.025 nM pChEMBL 10.6 (assay-floor, unverified)"),
    ("CHEMBL3741573", None,
     "COc1cc(-c2cccnc2)cc2c1nc(C)c1c(C)nc(-c3cccnc3F)n12",
     "CHEMBL4409 lead; recorded IC50 0.037 nM pChEMBL 10.43 (assay-floor, unverified)"),
    ("CHEMBL3695556", None,
     "COc1ccc2c(c1OCCF)CN(c1ncnn3c(C)nc([C@@H]4CCOC4)c13)CC2",
     "CHEMBL4409 lead; recorded IC50 0.0386 nM pChEMBL 10.41 (assay-floor, unverified)"),
    ("MP-10 (mardepodect, PF-02545920)", 11581936,
     "CN1C=C(C(=N1)C2=CC=C(C=C2)OCC3=NC4=CC=CC=C4C=C3)C5=CC=NC=C5",
     "investigational selective PDE10A inhibitor; phase 2 Huntington's NCT02197130, not approved"),
    ("balipodect (TAK-063)", 46848915,
     "COC1=CN(N=C(C1=O)C2=CC=NN2C3=CC=CC=C3)C4=C(C=C(C=C4)N5C=CC=N5)F",
     "investigational selective PDE10A inhibitor; phase 2 schizophrenia missed primary endpoint, not approved"),
    ("MK-8189", 71271414,
     "CC1=CN=C(C=C1)C2CC2COC3=NC(=NC(=C3)NCC4=NN=C(S4)C)C",
     "investigational PDE10A inhibitor, not approved"),
    ("cAMP", 6076,
     "C1C2C(C(C(O2)N3C=NC4=C(N=CN=C43)N)O)OP(=O)(O1)O",
     "co-crystallised substrate in 2OUR (CMP A778), re-dock control"),
]

params = FilterCatalogParams()
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_A)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_B)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_C)
catalog = FilterCatalog(params)

pdb_path = D._pdb_path("2OUR")
center = D._ligand_center(pdb_path)
print("2OUR centre (dock._ligand_center):", center, flush=True)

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
    r = D.dock(smiles, "2OUR", center, box_size=22.5)
    print(name, r, flush=True)
    results.append({"name": name, "pubchem_cid": cid, "smiles": smiles,
                    "literature": note, "descriptors": desc, "pains": pains,
                    "docking_2OUR_catalytic_site": r})

out = {
    "topic": "HP-214 PDE10A correction",
    "fault": "Pipeline: UniProt Q9Y233 (human PDE10A) correct and PDB 2OUR "
             "correct, but ChEMBL target CHEMBL2074 (maltase-glucoamylase, "
             "O43451) queried instead of human PDE10A CHEMBL4409; pipeline "
             "leads are maltase ligands, invalid for PDE10A.",
    "structure": {"pdb_id": "2OUR", "resolution_A": 1.45,
                  "protein": "human PDE10A2 catalytic domain, D674A mutant, chains A/B",
                  "site": "catalytic site, cAMP complex (Wang et al. PNAS 2007, PMID 17389385)",
                  "centre": [round(c, 2) for c in center],
                  "centre_ligand": "CMP chain A residue 778, 22 atoms (cAMP); identical to pipeline centre",
                  "metals": "Mg2+ in deposited file; STRIPPED by receptor prep (ATOM-only), Vina run is metal-free"},
    "protocol": "AutoDock Vina 1.2.7, box 22.5 A, exhaustiveness 8, 3 poses",
    "results": results,
}
with open("../hidden_files/dock-HP-214-2026-12-19-CORRECTED.json", "w") as f:
    json.dump(out, f, indent=1)
print("SAVED corrected json")
