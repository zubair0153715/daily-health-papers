"""HP-108 AMP-site dock on 1FTA (the correct site for this series).

Why: the primary HP-108 dock ran on 7WJV with the grid on the LSA
covalent-inhibitor pocket (active-site region). But the MB06322/MB05032
series binds the AMP ALLOSTERIC site (Erion et al., PNAS 2005) — a
different pocket. Docking the series at the LSA site answers the wrong
question. This script docks the active metabolite MB05032 (PubChem CID
11289630, SMILES fetched live), the prodrug MB06322, and the four ChEMBL
leads on PDB 1FTA — human liver FBPase complexed with allosteric AMP
(2.30 A) — grid centred on the AMP molecule in chain A (centroid
18.31, 59.76, 17.67, computed from the PDB HETATM records; AMP is in
_ligand_center's cofactor exclusion list, so the centre is supplied
explicitly). Same protocol (Vina 1.2.7, box 22.5 A).
"""
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D

SRC = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-108-2026-12-01.json"
OUT = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-108-1FTA-ampsite-2026-12-01.json"

CENTER = [18.31, 59.76, 17.67]  # AMP A338 centroid in 1FTA (allosteric site)

res = json.load(open(SRC))
leads = res["leads"]
# active metabolite first, then the pipeline leads (QUERY + top 4)
compounds = [{
    "label": "MB05032 (active metabolite)",
    "smiles": "CC(C)CC1=C(N=C(S1)N)C2=CC=C(O2)P(=O)(O)O",
    "rank": 0,
    "known_activity": {"pchembl": "8.00", "activity": "IC50 10.0 nM (human liver FBPase; Erion et al. 2005)"},
    "pains": [],
    "pubchem_cid": 11289630,
}] + leads[:5]

results = []
for l in compounds:
    r = D.dock(l["smiles"], "1FTA", CENTER, box_size=22.5)
    r["label"] = l["label"]
    r["rank"] = l.get("rank")
    r["known_activity"] = l.get("known_activity")
    r["pains"] = l.get("pains")
    results.append(r)
    print("DOCK:", r.get("label"), r.get("affinity_kcal_mol"), r.get("ok"), flush=True)

results.sort(key=lambda x: x.get("affinity_kcal_mol", 999))
out = {
    "ok": True,
    "amp_site": True,
    "target": "Fructose-1,6-bisphosphatase 1 (UniProt P09467, Homo sapiens)",
    "structure": "PDB 1FTA — human liver FBPase complexed with allosteric AMP (X-ray, 2.30 A)",
    "center": CENTER,
    "center_note": "AMP (chain A, residue 338) centroid — the allosteric site where MB05032 binds (Erion et al. 2005).",
    "box_size": 22.5,
    "results": results,
}
json.dump(out, open(OUT, "w"), indent=1)
print("SAVED:", OUT, flush=True)
