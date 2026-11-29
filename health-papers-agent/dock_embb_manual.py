"""Manual corrected docking for HP-116 (EmbB / ethambutol) — patched receptor prep.

Why manual (see also the note in the output JSON):
1. The LeadForge pipeline run (dock-HP-116-2026-11-29-WRONG-TARGET.json)
   mis-resolved the ChEMBL leg: it pulled human maltase-glucoamylase
   (CHEMBL2074) actives, because ChEMBL has NO EmbB target (verified:
   0 targets with UniProt component P9WNL7).
2. Its PDB auto-pick failed: find_pdb_for_uniprot() only accepts X-ray
   structures, and the only M. tuberculosis EmbB structure, 7BVF, is
   cryo-EM (2.97 A).
3. The stock dock._prep_receptor() fails on 7BVF: RDKit's PDB bond
   inference joins Asp57 OD1/OD2 to Leu56 C/O (atoms 248->236/237),
   giving the carbonyl carbon valence 5, so MolFromPDBBlock returns
   None ("pdb parse failed"). Fix applied here (and ONLY here, not in
   the shared dock.py): parse with sanitize=False, delete inter-residue
   bonds that are not a peptide C-N bond or a disulfide SG-SG bond,
   then sanitise. Verified: exactly 2 spurious bonds removed,
   sanitisation then returns SANITIZE_NONE.

Protocol is otherwise identical to dock.dock(): Vina 1.2.7, 22.5 A box,
exhaustiveness 8, best of 3 poses, grid centred on the co-crystallised
ethambutol ligand 95E (chain B, res 1402; centroid [165.86, 151.11,
176.34] computed from the PDB file).

The leads are iminosugars (human maltase-glucoamylase inhibitors) —
NOT known EmbB actives. Docking them is exploratory only; the paper
must say so. Their measured IC50s are against maltase-glucoamylase.
"""
import json
import os
import subprocess
import sys

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D  # noqa: E402
from rdkit import Chem  # noqa: E402
from rdkit.Chem import AllChem  # noqa: E402
from rdkit import RDLogger  # noqa: E402

RDLogger.DisableLog("rdApp.*")

PDB_ID = "7BVF"
CENTER = [165.86, 151.11, 176.34]  # 95E (ethambutol) centroid, chain B
BOX = 22.5
CACHE = "/home/hatch/workspace/clinic-demo/app/discovery/data/pdb_cache"
SRC = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-116-2026-11-29-WRONG-TARGET.json"
OUT = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-116-2026-11-29.json"


def prep_receptor_patched(pdb_path, out_path):
    """dock._prep_receptor with the 7BVF spurious-bond fix (see header)."""
    if os.path.exists(out_path) and os.path.getsize(out_path) > 1000:
        return out_path
    seen = set()
    lines = []
    with open(pdb_path) as f:
        for line in f:
            if line.startswith("ATOM"):
                alt = line[16]
                key = line[12:27]
                if alt not in (" ", "A"):
                    continue
                if key in seen:
                    continue
                seen.add(key)
                lines.append(line[:16] + " " + line[17:])
            elif line.startswith("END"):
                break
    mol = Chem.MolFromPDBBlock("".join(lines) + "END\n", removeHs=False,
                               sanitize=False)
    if mol is None:
        raise RuntimeError("pdb parse failed (unsanitised)")
    em = Chem.EditableMol(mol)
    n_removed = 0
    for b in list(mol.GetBonds()):
        a1 = mol.GetAtomWithIdx(b.GetBeginAtomIdx())
        a2 = mol.GetAtomWithIdx(b.GetEndAtomIdx())
        i1 = a1.GetPDBResidueInfo()
        i2 = a2.GetPDBResidueInfo()
        if i1 is None or i2 is None:
            continue
        if (i1.GetChainId() == i2.GetChainId()
                and i1.GetResidueNumber() == i2.GetResidueNumber()):
            continue
        is_pep = (i1.GetChainId() == i2.GetChainId()
                  and i2.GetResidueNumber() == i1.GetResidueNumber() + 1
                  and i1.GetName().strip() == "C"
                  and i2.GetName().strip() == "N")
        is_pep2 = (i1.GetChainId() == i2.GetChainId()
                   and i1.GetResidueNumber() == i2.GetResidueNumber() + 1
                   and i2.GetName().strip() == "C"
                   and i1.GetName().strip() == "N")
        is_ss = (i1.GetName().strip() == "SG"
                 and i2.GetName().strip() == "SG")
        if not (is_pep or is_pep2 or is_ss):
            em.RemoveBond(b.GetBeginAtomIdx(), b.GetEndAtomIdx())
            n_removed += 1
    mol = em.GetMol()
    res = Chem.SanitizeMol(mol, catchErrors=True)
    if res != Chem.SanitizeFlags.SANITIZE_NONE:
        raise RuntimeError(f"sanitise failed: {res}")
    print(f"receptor: removed {n_removed} spurious inter-residue bonds; "
          f"sanitise OK ({mol.GetNumAtoms()} atoms)", flush=True)
    mol = Chem.AddHs(mol, addCoords=True)
    AllChem.ComputeGasteigerCharges(mol)
    conf = mol.GetConformer()
    with open(out_path, "w") as f:
        f.write("REMARK LeadForge receptor (RDKit Gasteiger, simplified AD types; 7BVF bond-fix)\n")
        for i, atom in enumerate(mol.GetAtoms()):
            pos = conf.GetAtomPosition(i)
            try:
                chg = float(atom.GetProp("_GasteigerCharge"))
            except Exception:
                chg = 0.0
            if abs(chg) > 99:
                chg = 0.0
            info = atom.GetPDBResidueInfo()
            name = info.GetName().strip() if info else atom.GetSymbol()
            resn = info.GetResidueName().strip() if info else "UNK"
            chain = info.GetChainId().strip() if info else "A"
            resseq = info.GetResidueNumber() if info else 1
            el = atom.GetSymbol()
            f.write(f"ATOM  {i+1:5d} {name:^4s} {resn:>3s} {chain:1s}{resseq:4d}    "
                    f"{pos.x:8.3f}{pos.y:8.3f}{pos.z:8.3f}{0.0:6.2f}{0.0:6.2f}    "
                    f"{chg:+7.3f} {D._ad_type(atom):<2s}\n")
        f.write("TER\nEND\n")
    return out_path


def dock_patched(smiles, pdb_id, center, box_size=22.5, exhaustiveness=8,
                 n_poses=3):
    tag = abs(hash(smiles)) % 10**8
    rec_pdbqt = os.path.join(CACHE, f"{pdb_id}_rec.pdbqt")
    lig_pdbqt = os.path.join(CACHE, f"lig_{tag}.pdbqt")
    out_pdbqt = os.path.join(CACHE, f"out_{tag}.pdbqt")
    try:
        vina = D._vina_binary()
        pdb_path = D._pdb_path(pdb_id)
        prep_receptor_patched(pdb_path, rec_pdbqt)
        D._prep_ligand(smiles, lig_pdbqt)
        cmd = [vina, "--receptor", rec_pdbqt, "--ligand", lig_pdbqt,
               "--center_x", str(center[0]), "--center_y", str(center[1]),
               "--center_z", str(center[2]),
               "--size_x", str(box_size), "--size_y", str(box_size),
               "--size_z", str(box_size),
               "--exhaustiveness", str(exhaustiveness),
               "--num_modes", str(n_poses), "--out", out_pdbqt]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
        if r.returncode != 0:
            return {"ok": False, "error": f"vina failed: {(r.stderr or '')[:150]}"}
        affs = []
        in_table = False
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
                "poses": [round(a, 2) for a in affs], "pdb_id": pdb_id}
    except Exception as e:
        return {"ok": False, "error": str(e)[:200]}
    finally:
        for p in (lig_pdbqt, out_pdbqt):
            try:
                os.remove(p)
            except OSError:
                pass


def main():
    src = json.load(open(SRC))
    leads = src["leads"][:6]  # QUERY + top 5
    results = []
    for lead in leads:
        r = dock_patched(lead["smiles"], PDB_ID, CENTER, box_size=BOX)
        r["label"] = lead["label"]
        r["rank"] = lead["rank"]
        r["smiles"] = lead["smiles"]
        r["descriptors"] = lead["descriptors"]
        r["pains"] = lead["pains"]
        r["tox"] = lead["tox"]
        r["known_activity"] = lead.get("known_activity")
        r["known_activity_target"] = (
            "human maltase-glucoamylase (CHEMBL2074) — NOT EmbB"
            if lead["label"] != "QUERY" else None
        )
        results.append(r)
        print("DOCK:", r["label"], r.get("affinity_kcal_mol"),
              r.get("poses"), "ok:", r.get("ok"), r.get("error", ""),
              flush=True)
    results.sort(key=lambda x: x.get("affinity_kcal_mol", 999))
    out = {
        "ok": True,
        "target": src["target"],
        "leads": src["leads"],
        "ligands_found": src["ligands_found"],
        "docking": {
            "ok": all(r.get("ok") for r in results),
            "pdb_id": PDB_ID,
            "resolution": 2.97,
            "method": "cryo-EM",
            "center": CENTER,
            "center_source": "co-crystallised ethambutol ligand 95E, chain B, res 1402 (14 heavy atoms)",
            "box_size": BOX,
            "exhaustiveness": 8,
            "note": ("Manual corrected run. Pipeline PDB auto-pick failed "
                     "(X-ray-only filter; 7BVF is cryo-EM). Pipeline ChEMBL "
                     "leg mis-resolved to human maltase-glucoamylase "
                     "(CHEMBL2074); ChEMBL has no EmbB target (0 targets "
                     "with UniProt component P9WNL7, verified 2026-11-29). "
                     "Receptor prep needed a 7BVF-specific fix: RDKit "
                     "bond inference joined Asp57 OD1/OD2 to Leu56 C/O "
                     "(valence-5 carbonyl carbon); 2 spurious inter-residue "
                     "bonds removed, then sanitisation passed. Leads are "
                     "iminosugars with measured activity vs "
                     "maltase-glucoamylase, NOT vs EmbB — docking is "
                     "exploratory hypothesis generation only."),
            "results": results,
        },
        "topic": src["topic"],
        "disclaimer": src["disclaimer"],
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("SAVED:", OUT, flush=True)


if __name__ == "__main__":
    main()
