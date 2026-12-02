"""NSP13 helicase benchmark for HP-134 (SARS-CoV-2).

AUDIT: the standard ChEMBL route is a dead end for this topic.
ChEMBL target CHEMBL4523582 (Replicase polyprotein 1ab) has 4,689
bioactivities with pChEMBL >= 5, but the first records are all
3CL-Pro (Mpro) protease assays — the polyprotein target lumps Mpro,
PLpro, RdRp and NSP13 activities together, so a pipeline run would
dock Mpro inhibitors on an NSP13 structure. No NSP13-specific
ChEMBL target exists. The honest paper is a same-assay benchmark
instead: six inhibitors whose IC50s were all measured in ONE assay
(Inniss et al. 2024, SLAS Discov 29:100145, FRET dsRNA unwinding,
tag-free recombinant SARS-CoV-2 nsp13), docked on PDB 9I53
(NSP13 in complex with ATP, X-ray, 1.92 A, Kloskowski et al. 2025),
grid centred on the co-crystallised ATP. SMILES are fetched live
from PubChem by name — never hand-written.

Caveat, stated in the paper: the ATPase site is the nucleotide
site, not a proven inhibitor pocket — punicalagin is reported as an
allosteric inhibitor (Lu et al.) and SSYA10-001's binding site is
unresolved, so a good Vina score at the ATPase site is a docking
result, not evidence of the true binding mode. The ATP centroid is
computed explicitly (ATP is in dock._COFACTORS, so _ligand_center
would exclude it and fall back to the MES buffer).

PUNICALAGIN EXCLUSION (second run): the first run docked
punicalagin (IC50 0.097 uM, the most potent compound) but Vina did
not return a pose within the 30-minute timeout — the ligand is
~1084 Da with ~25 rotatable bonds — and RDKit flags it PAINS.
It is excluded from the docked set and reported as such; the
benchmark is the remaining five compounds (0.64–15.6 uM, 24-fold).
PubChem name lookups flap intermittently through this VM's proxy
(the first run lost all five lookups after punicalagin, then the
same calls worked minutes later), so lookups retry 3 times.
"""
import json
import sys
import time

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from app.discovery import sources as S
from app.discovery import chem as C

BASE = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts"
OUT = BASE + "/hidden_files/dock-HP-134-2026-12-02.json"

# name, IC50 (uM) in the Inniss et al. 2024 FRET dsRNA unwinding assay
# (punicalagin 0.097 uM excluded: Vina 30-min timeout + PAINS alert)
INHIBITORS = [
    ("SSYA10-001", 0.64),
    ("scutellarein", 3.0),
    ("cepharanthine", 4.5),
    ("myricetin", 11.0),
    ("baicalein", 15.6),
]


def pubchem_retry(name, tries=3):
    for i in range(tries):
        try:
            pc = S.pubchem_by_name(name)
            if pc.get("ok") and pc.get("data"):
                return pc
        except Exception as e:
            print(f"PUBCHEM retry {i+1} {name}: {e}", flush=True)
        time.sleep(5)
    return {"ok": False}


def atp_center(pdb_path):
    """Centroid of the ATP in the catalytic ATPase site: chain A, residue 704.

    9I53 contains THREE ATP molecules and averaging them lands the grid
    in empty space (the first version of this script did exactly that and
    was killed before any ligand finished). The three ATPs are:
      A704 — P-loop ATPase site (within 5 A: Gly285-Thr286-Gly287-Lys288-
             Ser289 Walker A motif, Lys320, Arg442/443, Glu540)
      A707 — secondary site (Thr250, Gly251, Tyr253, Ser301, Lys394 only)
      B704 — chain B copy of the P-loop site
    Centre on A704 only. Kloskowski et al. (2025) warn crystal packing
    influences the nucleotide-binding site — stated in the paper.
    """
    atoms = []
    with open(pdb_path) as f:
        for line in f:
            if (line.startswith("HETATM") and line[17:20].strip() == "ATP"
                    and line[21].strip() == "A" and line[22:26].strip() == "704"):
                atoms.append((float(line[30:38]), float(line[38:46]), float(line[46:54])))
    assert len(atoms) == 31, f"ATP A704 atom count wrong: {len(atoms)}"
    n = len(atoms)
    print("ATP A704 atoms:", n, flush=True)
    return [sum(c[i] for c in atoms) / n for i in range(3)]


pdb_path = D._pdb_path("9I53")
center = atp_center(pdb_path)
print("CENTER 9I53 (ATP chain A res 704, P-loop ATPase site):", center, flush=True)

results = []
compounds = []
for name, ic50_um in INHIBITORS:
    pc = pubchem_retry(name)
    if not pc.get("ok") or not pc.get("data"):
        print("PUBCHEM MISS:", name, flush=True)
        continue
    smi = pc["data"]["smiles"]
    cid = pc["data"].get("cid")
    pa = C.pains(smi)
    compounds.append({"name": name, "cid": cid, "smiles": smi,
                      "ic50_um": ic50_um, "pains": pa})
    r = D.dock(smi, "9I53", center, box_size=22.5)
    r["label"] = name
    r["cid"] = cid
    r["ic50_um"] = ic50_um
    r["pains"] = pa
    results.append(r)
    print("DOCK:", name, "CID", cid, "IC50", ic50_um, "uM ->",
          r.get("affinity_kcal_mol"), r.get("ok"), "PAINS:", pa, flush=True)

results.sort(key=lambda x: x.get("affinity_kcal_mol", 999))
out = {
    "ok": True,
    "manual_override": True,
    "audit": ("ChEMBL has no NSP13-specific target: CHEMBL4523582 (Replicase polyprotein 1ab) "
              "has 4,689 bioactivities pChEMBL>=5 but they are dominated by 3CL-Pro (Mpro) assays. "
              "Standard pipeline route not run. Same-assay benchmark instead: six inhibitors with "
              "IC50s from one FRET dsRNA-unwinding assay (Inniss et al. 2024) docked on 9I53, "
              "SMILES fetched live from PubChem by name (with retries; the first run lost all five "
              "lookups to a transient PubChem/proxy flap). Punicalagin (IC50 0.097 uM, the most "
              "potent compound) EXCLUDED from the docked set: Vina returned no pose within the "
              "30-minute timeout and RDKit flags it PAINS. CENTRE AUDIT: 9I53 holds three ATPs; "
              "the first run averaged all three and was killed before any ligand finished. "
              "Grid is centred on ATP chain A residue 704 only — the P-loop ATPase site "
              "(Walker A Gly285-Thr286-Gly287-Lys288-Ser289, Lys320, Arg442/443, Glu540); "
              "A707 is a secondary site and B704 is chain B's copy."),
    "target": {"query": "SARS-CoV-2 NSP13 helicase", "chembl_target": "CHEMBL4523582 (polyprotein 1ab — Mpro-dominated, unusable)"},
    "structure": "PDB 9I53 — SARS-CoV-2 NSP13 in complex with ATP (X-ray, 1.92 A)",
    "center": center,
    "box_size": 22.5,
    "compounds": compounds,
    "results": results,
    "topic": {"target": "SARS-CoV-2 NSP13 helicase", "reference": "SSYA10-001"},
    "disclaimer": ("Computational research only. The ATPase site is the nucleotide site, not a "
                   "proven inhibitor pocket; punicalagin is reported allosteric and SSYA10-001's "
                   "binding site is unresolved. Scores are triage heuristics, not efficacy or "
                   "safety proof. Wet-lab validation required. Not medical advice."),
}
json.dump(out, open(OUT, "w"), indent=1)
print("SAVED:", OUT, flush=True)
