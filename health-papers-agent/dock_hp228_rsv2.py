"""HP-228 corrected run 2: pipeline found no PDB for RSV L; 6PZK/6UEN chain A
ends at residue ~1460 so the PC786 resistance residue Tyr1631 is absent from
every L-P structure checked. Ligand-bound structure 9N36 (2.72 A cryo-EM,
spiroindolinone compound 22 in a palm-domain pocket, J Virol 2025) is
mmCIF-only, so ATOM records were converted to PDB format here and docking
centred on the co-modelled ligand A1BVR centroid. Same Vina protocol
(box 22.5, exhaustiveness 8, 3 poses); receptor ATOM-only.
"""
import json, os, shlex, subprocess, sys, urllib.request, urllib.parse
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams

cif = "/tmp/9N36.cif"
if not os.path.exists(cif):
    data = urllib.request.urlopen("https://files.rcsb.org/download/9N36.cif", timeout=120).read()
    open(cif, "wb").write(data)
lines = open(cif).read().splitlines()
hdr, i = [], 0
while i < len(lines):
    if lines[i].startswith("_atom_site."):
        while i < len(lines) and lines[i].startswith("_atom_site."):
            hdr.append(lines[i].strip()); i += 1
        break
    i += 1
pdb_out, lig_pts, serial = "/tmp/9N36_converted.pdb", [], 0
with open(pdb_out, "w") as g:
    while i < len(lines) and (lines[i].startswith("ATOM") or lines[i].startswith("HETATM")):
        d = dict(zip(hdr, shlex.split(lines[i]))); i += 1
        x, y, z = (float(d[f"_atom_site.Cartn_{a}"]) for a in "xyz")
        if d["_atom_site.group_PDB"] == "HETATM":
            if d["_atom_site.label_comp_id"] == "A1BVR":
                lig_pts.append((x, y, z))
            continue
        serial += 1
        aname = d['_atom_site.auth_atom_id']
        aname = aname if len(aname) == 4 else f" {aname:<3s}"
        g.write(f"ATOM  {serial:5d} {aname} "
                f"{d['_atom_site.auth_comp_id']:>3s} {d['_atom_site.auth_asym_id']}"
                f"{int(d['_atom_site.auth_seq_id']):4d}    {x:8.3f}{y:8.3f}{z:8.3f}"
                f"  1.00  0.00           {d['_atom_site.type_symbol']:>2s}\n")
    g.write("END\n")
center = [round(sum(p[k] for p in lig_pts) / len(lig_pts), 2) for k in range(3)]
print("A1BVR atoms:", len(lig_pts), "centre:", center, flush=True)

# Trim to chain A (L protein): full L+P conversion fails RDKit valence check
# at a chain junction; palm pocket is entirely in L. Disclosed in paper.
chain_a = "/tmp/9N36_chainA.pdb"
with open(pdb_out) as f, open(chain_a, "w") as g:
    for line in f:
        if line.startswith("ATOM") and line[21] == "A":
            g.write(line)
    g.write("TER\nEND\n")
pdb_out = chain_a
rec = "/tmp/9N36_rec.pdbqt"
if os.path.exists(rec):
    os.remove(rec)
D._prep_receptor(pdb_out, rec)

def dock(smiles):
    tag = abs(hash(smiles)) % 10**8
    lig, outp = f"/tmp/lig_hp228_{tag}.pdbqt", f"/tmp/out_hp228_{tag}.pdbqt"
    try:
        D._prep_ligand(smiles, lig)
        cmd = [D._vina_binary(), "--receptor", rec, "--ligand", lig,
               "--center_x", str(center[0]), "--center_y", str(center[1]),
               "--center_z", str(center[2]), "--size_x", "22.5", "--size_y", "22.5",
               "--size_z", "22.5", "--exhaustiveness", "8", "--num_modes", "3",
               "--out", outp]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
        if r.returncode != 0:
            return {"ok": False, "error": (r.stderr or "")[:150]}
        affs, in_table = [], False
        for line in (r.stdout or "").splitlines():
            if "-----+------------" in line:
                in_table = True; continue
            if in_table:
                parts = line.split()
                if len(parts) >= 2 and parts[0].isdigit():
                    affs.append(float(parts[1]))
                elif line.strip().startswith("Writing"):
                    break
        return {"ok": bool(affs), "affinity_kcal_mol": round(affs[0], 2) if affs else None,
                "poses": [round(a, 2) for a in affs], "pdb_id": "9N36"}
    except Exception as e:
        return {"ok": False, "error": str(e)[:200]}
    finally:
        for p in (lig, outp):
            try: os.remove(p)
            except OSError: pass

params = FilterCatalogParams()
for c in (FilterCatalogParams.FilterCatalogs.PAINS_A,
          FilterCatalogParams.FilterCatalogs.PAINS_B,
          FilterCatalogParams.FilterCatalogs.PAINS_C):
    params.AddCatalog(c)
catalog = FilterCatalog(params)

def pubchem(name):
    q = urllib.parse.quote(name)
    url = (f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{q}"
           "/property/CanonicalSMILES,ConnectivitySMILES/JSON")
    with urllib.request.urlopen(url, timeout=60) as r:
        d = json.load(r)
    p = d["PropertyTable"]["Properties"][0]
    return p["CID"], p.get("CanonicalSMILES") or p.get("ConnectivitySMILES")

compounds = []
for name in ["PC786", "ribavirin", "lumicitabine"]:
    try:
        cid, smi = pubchem(name); compounds.append((name, cid, smi, "named comparator"))
    except Exception as e:
        print(name, "PUBCHEM FAIL", e, flush=True)
pipe = json.load(open("../hidden_files/dock-HP-228-2026-12-18.json"))
for lead in pipe["leads"][1:5]:
    compounds.append((lead["label"], None, lead["smiles"],
                      f"ChEMBL lead, recorded {lead.get('known_activity')}"))

results = []
for name, cid, smiles, note in compounds:
    mol = Chem.MolFromSmiles(smiles)
    pains = [e.GetDescription() for e in catalog.GetMatches(mol)] if mol else ["unparseable"]
    desc = {"mw": round(Descriptors.MolWt(mol), 2), "logp": round(Crippen.MolLogP(mol), 2),
            "hbd": Lipinski.NumHDonors(mol), "hba": Lipinski.NumHAcceptors(mol)} if mol else {}
    r = dock(smiles)
    print(name, cid, r, flush=True)
    results.append({"name": name, "pubchem_cid": cid, "smiles": smiles, "note": note,
                    "descriptors": desc, "pains": pains, "docking": r})

out = {"topic": "HP-228 RSV L correction",
       "fault": "Pipeline: UniProt Q9IWW8, ChEMBL CHEMBL6195764 (22 activities), "
                "dock_leads no_pdb_found. Audit: 6PZK/6UEN/9ECV/9N36 chain A all "
                "end at residue 1460-1461; PC786 resistance residue Tyr1631 is "
                "absent from every structure checked. 9N36 is mmCIF-only.",
       "structure": {"pdb_id": "9N36", "resolution_A": 2.72, "method": "cryo-EM",
                     "protein": "RSV polymerase L (residues 11-1460) + P tetramer",
                     "site": "palm-domain non-nucleoside pocket, ligand A1BVR "
                             "(compound 22) centroid, 26 atoms",
                     "centre": center},
       "protocol": "AutoDock Vina 1.2.7, box 22.5 A, exhaustiveness 8, 3 poses; "
                   "mmCIF ATOM records converted to PDB, trimmed to chain A (L only; "
                   "P tetramer removed after RDKit valence failure at chain junction); "
                   "receptor ATOM-only",
       "results": results}
json.dump(out, open("../hidden_files/dock-HP-228-2026-12-18-CORRECTED.json", "w"), indent=1)
print("SAVED corrected json")
