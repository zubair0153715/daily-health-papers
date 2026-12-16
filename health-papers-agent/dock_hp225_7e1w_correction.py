"""HP-225 corrected docking: Mtb QcrB / telacebec (Q203).

Faults in the stock run (dock-HP-225-2026-12-16.json):
1. find_pdb_for_uniprot() only accepts X-ray <3.0 A, so it returned
   no_pdb_found although a suitable experimental structure exists:
   PDB 7E1W, cryo-EM 2.67 A, hybrid supercomplex = M. tuberculosis
   complex III (QcrA chain A/M, QcrB chain B/N, QcrC chain C/O) +
   M. smegmatis complex IV, with Q203 (ligand HUU) bound in the QcrB
   Qp pocket (Zhou et al., eLife 2021, PMID 34819223).
2. ChEMBL returned no target / 0 bioactivities for P9WP37, so no leads.
3. Centre trap: dock._ligand_center(7E1W) picks cardiolipin CDL
   (95 atoms; CDL/MQ9/HEA/9YF/9Y0 are not in _CENTRE_EXCLUDE), NOT the
   39-atom HUU telacebec. Centre here is the explicit centroid of
   HUU chain B 611; pocket verified by residues within 4.5 A
   (QcrB Thr313, Glu314; QcrA His375).

Receptor: chains A+B+C only (one Mtb complex III copy: QcrA+QcrB+QcrC),
written to pdb_cache as 7E1WABC.pdb; the M. smegmatis complex IV and
second copy are >box away from the Qp pocket and excluded for size.
Same Vina protocol as run_docking.py (box 22.5, exhaustiveness 8,
3 poses, best reported). Best-pose centroid distance to the
crystallographic HUU centroid is reported for pose-recovery audit.

Docked set (PubChem-verified SMILES, retrieved 2026-12-16):
telacebec CID 68234908 (reference, re-dock), TB47 CID 122188597
(same-pocket QcrB analogue; formula C29H29F3N4O3 matches 7E1X ligand
HV0), bedaquiline CID 5388906 + clofazimine CID 2794 + isoniazid
CID 3767 (approved TB drugs, non-QcrB targets: specificity controls).
"""
import json
import math
import os
import subprocess
import sys
from collections import defaultdict

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D  # noqa: E402
from rdkit import Chem  # noqa: E402
from rdkit.Chem import Descriptors, Lipinski, Crippen, FilterCatalog  # noqa: E402
from rdkit.Chem.FilterCatalog import FilterCatalogParams  # noqa: E402

GOAL = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts"
OUT = os.path.join(GOAL, "hidden_files/dock-HP-225-7E1W-2026-12-16.json")
CACHE = os.path.join(os.path.dirname(D.__file__), "data", "pdb_cache")

COMPOUNDS = [
    ("telacebec (Q203, reference)", 68234908,
     "CCC1=C(N2C=C(C=CC2=N1)Cl)C(=O)NCC3=CC=C(C=C3)N4CCC(CC4)C5=CC=C(C=C5)OC(F)(F)F"),
    ("TB47", 122188597,
     "CC1=NN2C=CC(=CC2=C1C(=O)NCC3=CC=C(C=C3)N4CCC(CC4)C5=CC=C(C=C5)OC(F)(F)F)OC"),
    ("bedaquiline (control, ATP synthase)", 5388906,
     "CN(C)CCC(C1=CC=CC2=CC=CC=C21)(C(C3=CC=CC=C3)C4=C(N=C5C=CC(=CC5=C4)Br)OC)O"),
    ("clofazimine (control, non-QcrB)", 2794,
     "CC(C)N=C1C=C2C(=NC3=CC=CC=C3N2C4=CC=C(C=C4)Cl)C=C1NC5=CC=C(C=C5)Cl"),
    ("isoniazid (control, InhA)", 3767, "C1=CN=CC=C1C(=O)NN"),
]


def centroid(xs):
    return [sum(c[i] for c in xs) / len(xs) for i in range(3)]


def audit(pdb_path):
    groups, prot = defaultdict(list), []
    for line in open(pdb_path):
        if line.startswith("HETATM"):
            res = (line[17:20].strip(), line[21], line[22:26].strip())
            groups[res].append(tuple(float(line[i:j]) for i, j in
                                     [(30, 38), (38, 46), (46, 54)]))
        elif line.startswith("ATOM"):
            prot.append((line[17:20].strip(), line[21], line[22:26].strip(),
                         tuple(float(line[i:j]) for i, j in
                               [(30, 38), (38, 46), (46, 54)])))
    stock = D._ligand_center(pdb_path)
    huu = groups[("HUU", "B", "611")]
    centre = centroid(huu)
    near = sorted({f"{r}{c}{n}" for r, c, n, p in prot
                   if min(math.dist(p, x) for x in huu) <= 4.5})
    biggest = sorted(groups.items(), key=lambda kv: -len(kv[1]))[:5]
    return {
        "stock_ligand_center_pick": [round(x, 2) for x in stock],
        "stock_pick_is": "cardiolipin CDL (95 atoms) - WRONG, lipid not in _CENTRE_EXCLUDE",
        "huu_chainB_centroid": [round(x, 3) for x in centre],
        "huu_atom_count": len(huu),
        "distance_stock_pick_to_huu_A": round(math.dist(stock, centre), 2),
        "largest_hetatm_groups": [[list(k), len(v)] for k, v in biggest],
        "residues_within_4.5A_of_huu": near,
    }, centre


def trimmed_receptor(pdb_path):
    dest = os.path.join(CACHE, "7E1WABC.pdb")
    with open(pdb_path) as f, open(dest, "w") as out:
        for line in f:
            if line.startswith("ATOM") and line[21] in "ABC":
                out.write(line)
        out.write("END\n")
    rec = os.path.join(CACHE, "7E1WABC_rec.pdbqt")
    if os.path.exists(rec):
        os.remove(rec)
    D._prep_receptor(dest, rec)
    return rec


def dock_keep_pose(smiles, rec_pdbqt, centre, tag):
    lig = os.path.join(CACHE, f"lig_hp225_{tag}.pdbqt")
    outp = os.path.join(CACHE, f"out_hp225_{tag}.pdbqt")
    D._prep_ligand(smiles, lig)
    cmd = [D._vina_binary(), "--receptor", rec_pdbqt, "--ligand", lig,
           "--center_x", str(centre[0]), "--center_y", str(centre[1]),
           "--center_z", str(centre[2]), "--size_x", "22.5",
           "--size_y", "22.5", "--size_z", "22.5",
           "--exhaustiveness", "8", "--num_modes", "3", "--out", outp]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
    if r.returncode != 0:
        return {"ok": False, "error": (r.stderr or "")[:300]}
    affs, in_table = [], False
    for line in (r.stdout or "").splitlines():
        if "-----+------------" in line:
            in_table = True
            continue
        if in_table:
            p = line.split()
            if len(p) >= 2 and p[0].isdigit():
                affs.append(float(p[1]))
            elif line.strip().startswith("Writing"):
                break
    # best-pose centroid from first MODEL in out pdbqt
    coords, in_model = [], False
    for line in open(outp):
        if line.startswith("MODEL 1"):
            in_model = True
        elif line.startswith("ENDMDL") and in_model:
            break
        elif in_model and line.startswith(("ATOM", "HETATM")):
            coords.append(tuple(float(line[i:j]) for i, j in
                                [(30, 38), (38, 46), (46, 54)]))
    pose_c = centroid(coords) if coords else None
    return {"ok": True, "affinity_kcal_mol": round(affs[0], 2),
            "poses": [round(a, 2) for a in affs],
            "best_pose_centroid": [round(x, 2) for x in pose_c] if pose_c else None,
            "best_pose_centroid_dist_to_huu_A":
                round(math.dist(pose_c, centre), 2) if pose_c else None}


def descriptors(smiles):
    m = Chem.MolFromSmiles(smiles)
    params = FilterCatalogParams()
    params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_A)
    params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_B)
    params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_C)
    cat = FilterCatalog.FilterCatalog(params)
    pains = [e.GetDescription() for e in cat.GetMatches(m)]
    return {"mw": round(Descriptors.MolWt(m), 2),
            "logp": round(Crippen.MolLogP(m), 2),
            "hbd": Lipinski.NumHDonors(m), "hba": Lipinski.NumHAcceptors(m),
            "rotatable": Lipinski.NumRotatableBonds(m),
            "lipinski_violations": sum([Descriptors.MolWt(m) > 500,
                                        Crippen.MolLogP(m) > 5,
                                        Lipinski.NumHDonors(m) > 5,
                                        Lipinski.NumHAcceptors(m) > 10]),
            "pains": pains if pains else "clean"}


def main():
    pdb = D._pdb_path("7E1W")
    aud, centre = audit(pdb)
    print("AUDIT:", json.dumps(aud, indent=1), flush=True)
    rec = trimmed_receptor(pdb)
    print("RECEPTOR:", rec, flush=True)
    results = []
    for i, (label, cid, smi) in enumerate(COMPOUNDS):
        r = dock_keep_pose(smi, rec, centre, i)
        r.update({"label": label, "pubchem_cid": cid, "smiles": smi,
                  "descriptors": descriptors(smi)})
        results.append(r)
        print("DOCK:", label, r.get("affinity_kcal_mol"), r.get("poses"),
              "pose_dist", r.get("best_pose_centroid_dist_to_huu_A"), flush=True)
    out = {"ok": True, "topic": "HP-225 Mtb QcrB / telacebec",
           "structure": "PDB 7E1W cryo-EM 2.67 A, Mtb complex III + "
                        "M. smegmatis complex IV hybrid, Q203 (HUU) bound",
           "centre": [round(x, 3) for x in centre], "box_size": 22.5,
           "exhaustiveness": 8, "audit": aud, "results": results,
           "faults": ["stock picker X-ray-only -> no_pdb_found (false negative)",
                      "ChEMBL 0 targets/bioactivities for P9WP37",
                      "stock _ligand_center picks cardiolipin CDL, not HUU"]}
    json.dump(out, open(OUT, "w"), indent=1)
    print("SAVED:", OUT, flush=True)


if __name__ == "__main__":
    main()
