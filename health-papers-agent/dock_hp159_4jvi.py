"""HP-159 corrected benchmark dock: PqsR/MvfR at 4JVI (2.9 A), 2026-12-12.

AUDIT (why this script, not run_docking.py output):
1. run_docking.py --target "Quinolone signal response protein PqsR (MvfR)"
   -> target_not_found, no UniProt/ChEMBL hit for that phrase
   (dock-HP-159-2026-12-12.json preserved).
2. run_pipeline("Transcriptional regulator MvfR") -> UniProt CORRECT
   (Q9I4X0, MVFR_PSEAE, Pseudomonas aeruginosa PAO1) but ChEMBL target
   WRONG: CHEMBL2074 human maltase-glucoamylase, 55 ligands. Those leads
   are human-enzyme inhibitors and are EXCLUDED here.
3. Correct ChEMBL target found by direct search: CHEMBL2424500
   "Transcriptional regulator MvfR", Pseudomonas aeruginosa PA14,
   303 activities. Benchmark = 5 most potent pChEMBL entries
   (inverse-agonist IC50s) + query + native agonists.
Query: 3-amino-7-chloro-2-nonylquinazolin-4(3H)-one (3NH2-7Cl-C9QZN),
the 4JVI co-crystallised antagonist (Ilangovan et al. 2013), PubChem
CID 71627415. "M64" does not resolve in PubChem (404) -> not query.
Centre: QZN chain-A centroid (22 atoms) = _ligand_center exactly.
Agonists HHQ/PQS/NHQ docked same centre: docking cannot tell agonist
from antagonist -- the paper's honest core.
"""
import json, sys, urllib.parse, urllib.request
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams

GOAL = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts"
OUT = GOAL + "/hidden_files/dock-HP-159-2026-12-12-4jvi.json"
PDB = "4JVI"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "LeadForge-research/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r: return json.load(r)

def pubchem(name):
    return get("https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/"
               + urllib.parse.quote(name) + "/property/Title,MolecularFormula,MolecularWeight,ConnectivitySMILES/JSON")["PropertyTable"]["Properties"][0]

_p = FilterCatalogParams(); _p.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS)
_fc = FilterCatalog(_p)
def props(smi):
    m = Chem.MolFromSmiles(smi)
    if m is None: return {}
    return {"mw": round(Descriptors.MolWt(m), 2), "logp": round(Crippen.MolLogP(m), 2),
            "lipinski_violations": sum([Descriptors.MolWt(m) > 500, Crippen.MolLogP(m) > 5,
                                        Lipinski.NumHDonors(m) > 5, Lipinski.NumHAcceptors(m) > 10]),
            "pains": [e.GetDescription() for e in _fc.GetMatches(m)]}

def main():
    acts = get("https://www.ebi.ac.uk/chembl/api/data/activity.json?target_chembl_id=CHEMBL2424500&limit=1000")["activities"]
    print("CHEMBL2424500 activities:", len(acts), flush=True)
    best = {}
    for a in acts:
        if a.get("pchembl_value") and a.get("canonical_smiles"):
            k = a["molecule_chembl_id"]
            if k not in best or float(a["pchembl_value"]) > float(best[k]["pchembl_value"]): best[k] = a
    top = sorted(best.values(), key=lambda x: -float(x["pchembl_value"]))[:5]
    jobs = []
    for a in top:
        jobs.append((a["molecule_chembl_id"], a["canonical_smiles"],
                     {"known_activity": f"{a['standard_type']} {a['standard_value']} {a['standard_units']} (pChEMBL {a['pchembl_value']})",
                      "assay": a["assay_description"], "role": "ChEMBL inverse agonist/antagonist"}))
        print("TOP", jobs[-1][0], jobs[-1][2]["known_activity"], flush=True)
    q = pubchem("3-amino-7-chloro-2-nonylquinazolin-4(3H)-one"); print("QUERY", q, flush=True)
    jobs.append(("QUERY 3NH2-7Cl-C9QZN (antagonist)", q["ConnectivitySMILES"], {"pubchem": q, "role": "co-crystallised antagonist"}))
    for name, role in [("2-heptyl-4-hydroxyquinoline", "HHQ (native agonist)"),
                       ("2-heptyl-3-hydroxy-4-quinolone", "PQS (native agonist)"),
                       ("2-nonyl-4-hydroxyquinoline", "NHQ (native agonist)")]:
        p = pubchem(name); print(role, p, flush=True)
        jobs.append((role, p["ConnectivitySMILES"], {"pubchem": p, "role": "native agonist"}))

    pdb_path = D._pdb_path(PDB)
    pts = [(float(l[30:38]), float(l[38:46]), float(l[46:54])) for l in open(pdb_path)
           if l.startswith("HETATM") and l[17:20].strip() == "QZN" and l[21].strip() == "A"]
    center = [round(sum(p[i] for p in pts)/len(pts), 2) for i in range(3)]
    auto = [round(c, 2) for c in D._ligand_center(pdb_path)]
    print(f"CENTRE QZN chain A {len(pts)} atoms {center}; _ligand_center {auto}", flush=True)

    out = {"audit": {"run_docking_target_phrase": "target_not_found (dock-HP-159-2026-12-12.json)",
                     "pipeline_uniprot": "Q9I4X0 MVFR_PSEAE Pseudomonas aeruginosa PAO1 (correct)",
                     "pipeline_chembl": "CHEMBL2074 human maltase-glucoamylase (WRONG - leads excluded)",
                     "correct_chembl": "CHEMBL2424500 Transcriptional regulator MvfR, P. aeruginosa PA14, 303 activities"},
           "docking": {"ok": True, "pdb_id": PDB, "resolution": 2.9, "center": center,
                       "centre_source": f"QZN chain A centroid ({len(pts)} atoms); _ligand_center={auto}",
                       "organism": "Pseudomonas aeruginosa", "results": []}}
    for label, smi, meta in jobs:
        r = D.dock(smi, PDB, center, box_size=22.5)
        r["label"] = label; r["smiles"] = smi; r.update(meta); r.update(props(smi))
        out["docking"]["results"].append(r)
        with open(OUT, "w") as f: json.dump(out, f, indent=1, default=str)
        print("DOCK:", label, r.get("affinity_kcal_mol"), r.get("poses"), "PAINS", r.get("pains"), r.get("ok"), flush=True)
    print("SAVED:", OUT)

if __name__ == "__main__":
    main()
