"""HP-194 Cav1.2 (CACNA1C) redock/benchmark: the pipeline resolved UniProt
Q13936 correctly but its ChEMBL step returned no_data (target 'n/a') and
its docking step SKIPPED (no PDB structure found; the one candidate it
found, 5V2Q, is the Cav-beta2a/AID complex, not the pore/DHP site).
Manual benchmark from the literature instead.
Compounds (all SMILES verified live in PubChem, 2026-12-03; IC50s from ONE
comparative table - a Dec 2025 preprint, Table 1, BindingDB-derived values;
the preprint is NOT peer-reviewed and the table is flagged as such):
  isradipine  CID 3784  IC50 13 nM
  nifedipine  CID 4485  IC50 22 nM
  amlodipine  CID 2162  IC50 57 nM (cross-checked: Hockerman et al. 2011,
              Eur J Pharmacol 670:105-113, closed Cav1.2 IC50 57 nM - exact match)
  nisoldipine CID 4499  IC50 66 nM
  nicardipine CID 4474  IC50 194 nM (DISCREPANCY: Hockerman 2011 reports
              closed Cav1.2 IC50 60 nM for nicardipine; the preprint's 194 nM
              is from a different assay condition. The benchmark uses the
              preprint table as ONE consistent source and footnotes the
              alternative value, which would reorder nicardipine/nisoldipine.)
Structures:
  8WE8 human Cav1.2 + amlodipine (+ calciseptine, pinaverium), cryo-EM
       2.9 A. CENTRE WARNING: the pipeline's _ligand_center picks PT5
       (chain A 2307, 63 atoms) - a membrane phospholipid, NOT the drug.
       The correct centre is 6UB = amlodipine (chain A 2309, 28 atoms,
       C20H25ClN2O5, verified via RCSB chemcomp), centroid
       (150.39, 168.14, 151.41). Centred on 6UB explicitly, by residue name.
       Amlodipine is both the re-dock control and a ranked compound.
  8HMB human Cav1.2 + benidipine, cryo-EM 3.3 A. Deposited as mmCIF only
       (no PDB-format file on files.rcsb.org); converted CIF->PDB with
       gemmi 0.7.5 into the pdb_cache. The benidipine residue is A1AC8 in
       the CIF (non-polymer entity 6), truncated to A1A in PDB format
       (chain D 2311, 37 atoms = benidipine's 37 heavy atoms, C28H31N3O6),
       centroid (167.03, 164.69, 154.11). Centred on A1A explicitly.
       Benidipine is the re-dock control (no verified Cav1.2 IC50, not ranked).
Box 22.5 A, exhaustiveness 8. Note: DHP block is state-dependent (stronger
on inactivated channels); the structures are single conformations, so the
benchmark tests closed/inactivated-state ranking only in the loosest sense.
"""
import json
import sys
from collections import defaultdict

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from app.discovery import chem as C

COMPOUNDS = {
    # label: (smiles, pubchem_cid, cav12_ic50_nM, source)
    "isradipine": ("CC1=C(C(C(=C(N1)C)C(=O)OC(C)C)C2=CC=CC3=NON=C32)C(=O)OC",
                   3784, 13, "Preprint Table 1 (Dec 2025), BindingDB-derived"),
    "nifedipine": ("CC1=C(C(C(=C(N1)C)C(=O)OC)C2=CC=CC=C2[N+](=O)[O-])C(=O)OC",
                   4485, 22, "Preprint Table 1 (Dec 2025), BindingDB-derived"),
    "amlodipine": ("CCOC(=O)C1=C(NC(=C(C1C2=CC=CC=C2Cl)C(=O)OC)C)COCCN",
                   2162, 57, "Preprint Table 1; cross-checked Hockerman 2011, 57 nM"),
    "nisoldipine": ("CC1=C(C(C(=C(N1)C)C(=O)OCC(C)C)C2=CC=CC=C2[N+](=O)[O-])C(=O)OC",
                    4499, 66, "Preprint Table 1 (Dec 2025), BindingDB-derived"),
    "nicardipine": ("CC1=C(C(C(=C(N1)C)C(=O)OCCN(C)CC2=CC=CC=C2)C3=CC(=CC=C3)[N+](=O)[O-])C(=O)OC",
                    4474, 194, "Preprint Table 1; Hockerman 2011 reports 60 nM (see header)"),
}

# (pdb_id, residue_name, chain, resnum, title, resolution, method)
STRUCTURES = [
    ("8WE8", "6UB", "A", "2309", "Human Cav1.2 + amlodipine (calciseptine/pinaverium also present)", 2.9, "cryo-EM"),
    ("8HMB", "A1A", "D", "2311", "Human Cav1.2 + benidipine (CIF converted to PDB with gemmi)", 3.3, "cryo-EM"),
]

CONTROL = ("benidipine", "CC1=C(C(C(=C(N1)C)C(=O)OC2CCCN(C2)CC3=CC=CC=C3)C4=CC(=CC=C4)[N+](=O)[O-])C(=O)OC", 656668, "8HMB co-crystallised ligand; control re-dock only, no verified Cav1.2 IC50")

OUT = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-194-2026-12-03-redock.json"


def residue_centroid(pdb_path, resname, chain, resnum):
    atoms = []
    with open(pdb_path) as f:
        for line in f:
            if line.startswith("HETATM") and line[17:20].strip() == resname \
                    and line[21].strip() == chain and line[22:26].strip() == resnum:
                atoms.append((float(line[30:38]), float(line[38:46]), float(line[46:54])))
    assert atoms, f"residue {resname} {chain} {resnum} not found in {pdb_path}"
    n = len(atoms)
    return [round(sum(c[i] for c in atoms) / n, 2) for i in range(3)], n


def hetatm_groups(pdb_path):
    groups = defaultdict(list)
    with open(pdb_path) as f:
        for line in f:
            if line.startswith("HETATM"):
                res = (line[17:20].strip(), line[21].strip(), line[22:26].strip())
                groups[res].append((float(line[30:38]), float(line[38:46]), float(line[46:54])))
    return groups


def main():
    report = {"structures": {}, "results": []}
    for pdb_id, resname, chain, resnum, title, res, method in STRUCTURES:
        path = D._pdb_path(pdb_id)
        groups = hetatm_groups(path)
        print(f"== {pdb_id} HETATM groups (non-HOH, non-NAG) ==", flush=True)
        for r, atoms in groups.items():
            if r[0] not in ("HOH", "NAG"):
                print(f"   {r} n={len(atoms)}", flush=True)
        center, n = residue_centroid(path, resname, chain, resnum)
        print(f"== {pdb_id} centre on {resname} {chain} {resnum} ({n} atoms): {center}", flush=True)
        print(f"   NOTE _ligand_center would give: {D._ligand_center(path)}", flush=True)
        report["structures"][pdb_id] = {"center": center, "ligand_residue": [resname, chain, resnum],
                                        "n_atoms": n, "resolution": res, "method": method, "title": title}
        todo = list(COMPOUNDS.items())
        if pdb_id == "8HMB":
            todo.append((CONTROL[0], (CONTROL[1], CONTROL[2], None, CONTROL[3])))
        for label, (smi, cid, ic50, src) in todo:
            r = D.dock(smi, pdb_id, center, box_size=22.5)
            r["label"] = label
            r["pdb_id"] = pdb_id
            r["pubchem_cid"] = cid
            r["cav12_ic50_nM"] = ic50
            r["ic50_source"] = src
            r["pains"] = C.pains(smi)
            print(f"  DOCK {pdb_id}: {label} {r.get('affinity_kcal_mol')} "
                  f"poses={r.get('poses')} pains={r['pains'] or 'clean'}", flush=True)
            report["results"].append(r)
    json.dump(report, open(OUT, "w"), indent=1)
    print("SAVED:", OUT)


if __name__ == "__main__":
    main()
