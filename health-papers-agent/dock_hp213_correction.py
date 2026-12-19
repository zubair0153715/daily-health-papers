"""HP-213 correction: pipeline correctly identified human MAT2A (P31153,
CHEMBL3313835) and auto-picked PDB 7RWG (0.97 A, human MAT2A + SAM +
allosteric inhibitor AGI-43192/7UN); centre (-2.50, 5.60, -45.94) is the
7UN centroid, SAM correctly excluded. FAULT: 7RWG asymmetric unit is ONE
protomer; MAT2A is an obligate dimer and the allosteric pocket sits at the
dimer interface (two symmetric inhibitor copies per dimer), so ATOM-only
receptor prep docked into a half-pocket missing the partner protomer.
Corrected run: PDB 7KCC (1.32 A, human MAT2A + SAM + AG-270/WBG), receptor
= author-determined biological dimer generated with the REMARK 350 BIOMT
operators (identity + (-x,-y,z)), centre = chain-A WBG centroid via
dock._ligand_center (SAM excluded by design). Dock AG-270 (re-dock control)
+ 4 pipeline leads + named comparators (PubChem-verified live below).
Same Vina protocol: box 22.5 A, exhaustiveness 8, 3 poses.
"""
import json, os, subprocess, sys, urllib.parse, urllib.request
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams

def pubchem(name):
    url = ("https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/"
           + urllib.parse.quote(name) +
           "/property/ConnectivitySMILES,IsomericSMILES/JSON")
    req = urllib.request.Request(url, headers={"User-Agent": "LeadForge-research/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        d = json.loads(r.read().decode())
    p = d["PropertyTable"]["Properties"][0]
    return p["CID"], p.get("IsomericSMILES") or p.get("ConnectivitySMILES") or p.get("CanonicalSMILES")

# pipeline leads (SMILES from dock-HP-213-2026-12-19.json)
pipe = json.load(open("../hidden_files/dock-HP-213-2026-12-19.json"))
leads = {l["label"]: l for l in pipe["leads"]}
COMPOUNDS = []
cid, smi = pubchem("AG-270")
print("AG-270 PubChem", cid, smi, flush=True)
COMPOUNDS.append(("AG-270", cid, smi,
                  "query; co-crystallised ligand WBG in 7KCC (re-dock control); "
                  "investigational, phase 1, development paused (Gounder 2025)"))
for lab in ("CHEMBL4573938", "CHEMBL4585665", "CHEMBL4558617", "CHEMBL4568226"):
    COMPOUNDS.append((lab, None, leads[lab]["smiles"],
                      f"pipeline ChEMBL lead rank {leads[lab]['rank']}"))
for name, note in [
    ("PF-9366", "first allosteric MAT2A inhibitor (Quinlan 2017, PDB 5UGH); tool compound"),
    ("AGI-43192", "next-generation MAT2A lead, co-crystal ligand 7UN in 7RWG (Li 2022); preclinical"),
    ("IDE397", "clinical-stage MAT2A inhibitor, phase 1/2 MTAP-deleted UC/NSCLC; investigational"),
    ("cycloleucine", "weak methionine-analogue MAT inhibitor, active-site class; weak/site control"),
]:
    try:
        cid, smi = pubchem(name)
        print(name, "PubChem", cid, smi, flush=True)
        COMPOUNDS.append((name, cid, smi, note))
    except Exception as e:
        print(name, "PubChem lookup FAILED:", e, flush=True)

params = FilterCatalogParams()
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_A)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_B)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_C)
catalog = FilterCatalog(params)

pdb_path = D._pdb_path("7KCC")
center = D._ligand_center(pdb_path)
print("7KCC centre (dock._ligand_center, WBG):", center, flush=True)

# Build biological dimer: BIOMT op1 identity (chain A), op2 (-x,-y,z) (chain B)
dimer = "/tmp/7KCC_dimer.pdb"
atoms = [l for l in open(pdb_path) if l.startswith("ATOM")]
with open(dimer, "w") as g:
    for line in atoms:
        g.write(line)
    for line in atoms:
        x, y, z = float(line[30:38]), float(line[38:46]), float(line[46:54])
        g.write(line[:21] + "B" + line[22:30] +
                f"{-x:8.3f}{-y:8.3f}{z:8.3f}" + line[54:])
    g.write("END\n")
rec_pdbqt = "/tmp/7KCC_dimer_rec.pdbqt"
if os.path.exists(rec_pdbqt):
    os.remove(rec_pdbqt)
D._prep_receptor(dimer, rec_pdbqt)

def dock_dimer(smiles):
    tag = abs(hash(smiles)) % 10**8
    lig = f"/tmp/lig_hp213_{tag}.pdbqt"
    outp = f"/tmp/out_hp213_{tag}.pdbqt"
    try:
        D._prep_ligand(smiles, lig)
        cmd = [D._vina_binary(), "--receptor", rec_pdbqt, "--ligand", lig,
               "--center_x", str(center[0]), "--center_y", str(center[1]),
               "--center_z", str(center[2]), "--size_x", "22.5",
               "--size_y", "22.5", "--size_z", "22.5",
               "--exhaustiveness", "8", "--num_modes", "3", "--out", outp]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
        if r.returncode != 0:
            return {"ok": False, "error": f"vina failed: {(r.stderr or '')[:150]}"}
        affs, in_table = [], False
        for line in (r.stdout or "").splitlines():
            if "-----+------------" in line:
                in_table = True
                continue
            if in_table:
                parts = line.split()
                if len(parts) >= 2 and parts[0].isdigit():
                    try:
                        affs.append(float(parts[1]))
                    except ValueError:
                        pass
                elif line.strip().startswith("Writing"):
                    break
        if not affs:
            return {"ok": False, "error": "no poses parsed"}
        return {"ok": True, "affinity_kcal_mol": round(affs[0], 2),
                "poses": [round(a, 2) for a in affs], "pdb_id": "7KCC-dimer"}
    except Exception as e:
        return {"ok": False, "error": str(e)[:200]}
    finally:
        for p in (lig, outp):
            try:
                os.remove(p)
            except OSError:
                pass

results = []
for name, cid, smiles, note in COMPOUNDS:
    mol = Chem.MolFromSmiles(smiles)
    pains = [e.GetDescription() for e in catalog.GetMatches(mol)] if mol else ["unparseable"]
    desc = {
        "mw": round(Descriptors.MolWt(mol), 2),
        "logp": round(Crippen.MolLogP(mol), 2),
        "hbd": Lipinski.NumHDonors(mol),
        "hba": Lipinski.NumHAcceptors(mol),
        "lipinski_violations": int(Descriptors.MolWt(mol) > 500) + int(Crippen.MolLogP(mol) > 5)
        + int(Lipinski.NumHDonors(mol) > 5) + int(Lipinski.NumHAcceptors(mol) > 10),
    }
    r = dock_dimer(smiles)
    print(name, r, flush=True)
    results.append({"name": name, "pubchem_cid": cid, "smiles": smiles,
                    "literature": note, "descriptors": desc, "pains": pains,
                    "docking_7KCC_dimer_allosteric_site": r})

out = {
    "topic": "HP-213 MAT2A correction",
    "fault": "Pipeline: human MAT2A P31153 / CHEMBL3313835 correct; auto-picked "
             "7RWG (0.97 A, MAT2A + SAM + AGI-43192/7UN), centre = 7UN centroid "
             "(-2.50, 5.60, -45.94), SAM excluded - centre correct. But ASU is "
             "one protomer and the allosteric pocket is at the dimer interface, "
             "so docking used a half-pocket. Pipeline monomer scores: AG-270 "
             "-7.91, leads -7.21 to -7.65 kcal/mol.",
    "structure": {"pdb_id": "7KCC", "resolution_A": 1.32,
                  "protein": "human MAT2A (P31153) + SAM + AG-270 (WBG), "
                             "author-determined biological dimer via REMARK 350 "
                             "BIOMT (identity + (-x,-y,z))",
                  "site": "allosteric dimer-interface pocket, chain-A copy",
                  "centre": [round(c, 2) for c in center],
                  "centre_ligand": "WBG (AG-270) chain A residue 408; SAM A407 excluded"},
    "protocol": "AutoDock Vina 1.2.7, box 22.5 A, exhaustiveness 8, 3 poses; "
                "receptor = BIOMT-generated dimer, ATOM-only prep (SAM stripped)",
    "results": results,
}
with open("../hidden_files/dock-HP-213-2026-12-19-CORRECTED.json", "w") as f:
    json.dump(out, f, indent=1)
print("SAVED corrected json")
