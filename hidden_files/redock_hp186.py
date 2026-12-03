"""HP-186 SARS-CoV-2 nsp12 RdRp redock/benchmark: the pipeline's ChEMBL
step resolved to the WRONG target (CHEMBL2074, human maltase-glucoamylase
- the same wrong-target failure as HP-174/HP-119) and returned 55
bioactivities / 26 leads for that human enzyme, which are meaningless for
nsp12; its docking step then SKIPPED (no PDB structure found for the
polyprotein accession P0DTD1), and the run hung after printing LEADS: 26
and was killed. The benchmark is built from the primary literature instead.
Compounds (all SMILES verified live in PubChem, 2026-12-03; EC50s from ONE
assay - Wang et al. 2020, Cell Res, Vero E6, same paper, same cells):
  remdesivir  CID 121304016 EC50 0.77 uM
  favipiravir CID 492405    EC50 61.88 uM
  ribavirin   CID 37542     EC50 109.50 uM
All three are PRODRUGS (activated to triphosphates intracellularly); the
docked species are the prodrugs, stated honestly in the paper. Chloroquine
(also in Wang 2020, EC50 1.13 uM) is NOT docked: it is not an RdRp inhibitor
(it acts on endosomal entry), so including it would test the wrong target.
Structures (Yin et al. 2020, Science):
  7BV2 nsp12-nsp7-nsp8 + template-primer RNA + remdesivir triphosphate,
       cryo-EM 2.5 A. Centre via dock._ligand_center on F86 (RTP, 24 atoms).
  6M71 nsp12-nsp7-nsp8 apo, cryo-EM 2.9 A. NO HETATM ligand, so the centre
       is the centroid of the catalytic aspartates Asp760/Asp761 (chain A,
       16 atoms, centroid 114.44, 113.70, 122.92) - a deliberate, documented
       choice (the catalytic site is unambiguous), NOT a hand-rolled HETATM
       pick among competing groups (there are no HETATM groups to pick).
Box 22.5 A, exhaustiveness 8.
"""
import json
import sys
from collections import defaultdict

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from app.discovery import chem as C

COMPOUNDS = {
    # label: (smiles, pubchem_cid, vero_e6_ec50_uM, source)
    "remdesivir": ("CCC(CC)COC(=O)C(C)NP(=O)(OCC1C(C(C(O1)(C#N)C2=CC=C3N2N=CN=C3N)O)O)OC4=CC=CC=C4",
                   121304016, 0.77, "Wang et al., Cell Res 2020, Vero E6 EC50"),
    "favipiravir": ("C1=C(N=C(C(=O)N1)C(=O)N)F",
                    492405, 61.88, "Wang et al., Cell Res 2020, Vero E6 EC50"),
    "ribavirin": ("C1=NC(=NN1C2C(C(C(O2)CO)O)O)C(=O)N",
                  37542, 109.50, "Wang et al., Cell Res 2020, Vero E6 EC50"),
}

OUT = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-186-2026-12-03-redock.json"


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


def catalytic_centre_6m71(pdb_path):
    atoms = []
    with open(pdb_path) as f:
        for line in f:
            if (line.startswith("ATOM") and line[17:20].strip() == "ASP"
                    and line[21].strip() == "A" and line[22:26].strip() in ("760", "761")):
                atoms.append((float(line[30:38]), float(line[38:46]), float(line[46:54])))
    assert len(atoms) == 16, f"expected 16 Asp760/761 atoms, got {len(atoms)}"
    return centroid(atoms)


def main():
    report = {"structures": {}, "results": []}
    # 7BV2: centre on the co-crystallised remdesivir triphosphate (F86)
    path = D._pdb_path("7BV2")
    groups = hetatm_groups(path)
    print("== 7BV2 HETATM groups ==", flush=True)
    for res, atoms in groups.items():
        if res[0] not in ("HOH",):
            print(f"   {res} n={len(atoms)} centroid={centroid(atoms)}", flush=True)
    center = D._ligand_center(path)
    print(f"== 7BV2 audited centre: {center}", flush=True)
    picked = None
    for res, atoms in groups.items():
        if centroid(atoms) == [round(c, 2) for c in center]:
            picked = {"residue": res, "n_atoms": len(atoms)}
    print(f"   picked group: {picked}", flush=True)
    report["structures"]["7BV2"] = {"center": center, "picked_group": picked,
                                    "resolution": 2.5, "method": "cryo-EM",
                                    "title": "nsp12-nsp7-nsp8 + RNA + remdesivir triphosphate (Yin 2020)"}
    for label, (smi, cid, ec50, src) in COMPOUNDS.items():
        r = D.dock(smi, "7BV2", center, box_size=22.5)
        r["label"] = label
        r["pdb_id"] = "7BV2"
        r["pubchem_cid"] = cid
        r["vero_e6_ec50_uM"] = ec50
        r["ec50_source"] = src
        r["pains"] = C.pains(smi)
        print(f"  DOCK 7BV2: {label} {r.get('affinity_kcal_mol')} "
              f"poses={r.get('poses')} pains={r['pains'] or 'clean'}", flush=True)
        report["results"].append(r)
    # 6M71: apo; centre on catalytic Asp760/Asp761
    path = D._pdb_path("6M71")
    center = catalytic_centre_6m71(path)
    print(f"== 6M71 catalytic centre (Asp760/Asp761, chain A): {center}", flush=True)
    report["structures"]["6M71"] = {"center": center, "picked_group": "Asp760/Asp761 chain A (catalytic aspartates, 16 atoms)",
                                    "resolution": 2.9, "method": "cryo-EM",
                                    "title": "nsp12-nsp7-nsp8 apo (Gao 2020)"}
    for label, (smi, cid, ec50, src) in COMPOUNDS.items():
        r = D.dock(smi, "6M71", center, box_size=22.5)
        r["label"] = label
        r["pdb_id"] = "6M71"
        r["pubchem_cid"] = cid
        r["vero_e6_ec50_uM"] = ec50
        r["ec50_source"] = src
        r["pains"] = C.pains(smi)
        print(f"  DOCK 6M71: {label} {r.get('affinity_kcal_mol')} "
              f"poses={r.get('poses')} pains={r['pains'] or 'clean'}", flush=True)
        report["results"].append(r)
    json.dump(report, open(OUT, "w"), indent=1)
    print("SAVED:", OUT)


if __name__ == "__main__":
    main()
