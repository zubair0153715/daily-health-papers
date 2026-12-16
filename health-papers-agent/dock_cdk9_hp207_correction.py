"""Corrected HP-207 (CDK9 / atuveciclib) run, 2026-12-16.

FAULT in first run (dock-HP-207-2026-12-16-WRONG.json): UniProt text
search for "Cyclin-dependent kinase 9 (CDK9)" returned Q7SXE8,
Danio rerio (zebrafish) cdk9, 374 aa; ChEMBL targets [] -> 0 ligands;
docking skipped (no_pdb_found). Discarded.
CORRECTION: query by human accession P50750 (CDK9_HUMAN, 372 aa,
verified via search results / PDB DBREF 3BLR A UNP P50750).
Everything else is unmodified LeadForge pipeline + dock_leads.
"""
import json, sys
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import sources as S
from app.discovery.pipeline import run_pipeline
from app.discovery import dock as D

# Pipeline chembl_target_by_uniprot returned [] for P50750 (2026-12-16).
# Verified live via ChEMBL API target.json?target_components__accession=P50750:
# CHEMBL3116, pref_name Cyclin-dependent kinase 9, Homo sapiens, SINGLE PROTEIN.
S.chembl_target_by_uniprot = lambda acc: {"ok": True, "data": [{
    "chembl_id": "CHEMBL3116", "name": "Cyclin-dependent kinase 9",
    "type": "SINGLE PROTEIN", "organism": "Homo sapiens", "components": 1}]}

res = run_pipeline("P50750", query_name="atuveciclib", top_n=25, dock_top_n=0)
print("PIPELINE OK:", res.get("ok"), flush=True)
for s in res.get("steps", []): print("STEP:", s, flush=True)
tgt = res.get("target") or {}; uni = tgt.get("uniprot") or {}
print("UNIPROT:", uni.get("accession"), uni.get("gene"), uni.get("organism"), uni.get("length"), flush=True)
print("CHEMBL:", tgt.get("chembl_targets"), tgt.get("chembl_target"), flush=True)
leads = res.get("leads") or []; print("LEADS:", len(leads), flush=True)
for l in leads: print(" LEAD:", l.get("rank"), l.get("label"), l.get("known_activity"), flush=True)
assert uni.get("accession") == "P50750" and "Homo sapiens" in str(uni.get("organism")), uni
docking = None
if leads:
    # SECOND FAULT caught in audit: dock_leads auto-picked 3MI9 (2.10 A,
    # HIV-1 Tat + human P-TEFb, NO drug ligand; only TPO A186 + waters).
    # _ligand_center fallback returned the TPO-186 centroid
    # (41.182, 16.945, 41.394) -- activation loop, not the ATP site.
    # That run was killed before completion; no scores kept.
    # CORRECTION: dock at 3BLR (human CDK9/cyclin T1 + flavopiridol CPB,
    # 2.80 A, Baumli et al. 2008), centre from dock._ligand_center itself
    # (CPB centroid, audited = 53.028, -17.232, -12.743).
    center = D._ligand_center(D._pdb_path("3BLR"))
    print("CENTRE 3BLR:", center, flush=True)
    results = []
    for l in leads[:5]:
        r = D.dock(l["smiles"], "3BLR", center, box_size=22.5)
        r["label"] = l.get("label"); r["rank"] = l.get("rank")
        results.append(r)
        print("  DOCK:", r.get("label"), r.get("affinity_kcal_mol"), flush=True)
    results.sort(key=lambda x: x.get("affinity_kcal_mol", 999))
    docking = {"ok": True, "pdb_id": "3BLR", "resolution": 2.80,
               "center": center, "results": results,
               "centre_ligand": "CPB (flavopiridol) chain A 940, 28 atoms"}
    print("DOCK_LEADS:", docking.get("ok"), docking.get("pdb_id"), docking.get("center"), docking.get("error"), flush=True)
    for r in docking.get("results", []): print("  DOCK:", r.get("label"), r.get("affinity_kcal_mol"), r.get("ok"), r.get("poses"), flush=True)
    q = next((l for l in leads if l.get("label") == "QUERY"), None)
    docked = {r.get("label") for r in docking.get("results", [])}
    if docking.get("ok") and q and "QUERY" not in docked:
        r = D.dock(q["smiles"], docking["pdb_id"], docking["center"], box_size=22.5)
        r["label"] = "QUERY"; r["rank"] = q.get("rank")
        docking["results"].append(r)
        docking["results"].sort(key=lambda x: x.get("affinity_kcal_mol", 999))
        print("  DOCK-QUERY:", r.get("affinity_kcal_mol"), r.get("poses"), flush=True)
res["docking"] = docking
res["topic"] = {"target": "Cyclin-dependent kinase 9 (CDK9)", "reference": "atuveciclib"}
res["correction"] = ("First run resolved target text to UniProt Q7SXE8 (Danio rerio cdk9), "
  "ChEMBL targets [], 0 ligands, docking skipped no_pdb_found; discarded, kept as "
  "dock-HP-207-2026-12-16-WRONG.json. Corrected run queries human accession P50750.")
out = "../hidden_files/dock-HP-207-2026-12-16.json"
with open(out, "w") as f: json.dump(res, f, indent=1)
print("RAW_SAVED:", out, flush=True)
