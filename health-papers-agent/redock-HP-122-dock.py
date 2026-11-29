"""HP-122 step 2 (resilient): dock selected lead ranks against SmHDAC8
(PDB auto-pick via D.find_pdb_for_uniprot('A5H660'), same protocol as
run_docking.py: Vina 1.2.7, 22.5 A box, exhaustiveness 8, best of 3 poses).
Saves after EVERY ligand to dock-HP-122-2026-11-29-docking.json so a VM
replacement mid-run loses at most one ligand. Merges into the main dock JSON.

Usage:
  python redock-HP-122-dock.py --ranks 1,2        # dock leads with these ranks
  python redock-HP-122-dock.py --ranks 5 --query  # also dock the QUERY ligand
"""
import argparse
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D  # noqa: E402

BASE = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files"
MAIN = f"{BASE}/dock-HP-122-2026-11-29.json"
DOCK = f"{BASE}/dock-HP-122-2026-11-29-docking.json"


def load_docking():
    try:
        with open(DOCK, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"ok": True, "pdb_id": None, "resolution": None, "center": None,
                "results": []}


def save_docking(docking):
    with open(DOCK, "w", encoding="utf-8") as f:
        json.dump(docking, f, indent=1)
    # also merge into the main JSON so it always holds the latest state
    try:
        with open(MAIN, encoding="utf-8") as f:
            main = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        main = {}
    main["docking"] = docking
    with open(MAIN, "w", encoding="utf-8") as f:
        json.dump(main, f, indent=1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ranks", required=True,
                    help="comma-separated lead ranks to dock, e.g. 1,2")
    ap.add_argument("--query", action="store_true",
                    help="also dock the QUERY ligand (vorinostat)")
    args = ap.parse_args()

    with open(MAIN, encoding="utf-8") as f:
        main = json.load(f)
    leads = main.get("leads") or []
    by_rank = {l.get("rank"): l for l in leads}
    wanted = [by_rank[int(r)] for r in args.ranks.split(",") if int(r) in by_rank]
    if args.query:
        q = next((l for l in leads if l.get("label") == "QUERY"), None)
        if q and q not in wanted:
            wanted.append(q)

    docking = load_docking()
    if not docking.get("pdb_id"):
        info = D.find_pdb_for_uniprot("A5H660")
        print("PDB_INFO:", info, flush=True)
        if not info.get("pdb_id") or not info.get("center"):
            print("DOCKING FAILED: no ligand-bound PDB", flush=True)
            docking.update({"ok": False, "error": "no_ligand_site",
                            "pdb_id": info.get("pdb_id"), "results": []})
            save_docking(docking)
            return 1
        docking.update({"ok": True, "pdb_id": info["pdb_id"],
                        "resolution": info["resolution"],
                        "center": [round(c, 2) for c in info["center"]]})
        save_docking(docking)
    pdb_id, center = docking["pdb_id"], docking["center"]
    print("DOCKING vs", pdb_id, "center", center, flush=True)

    done = {r.get("label") for r in docking.get("results", [])}
    for l in wanted:
        label = l.get("label")
        if label in done:
            print("  SKIP (already docked):", label, flush=True)
            continue
        r = D.dock(l["smiles"], pdb_id, center, box_size=22.5)
        r["label"] = label
        r["rank"] = l.get("rank")
        docking["results"].append(r)
        docking["results"].sort(key=lambda x: x.get("affinity_kcal_mol", 999))
        save_docking(docking)
        print("  DOCK:", label, r.get("affinity_kcal_mol"), r.get("ok"),
              flush=True)
    print("DOCKING_SAVED:", DOCK, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
