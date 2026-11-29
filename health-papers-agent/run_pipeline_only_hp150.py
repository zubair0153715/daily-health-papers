"""Pipeline-only re-run for HP-150 (DOT1L / pinometostat).

The full run_docking.py run was killed after the audit found its
auto-picked structure 7S7F is NOT DOT1L at all — it is HLA-B*07:02 in
complex with a DOT1L-derived phosphopeptide (the peptide cross-ref pulls
7S7F into Q8TEK3's UniProt xref list, and at 1.88 A it sorted first in
find_pdb_for_uniprot). Docking into the HLA peptide groove would be
meaningless. Preserved as dock-HP-150-2026-11-29-WRONG-TARGET.log.

This script re-runs steps 1-6 only (UniProtKB -> ChEMBL -> PubChem ->
RDKit -> PAINS/ADMET -> ranking) and saves the raw JSON; the docking is
done separately by dock_dot1l_4hra_correction.py against 4HRA (human
DOT1L in complex with EPZ-5676/pinometostat itself, 3.15 A, Daigle et
al., Blood 2013;122:1017-1025) at the co-crystallised pinometostat
centroid in the SAM pocket.
"""
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery.pipeline import run_pipeline  # noqa: E402

res = run_pipeline("DOT1L histone methyltransferase", query_name="pinometostat",
                   top_n=25, dock_top_n=0)
print("PIPELINE OK:", res.get("ok"), flush=True)
for s in res.get("steps", []):
    print("STEP:", s, flush=True)
tgt = res.get("target") or {}
uni = tgt.get("uniprot") or {}
print("UNIPROT:", uni.get("accession"), uni.get("name"),
      uni.get("organism"), flush=True)
print("LEADS:", len(res.get("leads") or []), flush=True)
res["topic"] = {"target": "DOT1L histone methyltransferase",
                "reference": "pinometostat"}
with open("../hidden_files/dock-HP-150-2026-11-29.json", "w",
          encoding="utf-8") as f:
    json.dump(res, f, indent=1)
print("RAW_SAVED: ../hidden_files/dock-HP-150-2026-11-29.json", flush=True)
