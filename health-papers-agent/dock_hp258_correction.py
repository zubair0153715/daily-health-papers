"""HP-258 PAR1 benchmark correction.

Pipeline audit (2026-12-20): UniProt P25116 human PAR1/F2R CORRECT;
ChEMBL target CHEMBL3974 CORRECT (component accession P25116, verified
live via ChEMBL API). Failure: structure auto-pick 3LU9 (1.8 A) is human
thrombin S195A (P00734) in complex with a 25-residue extracellular
fragment of PAR1 (Gandhi et al. J Biol Chem 2010, DOI
10.1074/jbc.M110.115337) - no transmembrane PAR1 pocket exists in it.
Grid centre (-12.13,-19.17,-9.98) is exactly the centroid of the NAG
glycan (chain B residue 400, 14 atoms; recomputed), reached via the
_ligand_center fallback when no usable drug-like HETATM survives
exclusions. Pipeline scores there (-7.23 to -7.98) are therefore
thrombin-glycan-site scores, invalid as PAR1 antagonist docking.
Also QUERY SMILES was connectivity-only (no stereochemistry) and
CHEMBL493982 in the lead list IS vorapaxar itself (verified live).

Corrected structure: PDB 3VW7, human PAR1 (P25116 residues 86-395,
T4-lysozyme ICL3 chimera, N250G/N259S) + vorapaxar (VPX), 2.2 A
(Zhang et al. Nature 2012, PMID 23222541). Centre via
dock._ligand_center (VPX largest drug-like HETATM; OLC lipids, waters,
ions excluded). Identical protocol: Vina 1.2.7, box 22.5,
exhaustiveness 8, 3 poses. No membrane in receptor prep.
Vorapaxar = SCH 530348 (synonym verified), FDA-approved 2014 for prior
MI/PAD, boxed bleeding warning. Atopaxar = E5555, phase 2 only,
development discontinued, NOT approved. BMS-986120 is a PAR4
antagonist, not PAR1, and is deliberately not docked here.
SMILES/CIDs verified live PubChem/ChEMBL 2026-12-20.
"""
import json, os, sys
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski, rdMolDescriptors
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams

COMPOUNDS = [
    ("vorapaxar (SCH 530348)", 10077130,
     "CCOC(=O)N[C@@H]1CC[C@@H]2[C@@H](C1)C[C@@H]3[C@H]([C@H]2/C=C/C4=NC=C(C=C4)C5=CC(=CC=C5)F)[C@H](OC3=O)C",
     "query + co-crystal ligand re-dock; FDA-approved 2014 prior MI/PAD; ChEMBL CHEMBL493982 recorded Ki 1.1 nM"),
    ("atopaxar (E5555)", 10459564,
     "CCOC1=C(C(=C2C(=C1)CN(C2=N)CC(=O)C3=CC(=C(C(=C3)N4CCOCC4)OC)C(C)(C)C)F)OCC",
     "investigational PAR1 antagonist, phase 2 LANCELOT programme, development discontinued, NOT approved; ChEMBL CHEMBL2103856 max_phase 2"),
    ("CHEMBL4111522", None,
     "CC1[C@H](/C=C/c2ccc(-c3ccccc3C#N)cn2)C2[C@@H](C)OC(=O)[C@]2(C(O)c2cscn2)CC1(F)F",
     "CHEMBL3974 active; recorded IC50 0.9 nM pChEMBL 9.05 (unverified here)"),
    ("CHEMBL3091980", None,
     "CN(C1C[C@@H]2CCCC[C@@H]2[C@H]1/C=C/c1ccc(-c2cccc(F)c2)cn1)S(C)(=O)=O",
     "CHEMBL3974 active; recorded IC50 1.3 nM pChEMBL 8.89 (unverified here)"),
    ("CHEMBL442649", None,
     "CCOC(=O)N[C@@H]1CC[C@@H]2[C@@H](C1)C[C@H]1C(=O)O[C@H](C)[C@H]1[C@H]2/C=C/c1ccc(-c2cccc(C#N)c2)cn1",
     "CHEMBL3974 active; recorded Ki 1.8 nM pChEMBL 8.74; pipeline rank-3 lead (unverified here)"),
    ("CHEMBL371069", None,
     "C[C@H]1OC(=O)[C@@H]2C[C@@H]3CCCC[C@H]3[C@H](/C=C/c3ccc(-c4cccc(C(F)(F)F)c4)cn3)[C@H]12",
     "CHEMBL3974 active; recorded Ki 2.7 nM pChEMBL 8.57; pipeline rank-4 lead (unverified here)"),
]

params = FilterCatalogParams()
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_A)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_B)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_C)
catalog = FilterCatalog(params)

pdb_path = D._pdb_path("3VW7")
center = D._ligand_center(pdb_path)
print("3VW7 centre (dock._ligand_center):", center, flush=True)
from collections import defaultdict
groups = defaultdict(int)
for line in open(pdb_path):
    if line.startswith("HETATM"):
        groups[(line[17:20].strip(), line[21], line[22:26].strip())] += 1
nonwater = {k: v for k, v in groups.items() if k[0] != "HOH"}
print("HETATM non-water groups:", nonwater, flush=True)
# verify VPX centroid equals centre
vpx = [(float(l[30:38]), float(l[38:46]), float(l[46:54]))
       for l in open(pdb_path) if l.startswith("HETATM") and l[17:20].strip() == "VPX"]
print("VPX atoms:", len(vpx), "centroid:",
      [round(sum(c[i] for c in vpx) / len(vpx), 2) for i in range(3)], flush=True)

results = []
for name, cid, smiles, note in COMPOUNDS:
    mol = Chem.MolFromSmiles(smiles)
    formula = rdMolDescriptors.CalcMolFormula(mol) if mol else None
    pains = [e.GetDescription() for e in catalog.GetMatches(mol)] if mol else ["unparseable"]
    desc = {"mw": round(Descriptors.MolWt(mol), 2), "logp": round(Crippen.MolLogP(mol), 2),
            "hbd": Lipinski.NumHDonors(mol), "hba": Lipinski.NumHAcceptors(mol),
            "formula": formula,
            "lipinski_violations": int(Descriptors.MolWt(mol) > 500) + int(Crippen.MolLogP(mol) > 5)
            + int(Lipinski.NumHDonors(mol) > 5) + int(Lipinski.NumHAcceptors(mol) > 10)}
    r = D.dock(smiles, "3VW7", center, box_size=22.5)
    print(name, formula, pains, r, flush=True)
    results.append({"name": name, "pubchem_cid": cid, "smiles": smiles,
                    "literature": note, "descriptors": desc, "pains": pains,
                    "docking_3VW7_PAR1_site": r})

out = {
    "topic": "HP-258 PAR1 (F2R) benchmark",
    "audit": "Pipeline: UniProt P25116 correct; ChEMBL CHEMBL3974 correct (component P25116). Structure auto-pick 3LU9 wrong for antagonist docking (thrombin S195A + 25-residue PAR1 extracellular fragment, DOI 10.1074/jbc.M110.115337; centre = NAG B400 glycan centroid via fallback). QUERY SMILES connectivity-only; CHEMBL493982 is vorapaxar itself. Corrected run docks at 3VW7 vorapaxar site.",
    "structure": {"pdb_id": "3VW7", "method": "X-ray", "resolution_A": 2.2,
                  "protein": "human PAR1 (P25116 residues 86-395) T4-lysozyme ICL3 chimera, N250G/N259S, chain A",
                  "site": "vorapaxar (VPX) orthosteric pocket, superficial, little solvent exposure (Zhang et al. 2012)",
                  "centre": [round(c, 2) for c in center],
                  "centre_method": "dock._ligand_center; VPX centroid verified in log; OLC lipids/waters/ions excluded",
                  "note": "no lipid membrane, no tethered ligand (N-terminal exodomain removed), inactive antagonist-bound conformation; receptor prep keeps ATOM records only"},
    "protocol": "AutoDock Vina 1.2.7, box 22.5 A, exhaustiveness 8, 3 poses",
    "results": results,
}
with open("../hidden_files/dock-HP-258-2026-12-20-CORRECTED.json", "w") as f:
    json.dump(out, f, indent=1)
print("SAVED corrected json")
