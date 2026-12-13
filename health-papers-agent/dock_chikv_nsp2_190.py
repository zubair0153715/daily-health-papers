"""CHIKV nsP2 protease benchmark HP-190 (manual correction).

Pipeline run misidentified target as human Prohibitin 1 (P35232) and
returned irrelevant ChEMBL comparators; docking skipped (no_pdb_found).
Correction: dock literature nsP2pro inhibitors with measured IC50 at
PDB 3TRK (CHIKV nsP2 protease, X-ray 2.40 A, chain A residues 1004-1324
polyprotein numbering). 3TRK is APO (only MSE/Na/waters); _ligand_center
returns MSE1060 centroid -- bogus, rejected. 4ZTB also apo (glycerol).
Centre = centroid of catalytic dyad Cys1013 + His1083 all atoms
(= Cys478/His548 nsP2 numbering). SMILES live from PubChem by name.
SGC-NSP2PRO-1 not in PubChem by name/IUPAC -- excluded from docking.
"""
import json, sys, time
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D, sources as S, chem as C

BASE = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts"
OUT = BASE + "/hidden_files/dock-HP-190-2026-12-13-CORRECTED.json"

# name, IC50 uM, source note
INH = [
    ("RA-0002034", 0.058, "covalent, IC50 58+-17 nM, Merten et al PNAS 2024"),
    ("wedelolactone", 2.3, "IC50 2.3+-0.4 uM, PMC10855909"),
    ("hesperetin", 2.5, "IC50 2.5+-0.4 uM noncompetitive, Eberle et al PLoS One 2021"),
    ("hesperidin", 7.1, "IC50 7.1+-1.1 uM noncompetitive, Eberle et al PLoS One 2021"),
]

pdb_path = D._pdb_path("3TRK")
print("ligand_center (bogus MSE):", D._ligand_center(pdb_path), flush=True)
atoms = []
for line in open(pdb_path):
    if line.startswith("ATOM") and line[21] == "A" and int(line[22:26]) in (1013, 1083):
        atoms.append((float(line[30:38]), float(line[38:46]), float(line[46:54])))
assert len(atoms) == 16, len(atoms)
center = [sum(a[i] for a in atoms) / len(atoms) for i in range(3)]
print("CENTER dyad Cys1013/His1083:", center, flush=True)

results, compounds = [], []
for name, ic50, note in INH:
    pc = {}
    for i in range(3):
        try:
            pc = S.pubchem_by_name(name)
            if pc.get("ok") and pc.get("data"):
                break
        except Exception as e:
            print("retry", name, e, flush=True)
        time.sleep(5)
    if not pc.get("ok"):
        print("PUBCHEM MISS", name, flush=True); continue
    smi, cid = pc["data"]["smiles"], pc["data"].get("cid")
    pa, desc = C.pains(smi), C.descriptors(smi)
    compounds.append({"name": name, "cid": cid, "smiles": smi, "ic50_um": ic50,
                      "note": note, "pains": pa, "descriptors": desc})
    r = D.dock(smi, "3TRK", center, box_size=22.5)
    r.update({"label": name, "cid": cid, "ic50_um": ic50, "pains": pa, "descriptors": desc})
    results.append(r)
    print("DOCK", name, "CID", cid, "IC50", ic50, "->", r.get("affinity_kcal_mol"),
          r.get("poses"), r.get("ok"), "PAINS", pa, desc, flush=True)

results.sort(key=lambda x: x.get("affinity_kcal_mol", 999))
out = {"ok": True, "manual_override": True,
       "audit": "Pipeline misidentified target as human PHB1 P35232; corrected to CHIKV nsP2pro PDB 3TRK apo, dyad centre Cys1013/His1083; _ligand_center MSE pick rejected; SGC-NSP2PRO-1 excluded (no PubChem record by name/IUPAC).",
       "target": {"query": "Chikungunya virus nsP2 protease", "uniprot": "Q8JUX6 (3TRK entity)"},
       "structure": "PDB 3TRK CHIKV nsP2 protease X-ray 2.40 A chain A 1004-1324",
       "center": center, "box_size": 22.5, "compounds": compounds, "results": results,
       "topic": {"target": "Chikungunya virus nsP2 protease", "reference": "RA-0002034"},
       "disclaimer": "Computational research only. Vina is noncovalent; RA-0002034 potency is covalent. Wet-lab validation required."}
json.dump(out, open(OUT, "w"), indent=1)
print("SAVED", OUT, flush=True)
