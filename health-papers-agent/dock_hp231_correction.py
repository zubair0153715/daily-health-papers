"""HP-231 correction.

Pipeline audit failures (2026-12-19):
1. ChEMBL mapping wrong: pipeline picked CHEMBL2074 (maltase-glucoamylase)
   for KDM1A; correct human KDM1A target is CHEMBL6136 (verified via
   ChEMBL pref_name search). Hence 0 bioactivities, no leads.
2. PDB auto-pick wrong protein: 5AFW is CHD1 chromodomain (chain A) bound
   to a methylated LSD1 peptide fragment (residues 108-119, chain B).
   Centre was the MLY dimethyllysine in the CHD1 pocket (fallback pick in
   dock._ligand_center). Seclidemstat -8.49 there is NOT KDM1A docking.

Correction: fetch CHEMBL6136 activities (pChEMBL>=7) via curl, dedupe,
rank by Morgan similarity to seclidemstat (pipeline logic), dock top 3
leads + seclidemstat + named comparators pulrodemstat (reversible),
iadademstat and bomedemstat (irreversible, tranylcypromine-derived,
covalent FAD adduct in reality -- Vina cannot model that) + co-crystal
ligand 6X0 re-dock control, all at audited 5LHH centre.
5LHH: human KDM1A (chain A) / CoREST RCOR1 (chain B), 3.05 A, reversible
thieno[3,2-b]pyrrole inhibitor 6X0 (37 atoms); FAD A901 excluded from
centre by dock._ligand_center. NOTE receptor prep strips FAD (ATOM only),
so poses may occupy FAD volume -- stated as a limitation in the paper.
Box 22.5, exhaustiveness 8, Vina 1.2.7 (series protocol).
"""
import json
import subprocess
import sys
import urllib.parse

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import chem as C  # noqa: E402
from app.discovery import dock as D  # noqa: E402

SECLIDEMSTAT = "CC(=NNC(=O)C1=CC(=CC=C1)S(=O)(=O)N2CCN(CC2)C)C3=C(C=CC(=C3)Cl)O"
PDB = "5LHH"
OUT = "../hidden_files/dock-HP-231-2026-12-19-corrected.json"


def curl_json(url):
    r = subprocess.run(["curl", "-s", "--retry", "3", "--max-time", "120", url],
                       capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def pubchem_smiles(name):
    q = urllib.parse.quote(name)
    d = curl_json(f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{q}"
                  "/property/CanonicalSMILES,MolecularWeight/JSON")
    p = d["PropertyTable"]["Properties"][0]
    return p["CID"], p.get("CanonicalSMILES") or p.get("ConnectivitySMILES")


def main():
    center = D._ligand_center(D._pdb_path(PDB))
    print("centre", center, flush=True)
    acts = []
    offset = 0
    while offset < 1000:
        d = curl_json("https://www.ebi.ac.uk/chembl/api/data/activity.json?"
                      "target_chembl_id=CHEMBL6136&pchembl_value__gte=7"
                      "&only=molecule_chembl_id,canonical_smiles,standard_type,"
                      "standard_value,pchembl_value,assay_chembl_id"
                      f"&limit=500&offset={offset}&order_by=-pchembl_value")
        acts += d["activities"]
        print("fetched", len(acts), "total", d["page_meta"]["total_count"], flush=True)
        if not d["page_meta"]["next"]:
            break
        offset += 500
    best = {}
    for a in acts:
        if a["standard_type"] not in ("Ki", "IC50") or not a.get("canonical_smiles"):
            continue
        mid = a["molecule_chembl_id"]
        if mid not in best or float(a["pchembl_value"]) > float(best[mid]["pchembl_value"]):
            best[mid] = a
    print("dedup Ki/IC50", len(best), flush=True)
    rows = []
    for a in best.values():
        sims = C.similarity_to(SECLIDEMSTAT, [a["canonical_smiles"]])
        rows.append((sims[0][1] if sims else 0.0, a))
    rows.sort(key=lambda x: -x[0])
    entries = [{"label": "seclidemstat (query, reversible)", "smiles": SECLIDEMSTAT,
                "similarity": 1.0, "known_activity": None, "pubchem_cid": 135565033}]
    for sim, a in rows[:3]:
        entries.append({"label": a["molecule_chembl_id"], "smiles": a["canonical_smiles"],
                        "similarity": round(sim, 3),
                        "known_activity": {"type": a["standard_type"],
                                           "value_nM": a["standard_value"],
                                           "pchembl": a["pchembl_value"],
                                           "assay": a["assay_chembl_id"]}})
    for name, mech in [("pulrodemstat", "reversible"),
                       ("iadademstat", "irreversible covalent FAD"),
                       ("bomedemstat", "irreversible covalent FAD")]:
        cid, smi = pubchem_smiles(name)
        print(name, cid, smi, flush=True)
        entries.append({"label": f"{name} ({mech})", "smiles": smi,
                        "similarity": None, "known_activity": None, "pubchem_cid": cid})
    # co-crystal ligand 6X0 SMILES from RCSB chemcomp
    cc = curl_json("https://data.rcsb.org/rest/v1/core/chemcomp/6X0")
    smi6 = None
    for dsc in cc.get("pdbx_chem_comp_descriptor", []):
        if dsc.get("type") in ("SMILES_CANONICAL", "SMILES"):
            smi6 = dsc["descriptor"]
            break
    print("6X0", smi6, flush=True)
    if smi6:
        entries.append({"label": "6X0 (co-crystal ligand, reversible)",
                        "smiles": smi6, "similarity": None, "known_activity": None})
    for e in entries:
        e["descriptors"] = C.descriptors(e["smiles"])
        e["pains"] = C.pains(e["smiles"])
        print("DOCKING", e["label"], flush=True)
        r = D.dock(e["smiles"], PDB, center, box_size=22.5)
        e["docking"] = r
        print("  ->", r.get("affinity_kcal_mol"), r.get("poses"), r.get("ok"),
              r.get("error"), flush=True)
        with open(OUT, "w", encoding="utf-8") as f:
            json.dump({"pdb_id": PDB, "center": center, "entries": entries}, f, indent=1)
    print("SAVED", OUT, flush=True)


if __name__ == "__main__":
    main()
