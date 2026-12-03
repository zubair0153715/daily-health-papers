"""HP-182 FGFR3 redock/benchmark: the pipeline's ChEMBL step returned
no_data for CHEMBL2742 (ChEMBL API 500s, verified live 2026-12-03), so
only the QUERY (erdafitinib) was docked. Manual benchmark of six FGFR
inhibitors with literature-verified FGFR3 IC50s (Perera 2017; Guagnano
2011; Liu pemigatinib; Sootome 2020; Hall 2016; Grunewald 2019 — values
cross-checked in the Frontiers/Cancers review tables, 2026-12-03):
  erdafitinib 3.0 nM, pemigatinib 1.0 nM, infigratinib 1.0 nM,
  futibatinib 1.6 nM, derazantinib 4.5 nM, rogaratinib 9.2 nM.
SMILES from PubChem PUG REST (live, 2026-12-03), CIDs recorded.
Structure: 8UDU, human FGFR3 kinase domain co-crystal, 1.74 A.
Centre: dock._ligand_center (audited pick), box 22.5 A, exhaustiveness 8.
NOTE: futibatinib is a covalent FGFR inhibitor (acrylamide warhead);
rigid Vina docking scores only its non-covalent pose — stated in the paper.
"""
import json
import sys
from collections import defaultdict

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D

COMPOUNDS = {
    # label: (smiles, pubchem_cid, fgfr3_ic50_nM, source)
    "erdafitinib": ("CC(C)NCCN(C1=CC2=NC(=CN=C2C=C1)C3=CN(N=C3)C)C4=CC(=CC(=C4)OC)OC",
                    67462786, 3.0, "Perera et al., Mol Cancer Ther 2017"),
    "pemigatinib": ("CCN1C2=C3C=C(NC3=NC=C2CN(C1=O)C4=C(C(=CC(=C4F)OC)OC)F)CN5CCOCC5",
                    86705695, 1.0, "Liu et al. / Cancers 2021 review table"),
    "infigratinib": ("CCN1CCN(CC1)C2=CC=C(C=C2)NC3=CC(=NC=N3)N(C)C(=O)NC4=C(C(=CC(=C4Cl)OC)OC)Cl",
                     53235510, 1.0, "Guagnano et al., J Med Chem 2011"),
    "futibatinib": ("COC1=CC(=CC(=C1)C#CC2=NN(C3=NC=NC(=C23)N)C4CCN(C4)C(=O)C=C)OC",
                    71621331, 1.6, "Sootome et al. 2020"),
    "derazantinib": ("COCCNCCC1=CC(=CC=C1)NC2=NC=C3CC(C4=CC=CC=C4C3=N2)C5=CC=CC=C5F",
                     46834118, 4.5, "Hall et al. 2016"),
    "rogaratinib": ("CC1=CC2=C(C(=C1)OC)SC(=C2)C3=C4C(=NC=NN4C(=C3COC)CN5CCNC(=O)C5)N",
                     71611869, 9.2, "Grunewald et al. 2019"),
}

PDB = "8UDU"
OUT = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-182-2026-12-03-redock.json"


def hetatm_groups(pdb_path):
    groups = defaultdict(list)
    with open(pdb_path) as f:
        for line in f:
            if line.startswith("HETATM"):
                res = (line[17:20].strip(), line[21].strip(), line[22:26].strip())
                groups[res].append((float(line[30:38]), float(line[38:46]), float(line[46:54])))
    return groups


def centroid(atoms):
    n = len(atoms)
    return [round(sum(c[i] for c in atoms) / n, 2) for i in range(3)]


def main():
    path = D._pdb_path(PDB)
    groups = hetatm_groups(path)
    print(f"== {PDB} HETATM groups ==", flush=True)
    for res, atoms in groups.items():
        print(f"   {res} n={len(atoms)} centroid={centroid(atoms)}", flush=True)
    center = D._ligand_center(path)
    print(f"== {PDB} audited centre: {center}", flush=True)
    picked = None
    for res, atoms in groups.items():
        if centroid(atoms) == [round(c, 2) for c in center]:
            picked = {"residue": res, "n_atoms": len(atoms)}
    print(f"   picked group: {picked}", flush=True)
    report = {"pdb_id": PDB, "resolution": 1.74,
              "title": "X-RAY co-crystal structure of human FGFR3 and Compound 17",
              "center": center, "picked_group": picked,
              "groups": {str(k): len(v) for k, v in groups.items()},
              "results": []}
    for label, (smi, cid, ic50, src) in COMPOUNDS.items():
        r = D.dock(smi, PDB, center, box_size=22.5)
        r["label"] = label
        r["pubchem_cid"] = cid
        r["fgfr3_ic50_nM"] = ic50
        r["ic50_source"] = src
        print(f"  DOCK: {label} {r.get('affinity_kcal_mol')} poses={r.get('poses')}",
              flush=True)
        report["results"].append(r)
    report["results"].sort(key=lambda x: x.get("affinity_kcal_mol", 999))
    json.dump(report, open(OUT, "w"), indent=1)
    print("SAVED:", OUT)


if __name__ == "__main__":
    main()
