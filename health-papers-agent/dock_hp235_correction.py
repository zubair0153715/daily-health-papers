"""HP-235 correction: pipeline ChEMBL retrieval returned no_data (chembl_id n/a)
although CHEMBL4792 (human OX2R, O43614) has thousands of bioactivities --
urllib/proxy flap, verified by curl. This script fetches CHEMBL4792
activities via curl, filters to Ki/IC50 non-agonist records (5WQC is an
antagonist-bound inactive-state structure; suvorexant is an antagonist),
dedupes by molecule, ranks by Morgan similarity to suvorexant (pipeline
logic), docks the top 3 comparators plus EMPA (the 5WQC co-crystallised
ligand, PubChem CID 9981404) as a re-docking control, all at the audited
5WQC centre (40.96, 39.91, -53.57), box 22.5, exhaustiveness 8.
"""
import json
import subprocess
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import chem as C  # noqa: E402
from app.discovery import dock as D  # noqa: E402
from app.discovery import tox as T  # noqa: E402

SUV = "CC1CCN(CCN1C(=O)C2=C(C=CC(=C2)C)N3N=CC=N3)C4=NC5=C(O4)C=CC(=C5)Cl"
CENTER = [40.96, 39.91, -53.57]
OUT = "../hidden_files/dock-HP-235-2026-12-16-corrected.json"


def curl_json(url):
    r = subprocess.run(["curl", "-s", "--max-time", "120", url],
                       capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def main():
    d = curl_json("https://www.ebi.ac.uk/chembl/api/data/activity.json?"
                  "target_chembl_id=CHEMBL4792&pchembl_value__gte=7"
                  "&limit=1000&order_by=-pchembl_value")
    acts = d["activities"]
    print("fetched", len(acts), "total_count", d["page_meta"]["total_count"], flush=True)
    best = {}
    for a in acts:
        if a["standard_type"] not in ("Ki", "IC50"):
            continue
        if (a.get("action_type") or {}).get("action_type") == "AGONIST":
            continue
        mid = a["molecule_chembl_id"]
        if mid not in best or float(a["pchembl_value"]) > float(best[mid]["pchembl_value"]):
            best[mid] = a
    print("dedup Ki/IC50 non-agonist", len(best), flush=True)
    rows = []
    for a in best.values():
        if a["molecule_chembl_id"] == "CHEMBL1083659":  # suvorexant itself
            continue
        sims = C.similarity_to(SUV, [a["canonical_smiles"]])
        rows.append((sims[0][1] if sims else 0.0, a))
    rows.sort(key=lambda x: -x[0])
    picks = rows[:3]
    # EMPA, co-crystallised ligand of 5WQC
    pc = curl_json("https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/"
                   "9981404/property/CanonicalSMILES,MolecularWeight/JSON")
    props = pc["PropertyTable"]["Properties"][0]
    empa_smi = props.get("CanonicalSMILES") or props.get("ConnectivitySMILES")
    print("EMPA SMILES", empa_smi, flush=True)

    entries = []
    for sim, a in picks:
        entries.append({"label": a["molecule_chembl_id"], "smiles": a["canonical_smiles"],
                        "similarity": round(sim, 3),
                        "known_activity": {"type": a["standard_type"],
                                           "value_nM": a["standard_value"],
                                           "pchembl": a["pchembl_value"],
                                           "assay": a["assay_chembl_id"],
                                           "action": (a.get("action_type") or {}).get("action_type")}})
    entries.append({"label": "EMPA (7MA, co-crystallised)", "smiles": empa_smi,
                    "similarity": None,
                    "known_activity": {"type": "Ki (literature)", "value_nM": "1.1",
                                       "pchembl": None, "assay": None, "action": "ANTAGONIST"}})
    for e in entries:
        e["descriptors"] = C.descriptors(e["smiles"])
        e["pains"] = C.pains(e["smiles"])
        tx = T.predict(e["smiles"])
        e["tox"] = {"mode": tx.get("mode"), "max_similarity": tx.get("max_similarity"),
                    "assays": tx.get("assays") if tx.get("ok") else None}
        print("DOCKING", e["label"], flush=True)
        r = D.dock(e["smiles"], "5WQC", CENTER, box_size=22.5)
        e["docking"] = r
        print("  ->", r.get("affinity_kcal_mol"), r.get("poses"), r.get("ok"), flush=True)
        with open(OUT, "w", encoding="utf-8") as f:
            json.dump({"pdb_id": "5WQC", "center": CENTER, "entries": entries}, f, indent=1)
    print("SAVED", OUT, flush=True)


if __name__ == "__main__":
    main()
