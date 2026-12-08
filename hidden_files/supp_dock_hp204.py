"""Supplementary docking for HP-204 (CCHFV nucleoprotein): the LeadForge
pipeline found no PDB for UniProt Q7TAL6 (IbAr10200 strain) and no ChEMBL
actives, so docking was skipped. Structures DO exist for other strains:
3U3I (2.3 A, YL04057 strain, Guo et al. PNAS 2012) and 4AKL (2.1 A,
Baghdad-12, Carter et al. J Virol 2012). The pocket is the published DNase
active site of 3U3I: residues R384, E387, K411, H453, Q457, whose alanine
mutations each significantly reduced endonuclease activity (Guo et al.,
PMC3324003, Fig. 5). The centre is the centroid of those five residues'
CA atoms -- literature-grounded, not hand-picked. Comparators: PubChem
fastsimilarity_2d (>=80%) around ribavirin (CID 37542), 4 most diverse,
docked at the same centre with the identical Vina protocol, plus ribavirin
itself. All provenance recorded in the output JSON.
"""
import json, sys, urllib.request, urllib.parse

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D  # noqa: E402
from rdkit import Chem  # noqa: E402
from rdkit import DataStructs  # noqa: E402
from rdkit.Chem import Descriptors, Lipinski  # noqa: E402
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams  # noqa: E402

PDB = "3U3I"
ACTIVE_SITE_RES = [384, 387, 411, 453, 457]  # R384 E387 K411 H453 Q457 (Guo 2012)
RIBAVIRIN_SMILES = "C1=NC(=NN1C2C(C(C(O2)CO)O)O)C(=O)N"
RIBAVIRIN_CID = 37542

def get_json(url):
    return json.load(urllib.request.urlopen(url, timeout=60))

# 1. download 3U3I and FIX the receptor file before docking.
#    3U3I is missing residues S367-N371 (disordered loop, Guo et al.), so
#    RDKit's distance-based bond inference joins ILE373 O to MET375 N across
#    the gap (and two close van-der-Waals contacts elsewhere), giving O a
#    valence of 3 and failing sanitization ("pdb parse failed" on every
#    ligand). Fix: load sanitize=False, delete every bond between atoms in
#    residues more than 1 apart (never a real protein bond; disulfide SG-SG
#    bonds excluded -- none present here), sanitize, and write the corrected
#    PDB into the dock module's cache so D.dock uses it.
pdb_text = urllib.request.urlopen(
    "https://files.rcsb.org/download/3U3I.pdb", timeout=120).read().decode()
raw_lines = []
for line in pdb_text.splitlines():
    if line.startswith("ATOM"):
        raw_lines.append(line[:16] + " " + line[17:])
mol = Chem.MolFromPDBBlock("".join(l + "\n" for l in raw_lines) + "END\n",
                           removeHs=False, sanitize=False)
em = Chem.EditableMol(mol)
removed = []
for b in list(mol.GetBonds()):
    a1, a2 = b.GetBeginAtom(), b.GetEndAtom()
    i1, i2 = a1.GetPDBResidueInfo(), a2.GetPDBResidueInfo()
    if not i1 or not i2:
        continue
    if abs(i1.GetResidueNumber() - i2.GetResidueNumber()) <= 1:
        continue
    if a1.GetSymbol() == "S" and a2.GetSymbol() == "S":
        continue  # possible disulfide -- keep
    removed.append((a1.GetSymbol(), i1.GetResidueName(),
                    i1.GetResidueNumber(), i1.GetName(), "<->",
                    a2.GetSymbol(), i2.GetResidueName(),
                    i2.GetResidueNumber(), i2.GetName()))
    em.RemoveBond(b.GetBeginAtomIdx(), b.GetEndAtomIdx())
print("REMOVED spurious bonds:", removed, flush=True)
mol = em.GetMol()
Chem.SanitizeMol(mol)
print("SANITIZE OK, atoms:", mol.GetNumAtoms(), flush=True)
fixed_pdb = Chem.MolToPDBBlock(mol)
cache_pdb = "/home/hatch/workspace/clinic-demo/app/discovery/data/pdb_cache/3U3I.pdb"
open(cache_pdb, "w").write(fixed_pdb)
import os
from rdkit.Chem import AllChem  # noqa: E402
rec_pdbqt = "/home/hatch/workspace/clinic-demo/app/discovery/data/pdb_cache/3U3I_rec.pdbqt"
if os.path.exists(rec_pdbqt):
    os.remove(rec_pdbqt)  # force receptor re-prep from the fixed PDB
print("WROTE fixed PDB to cache:", cache_pdb, flush=True)

# 1b. Receptor prep must ALSO use the bond-fixed mol: re-reading the fixed
#     PDB re-infers the same spurious bonds from atom distances, so
#     D._prep_receptor would fail again. Replicate its prep here (same code
#     path: RDKit Gasteiger + simplified AutoDock types) but with the
#     bond-removal step, and pre-write the PDBQT -- D.dock reuses a cached
#     PDBQT >1000 bytes and skips its own prep.
def prep_receptor_fixed(pdb_block, out_path):
    m = Chem.MolFromPDBBlock(pdb_block, removeHs=False, sanitize=False)
    em2 = Chem.EditableMol(m)
    for b in list(m.GetBonds()):
        a1, a2 = b.GetBeginAtom(), b.GetEndAtom()
        i1, i2 = a1.GetPDBResidueInfo(), a2.GetPDBResidueInfo()
        if not i1 or not i2:
            continue
        if abs(i1.GetResidueNumber() - i2.GetResidueNumber()) <= 1:
            continue
        if a1.GetSymbol() == "S" and a2.GetSymbol() == "S":
            continue
        em2.RemoveBond(b.GetBeginAtomIdx(), b.GetEndAtomIdx())
    m = em2.GetMol()
    Chem.SanitizeMol(m)
    m = Chem.AddHs(m, addCoords=True)
    AllChem.ComputeGasteigerCharges(m)
    conf = m.GetConformer()
    with open(out_path, "w") as f:
        f.write("REMARK LeadForge receptor (RDKit Gasteiger, simplified AD types)\n")
        for i, atom in enumerate(m.GetAtoms()):
            pos = conf.GetAtomPosition(i)
            try:
                chg = float(atom.GetProp("_GasteigerCharge"))
            except Exception:
                chg = 0.0
            if abs(chg) > 99:
                chg = 0.0
            name = atom.GetPDBResidueInfo().GetName().strip() if atom.GetPDBResidueInfo() else atom.GetSymbol()
            res = atom.GetPDBResidueInfo().GetResidueName().strip() if atom.GetPDBResidueInfo() else "UNK"
            chain = atom.GetPDBResidueInfo().GetChainId().strip() if atom.GetPDBResidueInfo() else "A"
            resseq = atom.GetPDBResidueInfo().GetResidueNumber() if atom.GetPDBResidueInfo() else 1
            el = atom.GetSymbol()
            f.write(f"ATOM  {i+1:5d} {name:^4s} {res:>3s} {chain:1s}{resseq:4d}    "
                    f"{pos.x:8.3f}{pos.y:8.3f}{pos.z:8.3f}{0.0:6.2f}{0.0:6.2f}    "
                    f"{chg:+7.3f} {D._ad_type(atom):<2s}\n")
        f.write("TER\nEND\n")
    return out_path

prep_receptor_fixed("".join(l + "\n" for l in raw_lines) + "END\n", rec_pdbqt)
print("WROTE fixed receptor PDBQT:", rec_pdbqt,
      os.path.getsize(rec_pdbqt), "bytes", flush=True)

# 2. active-site centroid from CA atoms of the five verified residues
coords = []
for line in fixed_pdb.splitlines():
    if not line.startswith("ATOM"):
        continue
    atom_name = line[12:16].strip()
    chain = line[21]
    resseq = int(line[22:26])
    if chain == "A" and atom_name == "CA" and resseq in ACTIVE_SITE_RES:
        coords.append((float(line[30:38]), float(line[38:46]), float(line[46:54])))
        print("CA", resseq, line[17:20], line[30:54], flush=True)
assert len(coords) == 5, f"expected 5 CA atoms, got {len(coords)}"
CENTER = [round(sum(c[i] for c in coords) / 5, 2) for i in range(3)]
print("CENTER (active-site centroid):", CENTER, flush=True)

# 2. PubChem similar compounds to ribavirin (>=80%)
enc = urllib.parse.quote(RIBAVIRIN_SMILES, safe="")
sim = get_json(
    f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/fastsimilarity_2d/"
    f"smiles/{enc}/cids/JSON?Threshold=80&MaxRecords=50")
cids = sim["IdentifierList"]["CID"]
print("SIMILAR CIDS:", len(cids), cids, flush=True)

# 3. fetch properties (accept CanonicalSMILES or ConnectivitySMILES)
props = {}
for cid in cids:
    u = (f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/"
         f"property/Title,IsomericSMILES,CanonicalSMILES,MolecularFormula/JSON")
    j = get_json(u)
    p = j["PropertyTable"]["Properties"][0]
    smi = p.get("IsomericSMILES") or p.get("CanonicalSMILES") or p.get("ConnectivitySMILES")
    props[cid] = {"title": p.get("Title"), "smiles": smi,
                  "formula": p.get("MolecularFormula")}
    print("FETCH", cid, props[cid]["title"], flush=True)

params = FilterCatalogParams()
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_A)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_B)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_C)
catalog = FilterCatalog(params)

def describe(smi):
    m = Chem.MolFromSmiles(smi)
    if m is None:
        return None
    mw = Descriptors.MolWt(m)
    logp = Descriptors.MolLogP(m)
    hbd = Lipinski.NumHDonors(m)
    hba = Lipinski.NumHAcceptors(m)
    rot = Lipinski.NumRotatableBonds(m)
    viol = sum([mw > 500, logp > 5, hbd > 5, hba > 10])
    pains = [e.GetProp("Scope") for e in catalog.GetMatches(m)]
    return {"mw": round(mw, 2), "logp": round(logp, 2), "hbd": hbd, "hba": hba,
            "rotatable": rot, "lipinski_violations": viol, "pains": pains,
            "fp": Chem.RDKFingerprint(m)}

qmol = Chem.MolFromSmiles(RIBAVIRIN_SMILES)
qfp = Chem.RDKFingerprint(qmol)

cands = []
for cid, p in props.items():
    if cid == RIBAVIRIN_CID:
        continue
    d = describe(p["smiles"])
    if d is None:
        print("SKIP bad smiles", cid, flush=True)
        continue
    simv = DataStructs.FingerprintSimilarity(qfp, d["fp"])
    p.update(d)
    p["similarity_to_ribavirin"] = round(simv, 3)
    del p["fp"]
    cands.append((cid, p))
    print("DESC", cid, p["title"], "sim", p["similarity_to_ribavirin"],
          "MW", p["mw"], "logP", p["logp"], "viol", p["lipinski_violations"],
          "PAINS", p["pains"], flush=True)

# 4. pick 4: highest similarity first, pairwise Tanimoto < 0.85 for diversity
cands.sort(key=lambda x: -x[1]["similarity_to_ribavirin"])
picked = []
fps = {}
for cid, p in cands:
    m = Chem.MolFromSmiles(p["smiles"])
    fp = Chem.RDKFingerprint(m)
    if all(DataStructs.FingerprintSimilarity(fp, f2) < 0.85 for f2 in fps.values()):
        picked.append((cid, p))
        fps[cid] = fp
    if len(picked) == 4:
        break
print("PICKED:", [c for c, _ in picked], flush=True)

# 5. dock ribavirin + the 4 analogues at the active-site centre
results = []
r = D.dock(RIBAVIRIN_SMILES, PDB, CENTER, box_size=22.5)
r["label"] = "ribavirin"
r["cid"] = RIBAVIRIN_CID
r["title"] = "ribavirin"
r["descriptors"] = {"mw": 244.21, "logp": -3.01, "hbd": 4, "hba": 7,
                    "rotatable": 3, "lipinski_violations": 0, "pains": [],
                    "formula": "C8H12N4O5"}
results.append(r)
print("DOCK ribavirin", r.get("affinity_kcal_mol"), r.get("ok"), flush=True)

for cid, p in picked:
    rr = D.dock(p["smiles"], PDB, CENTER, box_size=22.5)
    rr["label"] = f"CID-{cid}"
    rr["cid"] = cid
    rr["title"] = p["title"]
    rr["similarity_to_ribavirin"] = p["similarity_to_ribavirin"]
    rr["descriptors"] = {k: p[k] for k in
                         ("mw", "logp", "hbd", "hba", "rotatable",
                          "lipinski_violations", "pains", "formula")}
    results.append(rr)
    print("DOCK", cid, rr.get("affinity_kcal_mol"), rr.get("ok"), flush=True)

out = {"pdb_id": PDB, "center": CENTER, "box_size": 22.5,
       "center_definition": "centroid of CA atoms of active-site residues "
                            "R384, E387, K411, H453, Q457 (Guo et al. PNAS "
                            "2012, PMC3324003 Fig. 5; alanine mutants each "
                            "significantly reduced endonuclease activity)",
       "query": {"label": "ribavirin", "cid": RIBAVIRIN_CID},
       "results": results,
       "candidates_screened": cands}
json.dump(out, open("../hidden_files/dock-HP-204-supp-2026-12-08.json", "w"), indent=1)
print("SAVED ../hidden_files/dock-HP-204-supp-2026-12-08.json", flush=True)
