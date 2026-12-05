"""HP-158 scoped dock: BamA vs darobactin-bound 7NRE (2.30 A), drug-like leads only.

Why scoped (audit note, 2026-12-05):
  The full run (dock_hp158_7nre.py) was killed after its first Vina dock
  ran >25 min without finishing. Cause, measured: the top-ranked ChEMBL
  lead has 33 rotatable bonds (66 BRANCH records in its PDBQT) — the
  pipeline ranks by similarity to darobactin A, a 965 Da bicyclic
  heptapeptide, so the top leads are large peptide-like molecules at or
  above Vina's practical torsion limit. Rigid Vina on this VM (1.5 shared
  CPUs, sibling runs competing) cannot dock 33-torsion ligands in
  reasonable time. Per the task ("if the pipeline cannot dock it
  sensibly, say so honestly ... and benchmark the small-molecule leads
  against each other and against published data instead"), this scoped
  run docks the top 5 DRUG-LIKE leads (MW <= 700 Da, rotatable bonds
  <= 15, by pipeline rank) plus the literature comparator MRL-494, all
  at the same 7NRE darobactin centre (33.54, 8.40, 4.26). Excluded
  leads are recorded with their MW / torsion counts, not hidden.

  QUERY (darobactin A) re-dock: attempted ONCE via the Vina binary
  directly with a hard 600 s wall-clock cap (D.dock's own 1800 s cap
  would stall the run). If it times out, the failure is recorded with
  darobactin's RDKit rotatable-bond count — the finding is that rigid
  Vina cannot re-dock its own co-crystallised 965 Da peptide ligand,
  which is reported in the paper as a method limit, not a drug result.
"""
import json
import os
import subprocess
import sys
import urllib.parse
import urllib.request

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery.pipeline import run_pipeline  # noqa: E402
from app.discovery import dock as D  # noqa: E402
from rdkit import Chem
from rdkit.Chem import Descriptors, Lipinski

OUT = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-158-2026-12-05.json"
PDB_ID = "7NRE"
CENTER = [33.54, 8.4, 4.26]  # darobactin UX8 chain C centroid, 7NRE (see dock_hp158_7nre.py)


def mol_stats(smiles):
    m = Chem.MolFromSmiles(smiles)
    if m is None:
        return None
    return {"mw": round(Descriptors.MolWt(m), 1),
            "rotb": Lipinski.NumRotatableBonds(m)}


def pubchem_smiles(name):
    url = ("https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/"
           + urllib.parse.quote(name)
           + "/property/CanonicalSMILES/JSON")
    req = urllib.request.Request(url, headers={"User-Agent": "LeadForge-research/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        d = json.loads(resp.read().decode())
    props = d["PropertyTable"]["Properties"]
    return props[0]["CanonicalSMILES"] if props else None


def vina_capped(smiles, pdb_id, center, timeout_s=600, box_size=22.5):
    """One Vina dock with a hard wall-clock cap (same protocol as D.dock)."""
    tag = abs(hash(smiles)) % 10**8
    rec = os.path.join(D._CACHE_DIR, f"{pdb_id}_rec.pdbqt")
    lig = os.path.join(D._CACHE_DIR, f"lig_{tag}.pdbqt")
    out = os.path.join(D._CACHE_DIR, f"out_{tag}.pdbqt")
    try:
        vina = D._vina_binary()
        D._prep_receptor(D._pdb_path(pdb_id), rec)
        D._prep_ligand(smiles, lig)
        cmd = [vina, "--receptor", rec, "--ligand", lig,
               "--center_x", str(center[0]), "--center_y", str(center[1]),
               "--center_z", str(center[2]),
               "--size_x", str(box_size), "--size_y", str(box_size),
               "--size_z", str(box_size),
               "--exhaustiveness", "8", "--num_modes", "3", "--out", out]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout_s)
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
                "poses": [round(a, 2) for a in affs], "pdb_id": pdb_id}
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": f"vina timed out after {timeout_s}s"}
    except Exception as e:
        return {"ok": False, "error": str(e)[:200]}
    finally:
        for p in (lig, out):
            try:
                os.remove(p)
            except OSError:
                pass


def main():
    res = run_pipeline("Outer membrane protein assembly factor BamA",
                       query_name="darobactin A", top_n=25, dock_top_n=0)
    print("PIPELINE OK:", res.get("ok"), flush=True)
    leads = res.get("leads") or []
    print("LEADS:", len(leads), flush=True)

    # Classify every lead by size/flexibility; dock the top 5 drug-like ones.
    scoped, excluded = [], []
    for l in leads:
        st = mol_stats(l.get("smiles", ""))
        l["_stats"] = st
        if st and st["mw"] <= 700 and st["rotb"] <= 15:
            scoped.append(l)
        else:
            excluded.append({"label": l.get("label"), "rank": l.get("rank"),
                             "mw": (st or {}).get("mw"),
                             "rotb": (st or {}).get("rotb"),
                             "reason": "too large/flexible for rigid Vina on this VM"})
    scoped = scoped[:5]
    print(f"SCOPED: {len(scoped)} drug-like leads; EXCLUDED: {len(excluded)}",
          flush=True)
    for e in excluded:
        print("  EXCLUDED:", e, flush=True)

    docking = {"ok": True, "pdb_id": PDB_ID, "resolution": 2.30,
               "center": CENTER,
               "centre_source": "darobactin UX8 chain C centroid, 7NRE",
               "scope_note": "top 5 drug-like leads (MW<=700, rotb<=15); "
                             "peptide-like leads excluded, listed in "
                             "excluded_leads with MW/rotb",
               "excluded_leads": excluded,
               "results": []}
    for l in scoped:
        r = D.dock(l["smiles"], PDB_ID, CENTER, box_size=22.5)
        r["label"] = l.get("label")
        r["rank"] = l.get("rank")
        r["mw"] = l["_stats"]["mw"]
        r["rotb"] = l["_stats"]["rotb"]
        docking["results"].append(r)
        print("  DOCK:", r.get("label"), r.get("affinity_kcal_mol"),
              r.get("ok"), r.get("error", ""), flush=True)

    # Literature comparator: MRL-494 (PubChem by name, CAS fallback).
    mrl_smiles = None
    for name in ("MRL-494", "2434898-43-6"):
        try:
            mrl_smiles = pubchem_smiles(name)
            if mrl_smiles:
                print(f"  MRL494 SMILES via {name}", flush=True)
                break
        except Exception as e:
            print(f"  MRL494 lookup {name} failed: {str(e)[:120]}", flush=True)
    if mrl_smiles:
        st = mol_stats(mrl_smiles)
        r = D.dock(mrl_smiles, PDB_ID, CENTER, box_size=22.5)
        r["label"] = "MRL-494 (literature comparator)"
        if st:
            r["mw"], r["rotb"] = st["mw"], st["rotb"]
        docking["results"].append(r)
        print("  DOCK-MRL494:", r.get("affinity_kcal_mol"),
              r.get("ok"), r.get("error", ""), flush=True)
    else:
        docking["mrl494_error"] = "PubChem lookup failed for MRL-494 and CAS 2434898-43-6"
        print("  DOCK-MRL494 FAILED:", docking["mrl494_error"], flush=True)

    # QUERY control: darobactin A re-dock, hard-capped at 600 s.
    q = next((l for l in leads if l.get("label") == "QUERY"), None)
    if q:
        st = mol_stats(q.get("smiles", ""))
        print(f"  QUERY stats: {st}", flush=True)
        r = vina_capped(q["smiles"], PDB_ID, CENTER, timeout_s=600)
        r["label"] = "QUERY (darobactin A, co-crystallised ligand)"
        r["rank"] = q.get("rank")
        if st:
            r["mw"], r["rotb"] = st["mw"], st["rotb"]
        docking["results"].append(r)
        print("  DOCK-QUERY:", r.get("affinity_kcal_mol"),
              r.get("ok"), r.get("error", ""), flush=True)
    docking["results"].sort(key=lambda x: x.get("affinity_kcal_mol", 999))

    res["docking"] = docking
    res["topic"] = {"target": "Outer membrane protein assembly factor BamA",
                    "reference": "darobactin A"}
    res["centre_correction"] = {
        "auto_pick": "6QGW (1.94 A) — _ligand_center landed on C8E 904, "
                     "a crystallisation detergent, not a binding site; "
                     "that run was killed before completion",
        "corrected": "7NRE (2.30 A), BamA beta-barrel + darobactin, "
                     "centre = centroid of darobactin HETATM UX8 chain C "
                     "(23 atoms)",
        "scope": "top 5 drug-like leads only (MW<=700, rotb<=15); "
                 "top peptide-like leads (up to 33 rotatable bonds) "
                 "exceed rigid-Vina limits on this VM and are listed "
                 "as excluded_leads",
        "protocol": "same Vina 1.2.7, box 22.5 A, exhaustiveness 8, "
                    "3 poses as Papers #1/#3; QUERY dock hard-capped "
                    "at 600 s",
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    print("RAW_SAVED:", OUT, flush=True)
    return 0 if res.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main())
