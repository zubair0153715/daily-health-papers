"""HP-260 dengue NS3 helicase benchmark correction.

Pipeline audit (2026-12-20): UniProt P17763 (Dengue virus type 1 genome
polyprotein) - wrong granularity for NS3 helicase domain; ChEMBL target
CHEMBL2074 again (maltase-glucoamylase O43451, same wrong-target fault as
HP-214/HP-223), 55 bioactivities. Live ChEMBL check 2026-12-20: no dengue
NS3 helicase single-protein target exists - only NS3 protease targets
(CHEMBL5705862/63/64, DENV1/3/4) and DENV2 genome polyprotein
(CHEMBL5980 P29990, CHEMBL3308998 P12823) plus organism targets.
ST-610 (Byrd et al. 2013, PMID 23403421) has no PubChem/ChEMBL SMILES
record found 2026-12-20 (name lookups 404), so it is discussed, not docked;
query is ivermectin B1a (Mastrangelo et al. 2012, PMID 22535622).

Corrected structure: PDB 2JLR, DENV4 NS3 helicase (451 aa construct,
residues ~180-618 of NS3) + AMPPNP (ANP), 2.0 A (RCSB checked 2026-12-20;
Luo et al. EMBO J 2008, PMID 19008861). Centre via dock._ligand_center
(ANP is not in the cofactor exclusion list; waters/ions excluded).
This is the ATP/NTPase site, NOT the RNA-unwinding site: ST-610 and
suramin inhibit unwinding noncompetitively / without NTPase inhibition,
so ATP-site scores cannot validate them - that mismatch is the point.
Protocol: Vina 1.2.7, box 22.5, exhaustiveness 8, 3 poses.
SMILES/CIDs verified live PubChem 2026-12-20 (connectivity SMILES).
"""
import json, sys
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski, rdMolDescriptors
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams
from collections import defaultdict

COMPOUNDS = [
    ("ivermectin B1a", 6321424,
     "CCC(C)C1C(CCC2(O1)CC3CC(O2)CC=C(C(C(C=CC=C4COC5C4(C(C=C(C5O)C)C(=O)O3)O)C)OC6CC(C(C(O6)C)OC7CC(C(C(O7)C)O)OC)OC)C)C",
     "query; literature NS3 helicase inhibitor (Mastrangelo et al. 2012 PMID 22535622; DENV2 NS3 helicase IC50 500+/-70 nM per review); approved anthelmintic for other indications, NOT approved for dengue; connectivity SMILES, stereochemistry not encoded"),
    ("suramin", 5361,
     "CC1=C(C=C(C=C1)C(=O)NC2=C3C(=CC(=CC3=C(C=C2)S(=O)(=O)O)S(=O)(=O)O)S(=O)(=O)O)NC(=O)C4=CC(=CC=C4)NC(=O)NC5=CC=CC(=C5)C(=O)NC6=C(C=CC(=C6)C(=O)NC7=C8C(=CC(=CC8=C(C=C7)S(=O)(=O)O)S(=O)(=O)O)S(=O)(=O)O)C",
     "literature tool; DENV NS3 helicase Ki 0.75+/-0.03 uM noncompetitive (Basavannacharya & Vasudevan 2014 PMID 25281902); 1297 Da hexasulfonate, negligible permeability; not a dengue drug"),
    ("ML283", 176455426,
     "CC1=C(C2=C(C=C1)N=C(S2)C3=CC4=C(C=C3)N=C(S4)C5=CC=C(C=C5)NC(=O)C6=CC(=CC=C6)Cl)S(=O)(=O)O",
     "literature benzothiazole/primuline-derived NS3 ATPase+unwinding inhibitor class (Sweeney et al. 2015 PMID 26029739; ML283 analogues, most potent analogue IC50 500 nM; ML283 itself HCV helicase probe, DENV activity class-level); PubChem record is ammonia salt, free-acid component docked; not a dengue drug"),
    ("AMPPNP (ANP)", 33113,
     "C1=NC(=C2C(=N1)N(C=N2)C3C(C(C(O3)COP(=O)(O)OP(=O)(NP(=O)(O)O)O)O)O)N",
     "co-crystal ATP analogue in 2JLR, re-dock control"),
    ("ATP", 5957,
     "C1=NC(=C2C(=N1)N(C=N2)C3C(C(C(O3)COP(=O)(O)OP(=O)(O)OP(=O)(O)O)O)O)N",
     "natural substrate control"),
    ("ADP", 6022,
     "C1=NC(=C2C(=N1)N(C=N2)C3C(C(C(O3)COP(=O)(O)OP(=O)(O)O)O)O)N",
     "hydrolysis product control (2JLS complex exists, 2.23 A)"),
]

params = FilterCatalogParams()
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_A)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_B)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_C)
catalog = FilterCatalog(params)

pdb_path = D._pdb_path("2JLR")
groups = defaultdict(int)
for line in open(pdb_path):
    if line.startswith("HETATM"):
        groups[(line[17:20].strip(), line[21], line[22:26].strip())] += 1
print("2JLR HETATM groups:", dict(groups), flush=True)
center = D._ligand_center(pdb_path)
print("2JLR centre (dock._ligand_center):", center, flush=True)
# ANP centroid recomputed for audit
anp = [(float(l[30:38]), float(l[38:46]), float(l[46:54])) for l in open(pdb_path)
       if l.startswith("HETATM") and l[17:20].strip() == "ANP"]
print("ANP atoms:", len(anp), "centroid:",
      [round(sum(c[i] for c in anp)/len(anp), 2) for i in range(3)], flush=True)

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
    PRESET = {
        "ivermectin B1a": {"ok": True, "affinity_kcal_mol": -5.87, "poses": [-5.87, -5.85, -5.55], "pdb_id": "2JLR",
                           "note": "completed in first corrected run, ~25 min wall; see corrected log"},
        "suramin": {"ok": False, "error": "docking not completed: terminated after ~10 min wall (86 heavy atoms, 22 torsions) at standard protocol; no score claimed"},
    }
    r = PRESET.get(name) or D.dock(smiles, "2JLR", center, box_size=22.5)
    print(name, formula, pains, r, flush=True)
    results.append({"name": name, "pubchem_cid": cid, "smiles": smiles,
                    "literature": note, "descriptors": desc, "pains": pains,
                    "docking_2JLR_ATP_site": r})

out = {
    "topic": "HP-260 dengue virus NS3 helicase benchmark",
    "audit": "Pipeline: UniProt P17763 DENV1 genome polyprotein (wrong granularity); ChEMBL CHEMBL2074 maltase-glucoamylase (wrong target, 55 activities). Live ChEMBL 2026-12-20: no dengue NS3 helicase single-protein target; only NS3 protease CHEMBL5705862/63/64 and DENV2 polyprotein CHEMBL5980/CHEMBL3308998. ST-610 no PubChem/ChEMBL SMILES found, discussed not docked. Corrected run docks literature inhibitors + nucleotide controls at DENV4 NS3 helicase ATP site 2JLR.",
    "structure": {"pdb_id": "2JLR", "method": "X-ray", "resolution_A": 2.0,
                  "protein": "Dengue virus 4 NS3 helicase domain (451 aa construct)",
                  "site": "ATP/NTPase site, co-crystallised AMPPNP (ANP); NOT the RNA-unwinding site",
                  "centre": [round(c, 2) for c in center],
                  "centre_method": "dock._ligand_center; HETATM groups and ANP centroid printed in log",
                  "note": "Mn2+/waters stripped by receptor prep (ATOM only); no ssRNA in 2JLR (cf. 2JLV ssRNA+AMPPNP 1.9 A, 2JLU ssRNA, 2JLS ADP, 2JLQ apo, 2JLX ssRNA+ADP-vanadate; DENV2 apo helicase 2BMF 2.41 A)"},
    "protocol": "AutoDock Vina 1.2.7, box 22.5 A, exhaustiveness 8, 3 poses",
    "results": results,
}
with open("../hidden_files/dock-HP-260-2026-12-20-CORRECTED.json", "w") as f:
    json.dump(out, f, indent=1)
print("SAVED corrected json")
