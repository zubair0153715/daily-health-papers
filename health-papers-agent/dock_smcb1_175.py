"""SmCB1 (Schistosoma mansoni cathepsin B1) benchmark for HP-175.

WHY MANUAL (not run_docking.py): the standard pipeline failed twice
(2026-12-05, both proxy variants) at step 1, target identification:
UniProtKB search for "Cathepsin B1 (SmCB1)" returns no hit. Root cause
verified live the same day: the deposited UniProt accession for SmCB1,
Q8MNY2, is DELETED/inactive in UniProtKB ("Deleted from sequence source
(ENSEMBL)"), and no live S. mansoni cathepsin B accession carries a PDB
cross-reference (xref_pdb empty for P25792, Q8MNY1, Q95PM1 and all
TrEMBL entries). The pipeline's find_pdb_for_uniprot therefore cannot
find any structure — even though five experimental SmCB1 structures
exist. This script uses the same LeadForge dock() function, the same
audited _ligand_center, the same 22.5 A box and exhaustiveness 8 as the
standard protocol, on the verified experimental structure PDB 3QSD
(SmCB1-CA074, X-ray, 1.3 A). SMILES are fetched live from PubChem by
name (K11777, CA074) or taken from the 2021 paper's Table S1
(supporting information) for WRR-286/WRR-391/K11017 — never hand-written.

AUDIT — measured values are from primary papers, all verified in text:
  K11777: k2nd 88,851 M-1 s-1 vs SmCB1; selectivity ratio ~7.1 vs human
    cathepsin B (88,851 to 12,602); in vivo: 25 mg/kg BID days 1-14
    post-infection gave parasitologic cure in 5/7 mice (Abdulla et al.
    2007, PLoS Med 4:e14, PMID 17214506; k2nd from Jilkova et al. 2021,
    ACS Infect Dis 7:1077-1088, PMID 33175511). No text-verified SmCB1
    IC50 exists for K11777 (Table 1 values are image-only) — k2nd is
    the ranking metric, not IC50.
  WRR-391: IC50 0.24 nM; k2nd 208,414 M-1 s-1 (SmCB1) vs 152,806 (HuCB),
    selectivity ~1.4; PDB 5OGQ, 1.91 A (Jilkova et al. 2021).
  WRR-286: IC50 0.61 nM; k2nd 199,876 M-1 s-1 (SmCB1) vs 33,618 (HuCB),
    selectivity ~6.0; PDB 5OGR, 1.55 A; lead molecule of the 2021 study
    (Jilkova et al. 2021).
  K11017: nanomolar SmCB1 inhibitor, PDB 3S3Q, 1.8 A (Jilkova et al.
    2011, J Biol Chem 286:35770-35781, PMID 21832058). No text-verified
    IC50/k2nd — ranked by k2nd only where available; its Vina score is
    reported without a measured comparator.
  CA074: epoxide, cathepsin-B-selective; co-crystallised ligand of
    3QSD (1.3 A) — re-dock control, same role as A-803467 on 7WFR in
    HP-199.
COVALENT CAVEAT (stated in the paper): all four vinyl sulfones and
CA074 inhibit SmCB1 by forming a COVALENT bond to the catalytic
Cys100. AutoDock Vina is a non-covalent scorer: it cannot model the
covalent bond, so these scores are scores of the non-covalent
pre-reaction complex only — exactly the Nav1.8 wrong-pocket caveat
pattern (HP-199). A Vina rank that disagrees with the k2nd rank is
therefore expected to be uninformative about the covalent step, and
the paper says so.
Structure: PDB 3QSD — SmCB1 in complex with CA074, X-ray, 1.3 A
(Jilkova et al. 2011). Grid centred on the co-crystallised CA074 via
the audited _ligand_center. Note: 3QSD chain A carries engineered
T168A/T283A deglycosylation mutations (validation report).
"""
import json
import os
import sys
import time

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from app.discovery import sources as S
from app.discovery import chem as C

BASE = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts"
OUT = BASE + "/hidden_files/dock-HP-175-2026-12-05.json"
SI_SMILES = "/tmp/si_smiles.json"  # optional: {"WRR-286": smi, ...} from 2021 SI Table S1

# (display name, pubchem names to try, k2nd M-1 s-1 vs SmCB1, IC50 nM, note)
PUBCHEM_COMPOUNDS = [
    # K11777: PubChem name search "K11777" returns CID 52946595, the
    # SATURATED (dihydro) form C32H40N4O4S — NOT the vinyl sulfone.
    # The true vinyl sulfone (CAS 233277-99-1, C32H38N4O4S, MW 574.73)
    # is CID 9851116, returned by name "K777" and by CAS number
    # (verified live 2026-12-05). "K777" is tried first.
    ("K11777", ["K777", "K11777"], 88851, None),
    ("CA074", ["CA074"], None, None),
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


pdb_path = D._pdb_path("3QSD")
center = D._ligand_center(pdb_path)
print("CENTER 3QSD (co-crystallised CA074):", center, flush=True)
assert center, "no ligand centre found in 3QSD"

# Optional SI SMILES (WRR-286, WRR-391, K11017) — from Jilkova et al. 2021 Table S1
si = {}
if os.path.exists(SI_SMILES):
    si = json.load(open(SI_SMILES))
    print("SI SMILES loaded:", sorted(si), flush=True)
else:
    print("No SI SMILES file — WRR/K11017 compounds will be skipped.", flush=True)

SI_COMPOUNDS = [
    # (name, k2nd, ic50_nM)
    ("WRR-391", 208414, 0.24),
    ("WRR-286", 199876, 0.61),
    ("K11017", None, None),
]

results = []
compounds = []
for name, synonyms, k2nd, ic50 in PUBCHEM_COMPOUNDS:
    pc = pubchem_retry(synonyms)
    if not pc.get("ok") or not pc.get("data"):
        print("PUBCHEM MISS:", name, flush=True)
        continue
    smi = pc["data"]["smiles"]
    cid = pc["data"].get("cid")
    pa = C.pains(smi)
    compounds.append({"name": name, "cid": cid, "smiles": smi,
                      "k2nd_M_inv_s_inv": k2nd, "ic50_nM": ic50,
                      "pains": pa, "source": "PubChem by name"})
    r = D.dock(smi, "3QSD", center, box_size=22.5)
    r["label"] = name
    r["cid"] = cid
    r["k2nd_M_inv_s_inv"] = k2nd
    r["ic50_nM"] = ic50
    r["pains"] = pa
    results.append(r)
    print("DOCK:", name, "CID", cid, "k2nd", k2nd, "->",
          r.get("affinity_kcal_mol"), r.get("ok"), "PAINS:", pa, flush=True)

for name, k2nd, ic50 in SI_COMPOUNDS:
    smi = si.get(name)
    if not smi:
        print("SI SMILES MISSING:", name, flush=True)
        continue
    pa = C.pains(smi)
    compounds.append({"name": name, "cid": None, "smiles": smi,
                      "k2nd_M_inv_s_inv": k2nd, "ic50_nM": ic50,
                      "pains": pa,
                      "source": "Jilkova et al. 2021, ACS Infect Dis 7:1077-1088, Table S1"})
    r = D.dock(smi, "3QSD", center, box_size=22.5)
    r["label"] = name
    r["cid"] = None
    r["k2nd_M_inv_s_inv"] = k2nd
    r["ic50_nM"] = ic50
    r["pains"] = pa
    results.append(r)
    print("DOCK:", name, "k2nd", k2nd, "IC50", ic50, "->",
          r.get("affinity_kcal_mol"), r.get("ok"), "PAINS:", pa, flush=True)

results.sort(key=lambda x: x.get("affinity_kcal_mol", 999))
out = {
    "ok": True,
    "manual_override": True,
    "audit": ("SmCB1 benchmark. Measured values from primary papers: "
              "K11777 k2nd 88,851 M-1 s-1 vs SmCB1, selectivity ~7.1 vs "
              "human cathepsin B (Jilkova et al. 2021, ACS Infect Dis "
              "7:1077-1088, PMID 33175511); in vivo cure 5/7 mice at "
              "25 mg/kg BID days 1-14 (Abdulla et al. 2007, PLoS Med "
              "4:e14, PMID 17214506). WRR-391 IC50 0.24 nM, k2nd 208,414; "
              "WRR-286 IC50 0.61 nM, k2nd 199,876 (Jilkova et al. 2021). "
              "K11017: PDB 3S3Q, 1.8 A, nanomolar (Jilkova et al. 2011, "
              "J Biol Chem 286:35770-35781, PMID 21832058). CA074 is the "
              "co-crystallised ligand of 3QSD (re-dock control). Docked "
              "on PDB 3QSD (SmCB1-CA074, X-ray 1.3 A), grid on "
              "co-crystallised CA074 via _ligand_center. COVALENT "
              "CAVEAT: vinyl sulfones and CA074 bind covalently to "
              "catalytic Cys100; Vina is non-covalent, so scores are of "
              "the non-covalent pre-reaction complex only. K11777 and "
              "CA074 SMILES from PubChem by name (CIDs in results); "
              "WRR-286/WRR-391/K11017 SMILES from the 2021 paper's "
              "Table S1 where available. Standard pipeline failed: "
              "UniProt accession Q8MNY2 is deleted/inactive and no live "
              "S. mansoni cathepsin B accession carries a PDB "
              "cross-reference, so run_docking.py could not find the "
              "target (both proxy variants, 2026-12-05)."),
    "target": {"query": "Schistosoma mansoni cathepsin B1 (SmCB1)",
               "uniprot": "Q8MNY2 (DELETED/inactive in UniProtKB; ChEMBL target CHEMBL4888438)",
               "chembl_target": "CHEMBL4888438 Cathepsin B1 isotype 1, Schistosoma mansoni"},
    "structure": "PDB 3QSD — SmCB1 in complex with CA074 (X-ray, 1.3 A)",
    "center": center,
    "box_size": 22.5,
    "compounds": compounds,
    "results": results,
    "topic": {"target": "Schistosoma mansoni cathepsin B1 (SmCB1)",
              "reference": "K11777"},
    "disclaimer": ("Computational research only. Scores are triage heuristics, "
                   "not efficacy or safety proof. Wet-lab validation required. "
                   "Not medical advice."),
}
json.dump(out, open(OUT, "w"), indent=1)
print("SAVED:", OUT, flush=True)
