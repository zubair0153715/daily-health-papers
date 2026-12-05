"""HP-158 correction dock: BamA vs darobactin-bound 7NRE (2.30 A).

Why this script exists (audit note, 2026-12-05):
  run_docking.py auto-picked PDB 6QGW (E. coli BamA beta-barrel, 1.94 A)
  and its audited _ligand_center landed on C8E residue 904 — octyl
  tetraethylene glycol ether, a crystallisation DETERGENT (41 atoms, the
  largest HETATM group in 6QGW). C8E is in neither _JUNK_LIGANDS nor
  _CENTRE_EXCLUDE, so the generic picker treats a detergent molecule as
  the drug site. Docking at a detergent centroid is not a binding-site
  benchmark, so that run was killed before it finished and this corrected
  run docks at the co-crystallised inhibitor instead — the Papers #1/#3
  protocol (grid centred on the co-crystallised ligand).

  Corrected structure: 7NRE, E. coli BamA beta-barrel in complex with
  darobactin (Kaur et al. Nature 2021, 593:125-129, PMID 33854236),
  X-ray, 2.30 A. Darobactin is HETATM residue UX8, chain C, 23 atoms.
  Centre = centroid of those UX8 atoms, computed directly from the PDB
  file (not via the generic picker, which would again pick the largest
  C8E detergent group in 7NRE).

  Everything else is the standard pipeline: same run_pipeline call
  (UniProtKB -> ChEMBL -> PubChem -> RDKit -> ADMET/PAINS -> ranking),
  same D.dock (Vina 1.2.7, box 22.5 A, exhaustiveness 8, 3 poses) for
  the top 5 leads + the QUERY (darobactin A) + MRL-494 as an extra
  literature comparator (Hart et al. PNAS 2019, PMID 31591200).
  MRL-494 SMILES is fetched from PubChem by name; if that lookup
  fails, the comparator is skipped and the failure is recorded.
"""
import json
import os
import sys
import urllib.request

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery.pipeline import run_pipeline  # noqa: E402
from app.discovery import dock as D  # noqa: E402

OUT = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-158-2026-12-05.json"
PDB_ID = "7NRE"
PDB_PATH = os.path.join(D._CACHE_DIR, "7NRE.pdb")


def darobactin_center(pdb_path):
    """Centroid of darobactin (HETATM UX8, chain C) in 7NRE."""
    pts = []
    with open(pdb_path) as f:
        for line in f:
            if not line.startswith("HETATM"):
                continue
            if line[17:20].strip() != "UX8":
                continue
            if line[21].strip() != "C":
                continue
            try:
                pts.append((float(line[30:38]), float(line[38:46]),
                            float(line[46:54])))
            except ValueError:
                pass
    if len(pts) < 6:
        raise RuntimeError(f"darobactin UX8 atoms found: {len(pts)}")
    n = len(pts)
    return [sum(p[i] for p in pts) / n for i in range(3)], n


def pubchem_smiles(name):
    url = ("https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/"
           + urllib.parse.quote(name)
           + "/property/CanonicalSMILES/JSON")
    req = urllib.request.Request(url, headers={"User-Agent": "LeadForge-research/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        d = json.loads(resp.read().decode())
    props = d["PropertyTable"]["Properties"]
    return props[0]["CanonicalSMILES"] if props else None


def main():
    res = run_pipeline("Outer membrane protein assembly factor BamA",
                       query_name="darobactin A", top_n=25, dock_top_n=0)
    print("PIPELINE OK:", res.get("ok"), flush=True)
    for s in res.get("steps", []):
        print("STEP:", s, flush=True)
    tgt = res.get("target") or {}
    uni = tgt.get("uniprot") or {}
    print("UNIPROT:", uni.get("accession"), uni.get("name"),
          uni.get("organism"), flush=True)
    leads = res.get("leads") or []
    print("LEADS:", len(leads), flush=True)

    center, n_atoms = darobactin_center(PDB_PATH)
    print(f"CENTRE: darobactin UX8 chain C, {n_atoms} atoms, "
          f"centre {[round(c, 2) for c in center]}", flush=True)

    docking = {"ok": True, "pdb_id": PDB_ID, "resolution": 2.30,
               "center": [round(c, 2) for c in center],
               "centre_source": "darobactin UX8 chain C centroid, 7NRE",
               "results": []}
    for l in leads[:5]:
        r = D.dock(l["smiles"], PDB_ID, center, box_size=22.5)
        r["label"] = l.get("label")
        r["rank"] = l.get("rank")
        docking["results"].append(r)
        print("  DOCK:", r.get("label"), r.get("affinity_kcal_mol"),
              r.get("ok"), r.get("error", ""), flush=True)
    q = next((l for l in leads if l.get("label") == "QUERY"), None)
    docked = {r.get("label") for r in docking["results"]}
    if q and "QUERY" not in docked:
        r = D.dock(q["smiles"], PDB_ID, center, box_size=22.5)
        r["label"] = "QUERY"
        r["rank"] = q.get("rank")
        docking["results"].append(r)
        print("  DOCK-QUERY:", r.get("label"), r.get("affinity_kcal_mol"),
              r.get("ok"), r.get("error", ""), flush=True)
    # Extra literature comparator: MRL-494 (small-molecule BamA inhibitor)
    try:
        smiles = pubchem_smiles("MRL-494")
        if smiles:
            r = D.dock(smiles, PDB_ID, center, box_size=22.5)
            r["label"] = "MRL-494 (literature comparator)"
            docking["results"].append(r)
            print("  DOCK-MRL494:", r.get("affinity_kcal_mol"),
                  r.get("ok"), r.get("error", ""), flush=True)
        else:
            docking["mrl494_error"] = "no SMILES returned by PubChem"
    except Exception as e:
        docking["mrl494_error"] = str(e)[:200]
        print("  DOCK-MRL494 FAILED:", docking["mrl494_error"], flush=True)
    docking["results"].sort(key=lambda x: x.get("affinity_kcal_mol", 999))

    res["docking"] = docking
    res["topic"] = {"target": "Outer membrane protein assembly factor BamA",
                    "reference": "darobactin A"}
    res["centre_correction"] = {
        "auto_pick": "6QGW (1.94 A) — _ligand_center landed on C8E 904, "
                     "a crystallisation detergent, not a binding site; "
                     "that run was killed before completion",
        "corrected": "7NRE (2.30 A), BamA beta-barrel + darobactin, "
                     "centre = centroid of darobactin HETATM UX8 chain C "
                     f"({n_atoms} atoms)",
        "protocol": "same Vina 1.2.7, box 22.5 A, exhaustiveness 8, "
                    "3 poses as Papers #1/#3",
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    print("RAW_SAVED:", OUT, flush=True)
    return 0 if res.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main())
