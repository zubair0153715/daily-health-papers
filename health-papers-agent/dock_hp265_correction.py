"""HP-265 FASN benchmark correction.

Pipeline audit (2026-12-20): UniProt A0A0U1RQF0 (unreviewed, gene FASN,
Homo sapiens, 2509 aa; canonical reviewed entry is P49327, 2511 aa).
ChEMBL target CHEMBL2074 = maltase-glucoamylase (O43451), WRONG; correct
human FASN target is CHEMBL4158 (component P49327, verified live).
All 55 pipeline bioactivities / 26 leads are therefore invalid.
Docking skipped by pipeline (no_pdb_found: X-ray-only UniProt xref search).

Corrected structure: PDB 8EYK, cryo-EM 2.7 A, core modifying region of
human FASN (residues 855-2511, chains E/F) in complex with denifanstat
(X5O, 33 atoms x2) + NADPH (NDP x4) (Hasan et al. Nat Commun 2023,
PMID 37308485). Centre via dock._ligand_center: NDP is in _CENTRE_EXCLUDE
(cofactor), so largest drug-like HETATM = X5O denifanstat (KR domain).
Identical protocol: Vina 1.2.7, box 22.5, exhaustiveness 8, 3 poses.
Receptor prep strips NADPH/waters (ATOM only) - stated in paper; this
matters because denifanstat is uncompetitive vs NADPH.
Denifanstat = query + co-crystal ligand, so its row is the re-dock control.
SMILES/CIDs verified live PubChem/ChEMBL 2026-12-20.
"""
import json, sys
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski, rdMolDescriptors
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams

COMPOUNDS = [
    ("denifanstat (TVB-2640)", 66548316,
     "CC1=CC(=C(C=C1C(=O)N2CCC(CC2)C3=CC=C(C=C3)C#N)C4=NNC(=N4)C)C5CCC5",
     "query + co-crystal ligand re-dock; investigational FASN KR inhibitor, phase 2b MASH positive, phase 3 MASH trials withdrawn (funding/business), NOT approved; ChEMBL CHEMBL3661754"),
    ("CHEMBL3623457", None,
     "O=C(C1CC1)N1CC[C@@H](Cc2n[nH]c(=O)n2-c2ccc(-c3ccc4ccncc4c3)cc2F)C1",
     "CHEMBL4158 diverse active; recorded IC50 3 nM pChEMBL 8.52, assay 'unknown origin' (unverified)"),
    ("CHEMBL3962197", None,
     "Cc1nc(Cl)c(-c2cc(C(=O)N3CCC(c4ccc(C#N)cc4)CC3)ccc2C)[nH]1",
     "CHEMBL4158 active; recorded IC50 5 nM, SKBr3-extract assay; denifanstat-like scaffold"),
    ("CHEMBL4450081", None,
     "O=C(c1ccc(-c2cnc3ccccc3c2)cc1)N1CCN(C(=O)C2(O)CC2)CC1",
     "CHEMBL4158 diverse active; recorded IC50 10 nM, full-length recombinant human FASN assay"),
    ("CHEMBL2147033", None,
     "O=C1COC2(CCN(S(=O)(=O)c3ccc(-c4ccc5cnccc5c4)cc3)CC2)CN1C1CC1",
     "CHEMBL4158 diverse active; recorded IC50 6 nM (assay format unverified)"),
    ("TVB-3664", 129101638,
     "CC1=CC(=C(C=C1C2=C(NC(=N2)C(F)(F)F)COC)C(=O)N3CC(C3)C4=CC=C(C=C4)C#N)C",
     "preclinical Sagimet FASN KR inhibitor / denifanstat surrogate, NOT approved, not a clinical candidate"),
    ("orlistat", 3034010,
     "CCCCCCCCCCC[C@@H](C[C@H]1[C@@H](C(=O)O1)CCCCCC)OC(=O)[C@H](CC(C)C)NC=O",
     "approved pancreatic lipase inhibitor (obesity); FASN thioesterase-domain covalent tool - WRONG DOMAIN for KR site, negative-domain control"),
    ("cerulenin", 5282054,
     "C/C=C/C/C=C/CCC(=O)[C@@H]1[C@@H](O1)C(=O)N",
     "literature tool; covalent ketoacyl synthase (KS) domain inhibitor - wrong domain for KR site, not approved"),
    ("C75", 6482234,
     "CCCCCCCC[C@H]1[C@@H](C(=C)C(=O)O1)C(=O)O",
     "literature tool FASN inhibitor (KS/TE reported); not approved"),
]

params = FilterCatalogParams()
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_A)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_B)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_C)
catalog = FilterCatalog(params)

pdb_path = D._pdb_path("8EYK")
center = D._ligand_center(pdb_path)
print("8EYK centre (dock._ligand_center):", center, flush=True)
from collections import defaultdict
groups = defaultdict(list)
for line in open(pdb_path):
    if line.startswith("HETATM"):
        groups[(line[17:20].strip(), line[21], line[22:26].strip())].append(
            (float(line[30:38]), float(line[38:46]), float(line[46:54])))
for k, v in groups.items():
    c = [round(sum(a[i] for a in v) / len(v), 2) for i in range(3)]
    print("HETATM", k, len(v), "centroid", c, flush=True)

# Full 8EYK dimer (15,128 ATOM) fails RDKit PDB parse in receptor prep
# (explicit-valence error atom 4816). Crop to chain-E residues with any atom
# within 30 A of the KR centre - well outside the 22.5 A box - and dock
# against that file; protocol otherwise identical. Disclosed in paper.
import os, math
crop_path = os.path.join(D._CACHE_DIR, "8EYKKR.pdb")
res_atoms = {}
for line in open(pdb_path):
    if line.startswith("ATOM") and line[21] == "E":
        res_atoms.setdefault(line[22:27], []).append(line)
kept = []
for res, lines in res_atoms.items():
    if any(math.dist(center, (float(l[30:38]), float(l[38:46]), float(l[46:54]))) <= 30.0 for l in lines):
        kept.extend(lines)
with open(crop_path, "w") as f:
    f.writelines(kept); f.write("END\n")
print(f"cropped receptor: {len(kept)} atoms, chain E residues within 30 A of centre -> {crop_path}", flush=True)

results = []
for name, cid, smiles, note in COMPOUNDS:
    mol = Chem.MolFromSmiles(smiles)
    pains = [e.GetDescription() for e in catalog.GetMatches(mol)] if mol else ["unparseable"]
    desc = {"mw": round(Descriptors.MolWt(mol), 2), "logp": round(Crippen.MolLogP(mol), 2),
            "hbd": Lipinski.NumHDonors(mol), "hba": Lipinski.NumHAcceptors(mol),
            "formula": rdMolDescriptors.CalcMolFormula(mol),
            "lipinski_violations": int(Descriptors.MolWt(mol) > 500) + int(Crippen.MolLogP(mol) > 5)
            + int(Lipinski.NumHDonors(mol) > 5) + int(Lipinski.NumHAcceptors(mol) > 10)}
    r = D.dock(smiles, "8EYKKR", center, box_size=22.5)
    print(name, desc, pains, r, flush=True)
    results.append({"name": name, "pubchem_cid": cid, "smiles": smiles,
                    "literature": note, "descriptors": desc, "pains": pains,
                    "docking_8EYK_KR_site": r})

out = {
    "topic": "HP-265 FASN benchmark",
    "audit": "Pipeline: UniProt A0A0U1RQF0 unreviewed FASN (canonical P49327); ChEMBL CHEMBL2074 maltase-glucoamylase WRONG (correct CHEMBL4158, P49327); 55 activities/26 leads invalid; docking skipped no_pdb_found. Corrected run docks at 8EYK denifanstat KR site.",
    "structure": {"pdb_id": "8EYK", "method": "cryo-EM", "resolution_A": 2.7,
                  "protein": "human FASN core modifying region residues 855-2511, chains E/F, engineered",
                  "site": "ketoacyl reductase (KR) domain, denifanstat X5O 33 atoms; NADPH NDP excluded from centre pick and stripped in receptor prep",
                  "centre": [round(c, 2) for c in center],
                  "centre_method": "dock._ligand_center on 8EYK.pdb; HETATM groups printed in log"},
    "protocol": "AutoDock Vina 1.2.7, box 22.5 A, exhaustiveness 8, 3 poses",
    "results": results,
}
with open("../hidden_files/dock-HP-265-2026-12-20-CORRECTED.json", "w") as f:
    json.dump(out, f, indent=1)
print("SAVED corrected json")
