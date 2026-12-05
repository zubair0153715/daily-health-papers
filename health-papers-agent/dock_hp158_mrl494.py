"""HP-158 follow-up: dock MRL-494 at the 7NRE darobactin centre and append
to the saved docking JSON.

Why a follow-up: the scoped run's PubChem lookup for MRL-494 failed with
KeyError 'CanonicalSMILES' — PUG REST returned the property under the
key "SMILES" (and per AGENTS.md it can also come back as
"ConnectivitySMILES"). This script accepts any of the three keys, verifies
the returned structure is MRL-494 by RDKit formula (must be C26H35FN16O2,
MW 622.66), docks it with the same protocol (Vina 1.2.7, 7NRE, centre
[33.54, 8.40, 4.26], box 22.5 A, exhaustiveness 8, 3 poses) and appends
the result to hidden_files/dock-HP-158-2026-12-05.json, re-sorting by
affinity. MRL-494 SMILES is fetched live from PubChem (CID 146029710),
never typed from memory.
"""
import json
import sys
import urllib.parse
import urllib.request

sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D  # noqa: E402
from rdkit import Chem
from rdkit.Chem import Descriptors, Lipinski, rdMolDescriptors

OUT = "/home/hatch/workspace/goals/pharmacy-research-paper-team-daily-digest-and-manuscripts/hidden_files/dock-HP-158-2026-12-05.json"
CENTER = [33.54, 8.4, 4.26]


def pubchem_smiles(name):
    url = ("https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/"
           + urllib.parse.quote(name)
           + "/property/CanonicalSMILES/JSON")
    req = urllib.request.Request(url, headers={"User-Agent": "LeadForge-research/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        d = json.loads(resp.read().decode())
    props = d["PropertyTable"]["Properties"]
    if not props:
        return None
    p = props[0]
    for key in ("CanonicalSMILES", "ConnectivitySMILES", "SMILES"):
        if p.get(key):
            return p[key], p.get("CID")
    return None


def main():
    smiles, cid = pubchem_smiles("MRL-494")
    print("PUBCHEM CID:", cid, flush=True)
    m = Chem.MolFromSmiles(smiles)
    formula = rdMolDescriptors.CalcMolFormula(m)
    mw = round(Descriptors.MolWt(m), 2)
    rotb = Lipinski.NumRotatableBonds(m)
    print(f"MRL-494 verified: formula {formula}, MW {mw}, rotb {rotb}", flush=True)
    assert formula == "C26H35FN16O2", f"formula mismatch: {formula}"
    assert abs(mw - 622.66) < 0.5, f"MW mismatch: {mw}"

    r = D.dock(smiles, "7NRE", CENTER, box_size=22.5)
    r["label"] = "MRL-494 (literature comparator)"
    r["mw"], r["rotb"] = mw, rotb
    r["pubchem_cid"] = cid
    print("DOCK-MRL494:", r.get("affinity_kcal_mol"), r.get("ok"),
          r.get("error", ""), flush=True)

    with open(OUT, encoding="utf-8") as f:
        res = json.load(f)
    res["docking"]["results"].append(r)
    res["docking"]["results"].sort(key=lambda x: x.get("affinity_kcal_mol", 999))
    res["docking"].pop("mrl494_error", None)
    res["centre_correction"]["mrl494_note"] = (
        "MRL-494 docked in a follow-up run: the scoped run's PubChem lookup "
        "failed because PUG REST returned the SMILES under key 'SMILES', not "
        "'CanonicalSMILES'. Structure verified by RDKit formula C26H35FN16O2 "
        "(PubChem CID 146029710); same Vina protocol and centre.")
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    print("JSON UPDATED:", OUT, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
