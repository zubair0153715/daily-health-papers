import json, sys
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery.pipeline import run_pipeline
res = run_pipeline("Mycobacterium tuberculosis RNA polymerase beta subunit (RpoB)", query_name="rifampicin", top_n=25, dock_top_n=0)
print("PIPELINE OK:", res.get("ok"), flush=True)
for s in res.get("steps", []):
    print("STEP:", s, flush=True)
uni = (res.get("target") or {}).get("uniprot") or {}
print("UNIPROT:", uni.get("accession"), uni.get("protein"), uni.get("organism"), flush=True)
print("LEADS:", len(res.get("leads") or []), flush=True)
res["note"] = "Full run_docking.py killed 2026-12-30 after >14 min in Vina at auto-picked 8CWT with a rifamycin-sized ligand; steps 1-6 only here, benchmark docking done separately at 5UHB."
with open("../hidden_files/dock-HP-294-2026-12-30.json", "w") as f:
    json.dump(res, f, indent=1)
print("RAW_SAVED")
