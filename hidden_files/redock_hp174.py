"""HP-174 TgCDPK1 redock/benchmark: the pipeline's ChEMBL step resolved to
the WRONG target (CHEMBL2074, human maltase-glucoamylase — same failure as
HP-119) and was killed before docking its wrong leads. ChEMBL API returned
HTTP 500 for every TgCDPK1 target/molecule query on 2026-12-03, so the
benchmark is built from the primary literature instead.
Compounds (all SMILES verified live in PubChem, 2026-12-03):
  NA-PP1  CID 4877    TgCDPK1 IC50 989 nM (Ojo 2010 Table 2); 1600 nM (Murphy 2010 Fig 1a)
  NA-PP2  CID 5059890 TgCDPK1 IC50 18 nM (Ojo 2010 Table 2); 15 nM (Murphy 2010 Fig 1a)
  NM-PP1  CID 24864847 TgCDPK1 IC50 66 nM (Ojo 2010 Table 2); 130 nM (Murphy 2010 Fig 1a)
  WHI-P180 CID 5687   co-crystallised ligand of 3NYV; no published TgCDPK1 IC50
                       (control re-dock only, not ranked)
All three IC50s from ONE assay (Ojo 2010, KinaseGlo, 20 nM enzyme, 10 uM ATP).
Structures: 3NYV (TgCDPK1 + WHI-P180, 1.88 A, pipeline pick) and 3I7B
(TgCDPK1 + NM-PP1, 1.99 A, BKI-bound sensitivity check). Centres via
dock._ligand_center (audited pick), box 22.5 A, exhaustiveness 8.
BKI-1294 (the topic's reference drug; enzyme IC50 3 nM, cell EC50 140 nM)
could NOT be docked: no verified structure exists for it in PubChem or
ChEMBL under that name (PubChem 404, ChEMBL HTTP 500). Stated in the paper.
"""
import json
import sys
from collections import defaultdict

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from app.discovery import chem as C

COMPOUNDS = {
    # label: (smiles, pubchem_cid, tgcdpk1_ic50_nM or None, source)
    "NA-PP1": ("CC(C)(C)N1C2=NC=NC(=C2C(=N1)C3=CC=CC4=CC=CC=C43)N",
               4877, 989, "Ojo et al., Nat Struct Mol Biol 2010, Table 2"),
    "NA-PP2": ("CC(C)(C)N1C2=NC=NC(=C2C(=N1)C3=CC4=CC=CC=C4C=C3)N",
               5059890, 18, "Ojo et al., Nat Struct Mol Biol 2010, Table 2"),
    "NM-PP1": ("CC(C)N1C2=NC=NC(=C2C(=N1)CC3=CC=CC4=CC=CC=C43)N",
               24864847, 66, "Ojo et al., Nat Struct Mol Biol 2010, Table 2"),
    "WHI-P180": ("COC1=C(C=C2C(=C1)C(=NC=N2)NC3=CC(=CC=C3)O)OC",
                 5687, None, "3NYV co-crystallised ligand; control re-dock only"),
}

STRUCTURES = {
    "3NYV": {"resolution": 1.88,
             "title": "TgCDPK1 in complex with non-specific inhibitor WHI-P180"},
    "3I7B": {"resolution": 1.99,
             "title": "TgCDPK1 in complex with bumped kinase inhibitor NM-PP1"},
}

OUT = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-174-2026-12-03-redock.json"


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
    report = {"structures": {}, "results": []}
    for pdb_id, meta in STRUCTURES.items():
        path = D._pdb_path(pdb_id)
        groups = hetatm_groups(path)
        print(f"== {pdb_id} HETATM groups ==", flush=True)
        for res, atoms in groups.items():
            if res[0] not in ("HOH",):
                print(f"   {res} n={len(atoms)} centroid={centroid(atoms)}", flush=True)
        center = D._ligand_center(path)
        print(f"== {pdb_id} audited centre: {center}", flush=True)
        picked = None
        for res, atoms in groups.items():
            if centroid(atoms) == [round(c, 2) for c in center]:
                picked = {"residue": res, "n_atoms": len(atoms)}
        print(f"   picked group: {picked}", flush=True)
        report["structures"][pdb_id] = {"center": center, "picked_group": picked,
                                        "resolution": meta["resolution"],
                                        "title": meta["title"]}
        for label, (smi, cid, ic50, src) in COMPOUNDS.items():
            r = D.dock(smi, pdb_id, center, box_size=22.5)
            r["label"] = label
            r["pdb_id"] = pdb_id
            r["pubchem_cid"] = cid
            r["tgcdpk1_ic50_nM"] = ic50
            r["ic50_source"] = src
            r["pains"] = C.pains(smi)
            print(f"  DOCK {pdb_id}: {label} {r.get('affinity_kcal_mol')} "
                  f"poses={r.get('poses')} pains={r['pains'] or 'clean'}", flush=True)
            report["results"].append(r)
    json.dump(report, open(OUT, "w"), indent=1)
    print("SAVED:", OUT)


if __name__ == "__main__":
    main()
