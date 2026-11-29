"""HP-122 step 1 (resilient): run the LeadForge pipeline WITHOUT docking and
save immediately, so a VM replacement cannot lose the pipeline result.
Re-run of run_docking.py with target A5H660 (SmHDAC8, UniProt A5H660,
ChEMBL CHEMBL3797017) after the first run mis-resolved to human
maltase-glucoamylase (CHEMBL2074) and the second run was killed by a VM
replacement mid-docking.
"""
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery.pipeline import run_pipeline  # noqa: E402

OUT = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-122-2026-11-29.json"

res = run_pipeline("A5H660", query_name="vorinostat", top_n=25, dock_top_n=0)
print("PIPELINE OK:", res.get("ok"), flush=True)
for s in res.get("steps", []):
    print("STEP:", s, flush=True)
tgt = res.get("target") or {}
uni = tgt.get("uniprot") or {}
print("UNIPROT:", uni.get("accession"), uni.get("name"),
      uni.get("organism"), flush=True)
print("CHEMBL_TARGET:", (tgt.get("chembl_target") or {}).get("chembl_id"),
      (tgt.get("chembl_target") or {}).get("name"),
      (tgt.get("chembl_target") or {}).get("organism"), flush=True)
print("LEADS:", len(res.get("leads") or []), flush=True)
for l in (res.get("leads") or [])[:8]:
    print("  LEAD:", l.get("rank"), l.get("label"),
          "sim", l.get("similarity"), "score", l.get("score"),
          "pains", l.get("pains"),
          "known", (l.get("known_activity") or {}).get("activity"),
          "pchembl", (l.get("known_activity") or {}).get("pchembl"), flush=True)

res["docking"] = None
res["topic"] = {"target": "A5H660 (Schistosoma mansoni histone deacetylase 8, SmHDAC8)",
                "reference": "vorinostat"}
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(res, f, indent=1)
print("RAW_SAVED:", OUT, flush=True)
