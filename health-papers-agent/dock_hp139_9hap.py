"""Correction dock for HP-139 (AVPR2 / tolvaptan) — Paper #164.

Why this script exists (manual correction, team precedent: dock_*_correction.py):
- run_docking.py's automated picker (find_pdb_for_uniprot) only accepts X-ray
  structures < 3.0 A. For human AVPR2 (UniProt P30518) the only X-ray entries
  are arrestin-2/V2R-phosphopeptide complexes (7DFC 2.49 A, 7DFA 2.54 A,
  4JQI 2.60 A) — they contain NO receptor and NO orthosteric pocket, so any
  centre the picker returns there (phosphoserine/glycerol fallback) is not a
  drug site. Docking tolvaptan into 7DFC would be a fake-pocket dock.
- The true structure is cryo-EM: PDB 9HAP, inactive human V2R bound to
  (R)-tolvaptan, 2.5 A (Fouillen et al., Nat Commun 2025, 16:3899,
  PMID 40274867). RCSB distributes 9HAP as mmCIF only (no legacy .pdb),
  so the pipeline's .pdb downloader cannot fetch it: the .cif was fetched
  with curl, converted to PDB with gemmi, and placed in the pdb_cache.
  The tolvaptan HETATM group is comp A1IT8 (truncated to A1I in PDB format,
  32 heavy atoms — the only HETATM group in the file).
- The audited _ligand_center routine picks that group: centre
  (151.55, 162.05, 108.55), verified against the hand-computed centroid
  (exact match) and against the pocket (nearest receptor atom Phe287, 4.07 A;
  toggle-switch Trp284 nearby). Same Vina protocol as run_docking.py:
  box 22.5 A, exhaustiveness 8, best of 3 poses.
- The first run_docking.py attempt (NO_PROXY prefix) stalled ~17 min after
  the LEADS print with ~0 CPU — a network stall in the dock phase, killed;
  no JSON was written, so the pipeline (steps 1-6) is re-run here identically.

Everything else is identical to run_docking.py: same run_pipeline call,
same D.dock function, same JSON schema.
"""
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery.pipeline import run_pipeline  # noqa: E402
from app.discovery import dock as D  # noqa: E402

PDB_ID = "9HAP"
RESOLUTION = 2.5
OUT = "../hidden_files/dock-HP-139-2026-12-05.json"


def main():
    res = run_pipeline("Vasopressin V2 receptor (AVPR2)",
                       query_name="tolvaptan", top_n=25, dock_top_n=0)
    print("PIPELINE OK:", res.get("ok"), flush=True)
    for s in res.get("steps", []):
        print("STEP:", s, flush=True)
    tgt = res.get("target") or {}
    uni = tgt.get("uniprot") or {}
    print("UNIPROT:", uni.get("accession"), uni.get("name"),
          uni.get("organism"), flush=True)
    leads = res.get("leads") or []
    print("LEADS:", len(leads), flush=True)

    center = D._ligand_center(D._pdb_path(PDB_ID))
    print("CENTER 9HAP (tolvaptan A1I):", center, flush=True)
    docking = {"ok": True, "pdb_id": PDB_ID, "resolution": RESOLUTION,
               "center": [round(c, 2) for c in center], "results": [],
               "correction_note": (
                   "Automated X-ray-only picker unsuitable for AVPR2: its "
                   "candidates (7DFC/7DFA/4JQI) are arrestin-V2Rpp complexes "
                   "with no receptor pocket. Structure chosen manually: 9HAP "
                   "cryo-EM 2.5 A, inactive V2R bound to (R)-tolvaptan "
                   "(Fouillen et al. Nat Commun 2025, PMID 40274867); "
                   "mmCIF converted to PDB with gemmi; centre from audited "
                   "_ligand_center on the 32-atom tolvaptan group.")}
    for l in leads[:5]:
        r = D.dock(l["smiles"], PDB_ID, center, box_size=22.5)
        r["label"] = l.get("label")
        r["rank"] = l.get("rank")
        docking["results"].append(r)
        print("  DOCK:", r.get("label"), r.get("affinity_kcal_mol"),
              r.get("ok"), flush=True)
    q = next((l for l in leads if l.get("label") == "QUERY"), None)
    docked = {r.get("label") for r in docking["results"]}
    if q and "QUERY" not in docked:
        r = D.dock(q["smiles"], PDB_ID, center, box_size=22.5)
        r["label"] = "QUERY"
        r["rank"] = q.get("rank")
        docking["results"].append(r)
        print("  DOCK-QUERY:", r.get("label"),
              r.get("affinity_kcal_mol"), flush=True)
    docking["results"].sort(key=lambda x: x.get("affinity_kcal_mol", 999))

    res["docking"] = docking
    res["topic"] = {"target": "Vasopressin V2 receptor (AVPR2)",
                    "reference": "tolvaptan"}
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    print("RAW_SAVED:", OUT, flush=True)
    return 0 if res.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main())
