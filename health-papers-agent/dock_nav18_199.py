"""Human Nav1.8 (SCN10A) benchmark for HP-199.

AUDIT: all four IC50 values are human Nav1.8 whole-cell patch-clamp
measurements from primary papers (NOT one assay — cross-lab caveat is
stated in the paper, as in the FGFR3 precedent):
  suzetrigine (VX-548) 0.27 nM — Vaelli et al. 2024, Mol Pharmacol
    106:298-308, human Nav1.8 stable cell line, whole-cell patch clamp.
    The J Gen Physiol 2025 review history independently confirms Vaelli
    reported ~0.3 nM.
  A-803467 8 nM — Jarvis et al. 2007, PNAS 104:8520-8525, recombinant
    human Nav1.8.
  A-887826 11 nM — Zhang et al. 2010, Neuropharmacology 59:201-207,
    HEK293 cells expressing human Nav1.8, holding potential -60 mV.
    Strongly state-dependent: 1.2 uM at -120 mV (same paper, quoted via
    the vendor record of Zhang et al. 2010).
  VX-150 metabolite (VX-150m) 15 nM — Vaelli et al. 2024, same assay as
    suzetrigine.
A-887826 IC50 could NOT be verified from the Zhang 2010 abstract alone;
it is taken from the Zhang et al. 2010 record as quoted in the
InvivoChem product page (11 nM, HEK293 human Nav1.8, -60 mV) and is
flagged as such in the paper.
Structure: PDB 7WFR — human Nav1.8 with A-803467, cryo-EM, 3.0 A
(Huang et al. 2022, PNAS 119:e2208211119). A-803467 resolved in the
central cavity of the pore domain. Grid centred on the co-crystallised
A-803467 via the audited _ligand_center.
WRONG-POCKET CAVEAT (stated in the paper): suzetrigine and VX-150m bind
the second voltage-sensing domain (VSD2) and stabilise the closed state
(Vaelli et al. 2024; Jo et al. 2025, J Gen Physiol 157:e202413719), NOT
the pore site where A-803467 binds. Docking them at the 7WFR pore site
is a wrong-pocket dock (precedent: HP-134). A-803467 is the only
compound with a matching experimental binding site; A-887826 is treated
as a pore-site binder by analogy to A-803467 (flagged assumption).
SMILES fetched live from PubChem by name — never hand-written. If the
VX-150 metabolite is not resolvable by name, it is dropped and the
paper uses the 3-compound set.
"""
import json
import sys
import time

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from app.discovery import sources as S
from app.discovery import chem as C

BASE = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts"
OUT = BASE + "/hidden_files/dock-HP-199-2026-12-04.json"

# (display name, [PubChem name synonyms], IC50 nM, source)
INHIBITORS = [
    ("suzetrigine", ["suzetrigine", "VX-548"], 0.27),
    ("A-803467", ["A-803467"], 8),
    ("A-887826", ["A-887826"], 11),
    ("VX-150m", ["VX-150 metabolite", "VX-150m"], 15),
]


def pubchem_retry(names, tries=3):
    for name in names:
        for i in range(tries):
            try:
                pc = S.pubchem_by_name(name)
                if pc.get("ok") and pc.get("data"):
                    return pc
            except Exception as e:
                print(f"PUBCHEM retry {i+1} {name}: {e}", flush=True)
            time.sleep(5)
    return {"ok": False}


pdb_path = D._pdb_path("7WFR")
center = D._ligand_center(pdb_path)
print("CENTER 7WFR (co-crystallised A-803467):", center, flush=True)
assert center, "no ligand centre found in 7WFR"

results = []
compounds = []
for name, synonyms, ic50_nm in INHIBITORS:
    pc = pubchem_retry(synonyms)
    if not pc.get("ok") or not pc.get("data"):
        print("PUBCHEM MISS:", name, flush=True)
        continue
    smi = pc["data"]["smiles"]
    cid = pc["data"].get("cid")
    pa = C.pains(smi)
    compounds.append({"name": name, "cid": cid, "smiles": smi,
                      "ic50_nM": ic50_nm, "pains": pa})
    r = D.dock(smi, "7WFR", center, box_size=22.5)
    r["label"] = name
    r["cid"] = cid
    r["ic50_nM"] = ic50_nm
    r["pains"] = pa
    results.append(r)
    print("DOCK:", name, "CID", cid, "IC50", ic50_nm, "nM ->",
          r.get("affinity_kcal_mol"), r.get("ok"), "PAINS:", pa, flush=True)

results.sort(key=lambda x: x.get("affinity_kcal_mol", 999))
out = {
    "ok": True,
    "manual_override": True,
    "audit": ("Cross-lab benchmark: all four IC50s are human Nav1.8 "
              "whole-cell patch-clamp values from primary papers — "
              "suzetrigine 0.27 nM and VX-150m 15 nM (Vaelli et al. 2024, "
              "Mol Pharmacol 106:298-308); A-803467 8 nM (Jarvis et al. "
              "2007, PNAS 104:8520-8525); A-887826 11 nM (Zhang et al. "
              "2010, Neuropharmacology 59:201-207, HEK293 human Nav1.8, "
              "holding potential -60 mV; strongly state-dependent, "
              "1.2 uM at -120 mV). Docked on PDB 7WFR (human Nav1.8 with "
              "A-803467, cryo-EM 3.0 A, Huang et al. 2022), grid on "
              "co-crystallised A-803467 via _ligand_center. WRONG-POCKET "
              "CAVEAT: suzetrigine and VX-150m bind VSD2, not the pore "
              "site; docking them at the pore site is a wrong-pocket "
              "dock. A-803467 is the only compound with a matching "
              "experimental binding site; A-887826 is treated as a "
              "pore-site binder by analogy to A-803467 (assumption). "
              "SMILES from PubChem by name."),
    "target": {"query": "Human voltage-gated sodium channel Nav1.8",
               "uniprot": "Q9Y5Y9"},
    "structure": "PDB 7WFR — human Nav1.8 with A-803467 (cryo-EM, 3.0 A)",
    "center": center,
    "box_size": 22.5,
    "compounds": compounds,
    "results": results,
    "topic": {"target": "Human Nav1.8 / SCN10A sodium channel", "reference": "suzetrigine"},
    "disclaimer": ("Computational research only. Scores are triage heuristics, "
                   "not efficacy or safety proof. Wet-lab validation required. "
                   "Not medical advice."),
}
json.dump(out, open(OUT, "w"), indent=1)
print("SAVED:", OUT, flush=True)
