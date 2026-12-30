import json, sys, urllib.request, urllib.parse, time
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
sys.path.insert(0, ".")
from app.discovery import dock as D
from bench_2026_12_29 import hetatm, pubchem, pains
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen

PDB = "5UHB"
CENTER = [164.1, 163.34, 20.42]
pipe = json.load(open("../hidden_files/dock-HP-294-2026-12-30.json"))
leads = [l for l in pipe["leads"] if l["label"] != "QUERY"][:4]
result = {"pdb": PDB, "center_used": CENTER, "exhaustiveness": 4,
          "note": "Exhaustiveness 4 (not series-standard 8) because rifamycin macrocycles did not finish one ligand in >17 min at exhaustiveness 8 on 2026-12-30; identical protocol for every compound here.",
          "hetatm": hetatm(PDB), "compounds": []}
print("HETATM", result["hetatm"], flush=True)
items = []
for name in ["metformin", "rifampicin"]:
    cid, smi = pubchem(name)
    items.append((name, cid, smi, "control/query"))
for l in leads:
    items.append((l["label"], None, l["smiles"], f"pipeline lead sim {l.get('similarity')} {l.get('known_activity')}"))
for name, cid, smi, role in items:
    m = Chem.MolFromSmiles(smi)
    t0 = time.time()
    r = D.dock(smi, PDB, CENTER, box_size=22.5, exhaustiveness=4)
    entry = {"name": name, "cid": cid, "role": role, "smiles": smi,
             "mw": round(Descriptors.MolWt(m), 1), "logp": round(Crippen.MolLogP(m), 2),
             "pains": pains(smi), "dock": r, "seconds": round(time.time() - t0)}
    result["compounds"].append(entry)
    print(name, cid, r.get("affinity_kcal_mol"), r.get("poses"), entry["mw"], entry["logp"], entry["pains"], entry["seconds"], role, flush=True)
    json.dump(result, open("extra-HP-294.json", "w"), indent=1)
print("SAVED extra-HP-294.json")
