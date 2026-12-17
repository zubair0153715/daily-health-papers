"""HP-212 correction: pipeline retrieved 0 ChEMBL ligands for CHEMBL4685
(human IDO1, P14902; activities exist live) and auto-picked PDB 8ABX
(1.65 A, human IDO1 APO protein + apoxidole-1 N39), docking the heme-binding
inhibitor epacadostat into an apo, heme-free pocket (-8.21 kcal/mol).
Corrected run: dock epacadostat + 5 verified comparators at the epacadostat
site of human IDO1 holo complex 6E40 (2.31 A, ferric heme + epacadostat BBJ,
K116A/K117A surface mutant), centred on chain-A BBJ via dock._ligand_center
(HEM excluded by design). NOTE: dock._prep_receptor keeps ATOM records only,
so heme is stripped from the receptor in BOTH runs - Fe coordination is not
modelled; same protocol for comparability. SMILES/CIDs verified live from
PubChem 2026-12-17.
"""
import json, os, subprocess, sys
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams

COMPOUNDS = [
    ("epacadostat", 135564890,
     "C1=CC(=C(C=C1N=C(C2=NON=C2NCCNS(=O)(=O)N)NO)Br)F",
     "query; co-crystallised ligand BBJ in 6E40 (re-dock control); heme-binding, "
     "cellular IC50 ~7-12 nM; phase 3 ECHO-301 failed (Long 2019)"),
    ("linrodostat", 121328278,
     "C[C@H](C1CCC(CC1)C2=C3C=C(C=CC3=NC=C2)F)C(=O)NC4=CC=C(C=C4)Cl",
     "BMS-986205; apo-IDO1 heme-displacing inhibitor, HeLa IC50 1.7 nM, "
     "HEK293-IDO1 IC50 1.1 nM; investigational, not approved"),
    ("navoximod", 70914230,
     "C1CC(CCC1[C@@H](C[C@H]2C3=C(C=CC=C3F)C4=CN=CN24)O)O",
     "GDC-0919/NLG-919; ferric holo-IDO1 binder, Ki 7 nM, cell EC50 75 nM; "
     "investigational, not approved"),
    ("L-1-methyltryptophan", 676159,
     "CN1C=C(C2=CC=CC=C21)C[C@@H](C(=O)O)N",
     "weak tryptophan-analogue IDO inhibitor (micromolar class)"),
    ("indoximod", 405012,
     "CN1C=C(C2=CC=CC=C21)C[C@H](C(=O)O)N",
     "D-1-methyltryptophan; not a direct IDO1 enzyme inhibitor "
     "(downstream tryptophan mimetic); weak/negative control"),
    ("L-tryptophan", 6305,
     "C1=CC=C2C(=C1)C(=CN2)C[C@@H](C(=O)O)N",
     "endogenous substrate, weak control"),
]

params = FilterCatalogParams()
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_A)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_B)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_C)
catalog = FilterCatalog(params)

pdb_path = D._pdb_path("6E40")
center = D._ligand_center(pdb_path)
print("6E40 centre (dock._ligand_center):", center, flush=True)

# IDO1 is a monomer; 6E40 chains B-D are crystal-packing copies. Trim to
# chain A (the BBJ-centred chain) before receptor prep - same Vina
# parameters (box 22.5 A, exhaustiveness 8, 3 poses) as D.dock, disclosed
# in the manuscript. Heme (HETATM) is stripped by D._prep_receptor as usual.
chain_a = "/tmp/6E40_chainA.pdb"
with open(pdb_path) as f, open(chain_a, "w") as g:
    for line in f:
        if line.startswith("ATOM") and line[21] == "A":
            g.write(line)
    g.write("END\n")
rec_pdbqt = "/tmp/6E40_chainA_rec.pdbqt"
if os.path.exists(rec_pdbqt):
    os.remove(rec_pdbqt)
D._prep_receptor(chain_a, rec_pdbqt)

def dock_chain_a(smiles):
    tag = abs(hash(smiles)) % 10**8
    lig = f"/tmp/lig_hp212_{tag}.pdbqt"
    outp = f"/tmp/out_hp212_{tag}.pdbqt"
    try:
        D._prep_ligand(smiles, lig)
        cmd = [D._vina_binary(), "--receptor", rec_pdbqt, "--ligand", lig,
               "--center_x", str(center[0]), "--center_y", str(center[1]),
               "--center_z", str(center[2]), "--size_x", "22.5",
               "--size_y", "22.5", "--size_z", "22.5",
               "--exhaustiveness", "8", "--num_modes", "3", "--out", outp]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
        if r.returncode != 0:
            return {"ok": False, "error": f"vina failed: {(r.stderr or '')[:150]}"}
        affs, in_table = [], False
        for line in (r.stdout or "").splitlines():
            if "-----+------------" in line:
                in_table = True
                continue
            if in_table:
                parts = line.split()
                if len(parts) >= 2 and parts[0].isdigit():
                    try:
                        affs.append(float(parts[1]))
                    except ValueError:
                        pass
                elif line.strip().startswith("Writing"):
                    break
        if not affs:
            return {"ok": False, "error": "no poses parsed"}
        return {"ok": True, "affinity_kcal_mol": round(affs[0], 2),
                "poses": [round(a, 2) for a in affs], "pdb_id": "6E40"}
    except Exception as e:
        return {"ok": False, "error": str(e)[:200]}
    finally:
        for p in (lig, outp):
            try:
                os.remove(p)
            except OSError:
                pass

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
    r = dock_chain_a(smiles)
    print(name, r, flush=True)
    results.append({"name": name, "pubchem_cid": cid, "smiles": smiles,
                    "literature": note, "descriptors": desc, "pains": pains,
                    "docking_6E40_epacadostat_site": r})

out = {
    "topic": "HP-212 IDO1 correction",
    "fault": "Pipeline: 0 ChEMBL ligands retrieved for CHEMBL4685 (human IDO1 "
             "P14902, activities exist live); auto-picked 8ABX (1.65 A apo-IDO1 "
             "+ apoxidole-1 N39, no heme) and docked heme-binding epacadostat "
             "there: -8.21 kcal/mol. Receptor prep strips HETATM, so heme is "
             "absent from the receptor in both runs.",
    "structure": {"pdb_id": "6E40", "resolution_A": 2.31,
                  "protein": "human indoleamine 2,3-dioxygenase 1 (IDO1, P14902), "
                             "residues 15-403, K116A/K117A surface mutant, chains A-D",
                  "site": "active site (Sa), epacadostat/heme pocket, chain A",
                  "centre": [round(c, 2) for c in center],
                  "centre_ligand": "BBJ (epacadostat) chain A residue 502, 25 atoms; "
                                   "HEM A501 excluded by centre picker"},
    "protocol": "AutoDock Vina 1.2.7, box 22.5 A, exhaustiveness 8, 3 poses; "
                "receptor trimmed to chain A (IDO1 monomer; B-D crystal packing), "
                "ATOM-only prep (heme stripped)",
    "results": results,
}
with open("../hidden_files/dock-HP-212-2026-12-17-CORRECTED.json", "w") as f:
    json.dump(out, f, indent=1)
print("SAVED corrected json")
