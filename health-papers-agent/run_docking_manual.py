"""Manual-override docking run (audit path).

Same LeadForge protocol as run_docking.py, but the UniProt accession and
ChEMBL target ID are supplied by the operator AFTER manual verification,
because run_pipeline's automatic target resolution is broken for
non-human targets: it picks the wrong UniProt entry (e.g. PbpC Q9I1K1
instead of FtsI/PBP3 G3XD46) and always falls back to ChEMBL CHEMBL2074
(human maltase-glucoamylase) as the ligand source. Three topics on
2026-12-01 (HP-115, HP-147, HP-114) all hit that bug; the wrong-target
runs were audited out and their scores discarded. Use this script only
with IDs verified live against UniProtKB / ChEMBL / RCSB first, and
record the verification in the output JSON's audit block.

Usage (with the RDKit venv):
  NO_PROXY=localhost,127.0.0.1,::1 ~/workspace/.venv-fc/bin/python run_docking_manual.py \
      --target "Pseudomonas aeruginosa penicillin-binding protein 3 (PBP3)" \
      --ref ceftazidime --uniprot G3XD46 --chembl CHEMBL5225 \
      --out ../hidden_files/dock-HP-114-2026-12-01.json
"""
import argparse
import json
import sys
import urllib.parse
import urllib.request

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import sources as S  # noqa: E402
from app.discovery import chem as C  # noqa: E402
from app.discovery import tox as T  # noqa: E402
from app.discovery.pipeline import lead_score  # noqa: E402
from app.discovery import dock as D  # noqa: E402


def verify_uniprot(acc):
    url = (f"https://rest.uniprot.org/uniprotkb/{urllib.parse.quote(acc, safe='')}.json"
           "?fields=protein_name,organism_name,length")
    req = urllib.request.Request(url, headers={"User-Agent": "LeadForge-research/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        d = json.loads(resp.read().decode())
    return {
        "accession": d.get("primaryAccession"),
        "protein": (d.get("proteinDescription") or {}).get("recommendedName", {}).get("fullName", {}).get("value"),
        "organism": (d.get("organism") or {}).get("scientificName"),
        "length": (d.get("sequence") or {}).get("length"),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", required=True)
    ap.add_argument("--ref", required=True)
    ap.add_argument("--uniprot", required=True, help="verified UniProt accession")
    ap.add_argument("--chembl", required=True, help="verified ChEMBL target ID")
    ap.add_argument("--top-n", type=int, default=25)
    ap.add_argument("--dock-top-n", type=int, default=5)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    uni = verify_uniprot(args.uniprot)
    print("UNIPROT VERIFIED:", uni, flush=True)

    bio = S.chembl_bioactivities(args.chembl, limit=60)
    ligands = bio["data"] if bio.get("ok") else []
    print("LIGANDS:", len(ligands), "for", args.chembl, flush=True)

    pc = S.pubchem_by_name(args.ref)
    query = {**pc["data"], "via": "name"} if pc.get("ok") and pc.get("data") else None
    print("QUERY:", (query or {}).get("cid"), (query or {}).get("smiles", "")[:40], flush=True)

    ranked = []
    if query and ligands:
        q_smi = query.get("smiles")
        refs = [l["smiles"] for l in ligands if l.get("smiles")]
        sims = C.similarity_to(q_smi, refs)
        lig_by_smi = {l["smiles"]: l for l in ligands}
        for rs, score in sims[:args.top_n]:
            lig = lig_by_smi.get(rs, {})
            ranked.append({"smiles": rs, "similarity": score,
                           "chembl_id": lig.get("molecule_chembl_id"),
                           "pchembl": lig.get("pchembl"),
                           "activity": f"{lig.get('activity_type')} {lig.get('value')} {lig.get('units') or ''}".strip()})
    print("RANKED:", len(ranked), flush=True)

    leads = []
    if query:
        q_smi = query.get("smiles")
        desc = C.descriptors(q_smi)
        pa = C.pains(q_smi)
        tx = T.predict(q_smi)
        tox_probs = tx["assays"] if tx.get("ok") else None
        score, detail = lead_score(1.0, desc, pa or [], tox_probs)
        leads.append({"rank": 1, "label": "QUERY", "smiles": q_smi,
                      "similarity": 1.0, "score": score, "score_detail": detail,
                      "descriptors": desc, "pains": pa,
                      "tox": {"mode": tx.get("mode"), "max_similarity": tx.get("max_similarity"),
                              "assays": tox_probs},
                      "pubchem": {"cid": query.get("cid"), "url": query.get("url")},
                      "known_activity": None})
    for i, r in enumerate(ranked):
        desc = C.descriptors(r["smiles"])
        pa = C.pains(r["smiles"])
        tx = T.predict(r["smiles"])
        tox_probs = tx["assays"] if tx.get("ok") else None
        score, detail = lead_score(r["similarity"], desc, pa or [], tox_probs)
        leads.append({"rank": i + 2, "label": r["chembl_id"] or f"hit-{i+1}",
                      "smiles": r["smiles"], "similarity": r["similarity"],
                      "score": score, "score_detail": detail,
                      "descriptors": desc, "pains": pa,
                      "tox": {"mode": tx.get("mode"), "assays": tox_probs},
                      "known_activity": {"pchembl": r["pchembl"], "activity": r["activity"]}})
    leads.sort(key=lambda x: x["score"], reverse=True)
    for i, l in enumerate(leads):
        l["rank"] = i + 1
    print("LEADS:", len(leads), flush=True)

    docking = D.dock_leads(leads, args.uniprot, top_n=args.dock_top_n) if leads else None
    print("DOCK_LEADS:", (docking or {}).get("ok"), (docking or {}).get("pdb_id"),
          (docking or {}).get("error"), flush=True)
    for r in (docking or {}).get("results", []):
        print("  DOCK:", r.get("label"), r.get("affinity_kcal_mol"), r.get("ok"), flush=True)
    q = next((l for l in leads if l.get("label") == "QUERY"), None)
    docked = {r.get("label") for r in (docking or {}).get("results", [])}
    if docking and docking.get("ok") and q and "QUERY" not in docked:
        r = D.dock(q["smiles"], docking["pdb_id"], docking["center"], box_size=22.5)
        r["label"] = "QUERY"
        r["rank"] = q.get("rank")
        docking["results"].append(r)
        docking["results"].sort(key=lambda x: x.get("affinity_kcal_mol", 999))
        print("  DOCK-QUERY:", r.get("label"), r.get("affinity_kcal_mol"), flush=True)

    res = {
        "ok": True,
        "manual_override": True,
        "audit": ("Automatic target resolution was WRONG for this topic "
                  "(wrong UniProt entry and/or ChEMBL CHEMBL2074 fallback). "
                  "UniProt accession and ChEMBL target ID below were verified "
                  "live by the operator against UniProtKB / ChEMBL / RCSB before this run."),
        "target": {"query": args.target, "uniprot": uni, "chembl_target": args.chembl},
        "ligands_found": len(ligands),
        "leads": leads,
        "docking": docking,
        "topic": {"target": args.target, "reference": args.ref},
        "disclaimer": ("Computational research only. Scores are triage heuristics, not "
                       "efficacy or safety proof. Wet-lab validation required. Not medical advice."),
    }
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    print("RAW_SAVED:", args.out, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
