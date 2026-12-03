"""HP-153 PPAR-alpha redock/benchmark: the pipeline's ChEMBL step returned
no_data (target unresolved, 'n/a') and docked only the QUERY fenofibrate
(-7.56 on 6KAX, a fatty-acid-bound structure). Manual benchmark of four
PPAR-alpha agonists with reporter-gene EC50s from one comparative table
(BenchChem PPAR-alpha agonist guide, Table 2; values trace to the primary
literature and are cross-checked where a second assay exists):
  pemafibrate    EC50 1 nM
  GW7647         EC50 6 nM (HEK293T)
  WY-14643       EC50 5,000 nM (human)
  fenofibric acid EC50 30,000 nM (HepG2; GAL4-hPPARalpha 9,470 nM as a
                  second measurement — both far above the others, rank unchanged)
Fenofibrate itself is a PRODRUG (isopropyl ester); the active species is
fenofibric acid, which is what is ranked. Fenofibrate is docked as well
for comparison with the pipeline's 6KAX score, but is NOT ranked.
All SMILES verified live in PubChem, 2026-12-03.
Structures (Kamata et al., iScience 2020, PMID 33205029):
  6KB2 PPAR-alpha LBD + Wy14643, 1.95 A (fibrate-bound; WY-14643 re-dock control)
  6KB3 PPAR-alpha LBD + GW7647, 1.45 A (GW7647 re-dock control)
Centres via dock._ligand_center (audited pick), box 22.5 A, exhaustiveness 8.
"""
import json
import sys
from collections import defaultdict

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from app.discovery import chem as C

COMPOUNDS = {
    # label: (smiles, pubchem_cid, pparalpha_ec50_nM or None, source)
    "pemafibrate": ("CCC(C(=O)O)OC1=CC=CC(=C1)CN(CCCOC2=CC=C(C=C2)OC)C3=NC4=CC=CC=C4O3",
                    11526038, 1, "Reporter EC50 1 nM (PPAR-alpha agonist guide, Table 2)"),
    "GW7647": ("CC(C)(C(=O)O)SC1=CC=C(C=C1)CCN(CCCCC2CCCCC2)C(=O)NC3CCCCC3",
               3392731, 6, "Reporter EC50 6 nM, HEK293T (Table 2)"),
    "WY-14643": ("CC1=C(C(=CC=C1)NC2=CC(=NC(=N2)SCC(=O)O)Cl)C",
                 5694, 5000, "Reporter EC50 5,000 nM, human (Table 2)"),
    "fenofibric acid": ("CC(C)(C(=O)O)OC1=CC=C(C=C1)C(=O)C2=CC=C(C=C2)Cl",
                        64929, 30000, "Reporter EC50 30,000 nM, HepG2 (Table 2); GAL4 9,470 nM"),
    "fenofibrate": ("CC(C)OC(=O)C(C)(C)OC1=CC=C(C=C1)C(=O)C2=CC=C(C=C2)Cl",
                    3339, None, "Prodrug of fenofibric acid; docked for comparison, not ranked"),
}

STRUCTURES = {
    "6KB2": {"resolution": 1.95,
             "title": "Human PPAR-alpha LBD + Wy14643 (Kamata 2020)"},
    "6KB3": {"resolution": 1.45,
             "title": "Human PPAR-alpha LBD + GW7647 (Kamata 2020)"},
}

OUT = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-153-2026-12-03-redock.json"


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
        for label, (smi, cid, ec50, src) in COMPOUNDS.items():
            r = D.dock(smi, pdb_id, center, box_size=22.5)
            r["label"] = label
            r["pdb_id"] = pdb_id
            r["pubchem_cid"] = cid
            r["pparalpha_ec50_nM"] = ec50
            r["ec50_source"] = src
            r["pains"] = C.pains(smi)
            print(f"  DOCK {pdb_id}: {label} {r.get('affinity_kcal_mol')} "
                  f"poses={r.get('poses')} pains={r['pains'] or 'clean'}", flush=True)
            report["results"].append(r)
    json.dump(report, open(OUT, "w"), indent=1)
    print("SAVED:", OUT)


if __name__ == "__main__":
    main()
