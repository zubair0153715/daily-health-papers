"""HP-217 correction: FAD-retained receptor for human MAO-B (PDB 1S3E).

Audit finding: pipeline centre is correct (RHP A601 centroid via
dock._ligand_center, not FAD), and 1S3E is human MAO-B at 1.60 A with the
propargyl inhibitor RHP covalently linked to FAD N5 (LINK N5-C13, 1.29 A).
But dock._prep_receptor keeps ATOM records only, so the covalently bound
FAD cofactor (Cys397 thioether) is stripped from the receptor: ligands dock
into a pocket missing its flavin wall, and the covalent partner atom does
not exist in the model at all.

This script rebuilds the receptor as chain A ATOM + FAD A600 HETATM
(same RDKit Gasteiger / simplified AD types as dock._prep_receptor) and
re-docks the named panel + pipeline leads at the SAME centre/box/
exhaustiveness. It does NOT model covalent bond formation (Vina cannot);
it only quantifies how much of each score was an artefact of the missing
flavin. SMILES for named drugs fetched live from PubChem; lead SMILES read
from the pipeline JSON.
"""
import json, os, subprocess, sys, urllib.parse, urllib.request
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from rdkit import Chem
from rdkit.Chem import AllChem, Descriptors, Crippen, Lipinski
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams

PDB = "1S3E"
CENTER = [52.67, 154.56, 26.27]  # RHP A601 centroid via dock._ligand_center
OUT = "../hidden_files/dock-HP-217-2026-12-19-fad-retained.json"
PIPE = "../hidden_files/dock-HP-217-pipeline-monoamine-oxidase-b.json"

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


def prep_receptor_fad(pdb_path, out_path):
    """Chain A ATOM + FAD A HETATM -> PDBQT, mirroring dock._prep_receptor."""
    seen, lines = set(), []
    for line in open(pdb_path):
        keep = (line.startswith("ATOM") and line[21] == "A") or \
               (line.startswith("HETATM") and line[17:20].strip() == "FAD"
                and line[21] == "A")
        if not keep:
            continue
        alt = line[16]
        key = line[12:27]
        if alt not in (" ", "A") or key in seen:
            continue
        seen.add(key)
        # HETATM -> ATOM so RDKit PDB parser keeps FAD in the same mol
        lines.append("ATOM  " + line[6:16] + " " + line[17:])
    mol = Chem.MolFromPDBBlock("".join(lines) + "END\n", removeHs=False)
    if mol is None:
        raise RuntimeError("fad receptor parse failed")
    mol = Chem.AddHs(mol, addCoords=True)
    AllChem.ComputeGasteigerCharges(mol)
    conf = mol.GetConformer()
    with open(out_path, "w") as f:
        f.write("REMARK HP-217 FAD-retained MAO-B chain A receptor\n")
        for i, atom in enumerate(mol.GetAtoms()):
            pos = conf.GetAtomPosition(i)
            try:
                chg = float(atom.GetProp("_GasteigerCharge"))
            except Exception:
                chg = 0.0
            if chg != chg or abs(chg) > 99:  # NaN (FAD phosphorus) or absurd
                chg = 0.0
            info = atom.GetPDBResidueInfo()
            name = info.GetName().strip() if info else atom.GetSymbol()
            res = info.GetResidueName().strip() if info else "UNK"
            chain = info.GetChainId().strip() if info else "A"
            resseq = info.GetResidueNumber() if info else 1
            f.write(f"ATOM  {i+1:5d} {name:^4s} {res:>3s} {chain:1s}{resseq:4d}    "
                    f"{pos.x:8.3f}{pos.y:8.3f}{pos.z:8.3f}{0.0:6.2f}{0.0:6.2f}    "
                    f"{chg:+7.3f} {D._ad_type(atom):<2s}\n")
        f.write("TER\nEND\n")
    return mol.GetNumAtoms()


def dock_fad(smiles, rec_pdbqt):
    tag = abs(hash(smiles + "fad")) % 10**8
    lig = os.path.join(D._CACHE_DIR, f"lig_fad_{tag}.pdbqt")
    out = os.path.join(D._CACHE_DIR, f"out_fad_{tag}.pdbqt")
    try:
        D._prep_ligand(smiles, lig)
        cmd = [D._vina_binary(), "--receptor", rec_pdbqt, "--ligand", lig,
               "--center_x", str(CENTER[0]), "--center_y", str(CENTER[1]),
               "--center_z", str(CENTER[2]), "--size_x", "22.5",
               "--size_y", "22.5", "--size_z", "22.5",
               "--exhaustiveness", "8", "--num_modes", "3", "--out", out]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
        if r.returncode != 0:
            return {"ok": False, "error": (r.stderr or "")[:200]}
        affs, in_table = [], False
        for line in (r.stdout or "").splitlines():
            if "-----+------------" in line:
                in_table = True
                continue
            if in_table:
                parts = line.split()
                if len(parts) >= 2 and parts[0].isdigit():
                    affs.append(float(parts[1]))
                elif line.strip().startswith("Writing"):
                    break
        if not affs:
            return {"ok": False, "error": "no poses parsed"}
        return {"ok": True, "affinity_kcal_mol": round(affs[0], 2),
                "poses": [round(a, 2) for a in affs], "pdb_id": PDB}
    finally:
        for p in (lig, out):
            try:
                os.remove(p)
            except OSError:
                pass


def main():
    pdb_path = D._pdb_path(PDB)
    centre = D._ligand_center(pdb_path)
    print("centre _ligand_center:", centre, flush=True)
    rec = os.path.join(D._CACHE_DIR, "1S3E_chainA_FAD_rec.pdbqt")
    n = prep_receptor_fad(pdb_path, rec)
    print("FAD-retained receptor atoms (with H):", n, rec, flush=True)

    panel = []
    for name in ("selegiline", "rasagiline", "safinamide"):
        cid, smi = pubchem(name)
        panel.append({"name": name, "pubchem_cid": cid, "smiles": smi})
    pipe = json.load(open(PIPE))
    for label in ("CHEMBL3121793", "CHEMBL4861804", "CHEMBL1642678", "CHEMBL972"):
        lead = next(l for l in pipe["leads"] if l["label"] == label)
        panel.append({"name": label, "pubchem_cid": None,
                      "smiles": lead["smiles"],
                      "known_activity": lead.get("known_activity")})

    results = []
    for item in panel:
        mol = Chem.MolFromSmiles(item["smiles"])
        item["descriptors"] = {
            "mw": round(Descriptors.MolWt(mol), 2),
            "logp": round(Crippen.MolLogP(mol), 2),
            "hbd": Lipinski.NumHDonors(mol), "hba": Lipinski.NumHAcceptors(mol)}
        item["pains"] = [e.GetDescription() for e in catalog.GetMatches(mol)]
        item["docking_fad_retained"] = dock_fad(item["smiles"], rec)
        print(item["name"], item["docking_fad_retained"], flush=True)
        results.append(item)

    json.dump({
        "pdb_id": PDB, "center": CENTER,
        "centre_audit": "dock._ligand_center = RHP A601 centroid (14 atoms); "
                        "FAD A600 centroid is elsewhere and excluded; "
                        "LINK N5(FAD)-C13(RHP) 1.29 A covalent adduct in crystal",
        "protocol": "Vina 1.2.7, box 22.5 A, exhaustiveness 8, 3 poses, same centre; "
                    "receptor = chain A ATOM + FAD A600 HETATM (pipeline strips FAD)",
        "results": results}, open(OUT, "w"), indent=1)
    print("SAVED", OUT)


if __name__ == "__main__":
    main()
