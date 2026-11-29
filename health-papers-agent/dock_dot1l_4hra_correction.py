"""DOT1L corrected dock for HP-150 (2026-11-29) — QUERY + top 5 leads on 4HRA.

Why 4HRA: the auto-picker in run_docking.py chose 7S7F — HLA-B*07:02 in
complex with a DOT1L-derived phosphopeptide (the peptide cross-ref pulls
7S7F into Q8TEK3's UniProt xref list; at 1.88 A it sorted first). That
run was killed mid-dock and preserved as
dock-HP-150-2026-11-29-WRONG-TARGET.log. 4HRA is the CORRECT template:
human DOT1L catalytic domain in complex with EPZ-5676 (pinometostat)
itself, 3.15 A (Daigle et al., Blood 2013;122:1017-1025; PMID 23801631).
Centre audit: the only drug-like HETATM is EP6 (pinometostat, 41 atoms,
chain A res 501); dock._ligand_center = [-21.80, -63.40, -11.92] = the
co-crystallised pinometostat centroid in the SAM pocket. Receptor prep
verified OK (RDKit Gasteiger). Same box (22.5 A) and exhaustiveness (8)
as Papers #1/#3. Compounds (SMILES read from the pipeline JSON, same
leads as the killed run): QUERY = pinometostat + top 5 ranked leads.
"""
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D  # noqa: E402

BASE = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts"
PIPE = f"{BASE}/hidden_files/dock-HP-150-2026-11-29.json"
CENTER = [-21.80, -63.40, -11.92]  # EP6 (pinometostat, chain A) centroid via dock._ligand_center


def main():
    pipe = json.load(open(PIPE))
    leads = pipe["leads"]
    by_label = {l.get("label"): l for l in leads}
    top5 = sorted([l for l in leads if l.get("label") != "QUERY"],
                  key=lambda x: x.get("rank", 99))[:5]
    wanted = [by_label["QUERY"]] + top5
    results = []
    for l in wanted:
        r = D.dock(l["smiles"], "4HRA", CENTER, box_size=22.5)
        r["label"] = l.get("label")
        r["rank"] = l.get("rank")
        r["chembl_id"] = l.get("chembl_id")
        r["similarity"] = l.get("similarity")
        r["descriptors"] = l.get("descriptors")
        r["pains"] = l.get("pains")
        r["tox"] = l.get("tox")
        r["measured"] = l.get("measured")
        results.append(r)
        print("DOCK 4HRA:", r["label"], r.get("affinity_kcal_mol"),
              r.get("ok"), "PAINS:", l.get("pains"), flush=True)
        # incremental save: a kill mid-run must not lose finished ligands
        pipe["docking_partial"] = {"pdb_id": "4HRA", "center": CENTER,
                                   "results": sorted(
                                       results,
                                       key=lambda x: x.get("affinity_kcal_mol", 999))}
        with open(PIPE, "w", encoding="utf-8") as f:
            json.dump(pipe, f, indent=1)
    results.sort(key=lambda x: x.get("affinity_kcal_mol", 999))
    pipe["docking"] = {
        "ok": True, "pdb_id": "4HRA", "resolution": 3.15,
        "center": CENTER,
        "center_note": ("EP6 (pinometostat, chain A res 501) centroid via "
                        "dock._ligand_center — the SAM cofactor pocket of "
                        "human DOT1L, co-crystallised with the reference "
                        "drug itself (Daigle et al., Blood 2013;122:1017-1025)"),
        "box_size": 22.5, "exhaustiveness": 8,
        "correction_note": ("Auto-picked 7S7F (HLA-B*07:02 + DOT1L peptide) "
                            "was the wrong protein; that run was killed and "
                            "preserved as dock-HP-150-2026-11-29-WRONG-TARGET.log. "
                            "Re-docked on 4HRA, DOT1L + pinometostat."),
        "results": results,
    }
    with open(PIPE, "w", encoding="utf-8") as f:
        json.dump(pipe, f, indent=1)
    print("SAVED:", PIPE, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
