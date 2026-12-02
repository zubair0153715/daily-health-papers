"""Cryo-EM re-dock for HP-125 (ATR).

AUDIT: the standard pipeline found no PDB (no_pdb_found) because its
picker only accepts X-ray structures < 3.0 A — and no X-ray ATR
structure exists. All ATR structures are cryo-EM. The correct
structure is PDB 23EW: human ATR-ATRIP complex with berzosertib,
2.7 A cryo-EM (Nat Struct Mol Biol 2026, DOI 10.1038/s41594-026-01887-4).
23EW is deposited mmCIF-only (no legacy .pdb on files.rcsb.org), so it
was converted with gemmi 0.7.5 into the pipeline's pdb_cache as
23EW.pdb; _dl() reuses the cached file. The alternative 2025 structures
9L43/9L45 (VE-822-bound, 3.8-3.95 A) were checked and REJECTED: their
deposited PDB files contain no inhibitor atoms at all (only Zn ions),
so no ligand centre exists. 23EW contains two berzosertib copies
(residue A1EIE 5001, chains A and B, 33 atoms each — one per active
site of the ATR dimer); _ligand_center picks the chain-A copy.

Dock the top-5 ranked leads + berzosertib (QUERY) on 23EW, grid centred
on the co-crystallised berzosertib via dock._ligand_center — same
protocol as run_docking.py. NOTE: CHEMBL3989870 is berzosertib itself
(same connectivity as QUERY, Ki 0.148 nM) — docking both is an internal
replicate of the same molecule, labelled as such in the paper.
"""
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D

BASE = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts"
SRC = BASE + "/hidden_files/dock-HP-125-2026-12-02.json"
OUT = BASE + "/hidden_files/dock-HP-125-23EW-2026-12-02.json"

res = json.load(open(SRC))
leads = res["leads"]
center = D._ligand_center(D._pdb_path("23EW"))
print("CENTER 23EW (co-crystallised berzosertib, chain A):", center, flush=True)

top = [l for l in leads if l.get("label") != "QUERY"][:5]
query = next(l for l in leads if l.get("label") == "QUERY")
results = []
for l in top + [query]:
    r = D.dock(l["smiles"], "23EW", center, box_size=22.5)
    r["label"] = l["label"]
    r["rank"] = l.get("rank")
    r["known_activity"] = l.get("known_activity")
    r["pains"] = l.get("pains")
    results.append(r)
    print("DOCK:", r.get("label"), r.get("affinity_kcal_mol"), r.get("ok"), flush=True)

results.sort(key=lambda x: x.get("affinity_kcal_mol", 999))
out = {
    "ok": True,
    "cryo_em": True,
    "target": "Ataxia telangiectasia and Rad3-related kinase ATR (UniProt Q13535)",
    "structure": "PDB 23EW — human ATR-ATRIP complex with berzosertib (cryo-EM, 2.7 A; Nat Struct Mol Biol 2026)",
    "center": center,
    "box_size": 22.5,
    "note": ("Standard pipeline found no PDB (X-ray-only picker; no X-ray ATR structure exists). "
             "23EW converted from mmCIF with gemmi 0.7.5 into pdb_cache. 9L43/9L45 rejected: "
             "no inhibitor atoms deposited. Two berzosertib copies (chains A/B); centre on chain A. "
             "CHEMBL3989870 is berzosertib itself — internal replicate."),
    "results": results,
}
json.dump(out, open(OUT, "w"), indent=1)
print("SAVED:", OUT, flush=True)
