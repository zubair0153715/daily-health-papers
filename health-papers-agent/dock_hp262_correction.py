"""HP-262 USP1 benchmark correction.

Pipeline audit (2026-12-20): UniProt O94782 human USP1 CORRECT; ChEMBL
target CHEMBL1795087 CORRECT (component accession O94782, verified live).
Failure: structure auto-pick 6DO5 is KLHDC2 ubiquitin ligase + USP1 C-end
degron peptide (Rusnac et al. Mol Cell 2018, PMID 30526872), not a USP1
inhibitor complex; no ligand site, docking skipped. Also pipeline leads
are similarity-ranked KSQ-4279 analogues with patent-binned IC50 values
(55 nM repeated, assay CHEMBL5738663), not diverse precise actives.

Corrected structure: PDB 9DI1, cryo-EM USP1-UAF1-ubiquitin + KSQ-4279,
2.70 A (RCSB, checked 2026-12-20). 9DI1 is mmCIF-only (no legacy .pdb;
ligand A1IB8 is 5-char), so this script converts atom_site records to a
PDB file in the dock cache (ligand renamed KSQ, auth chain B), then uses
dock._ligand_center (largest drug-like HETATM = KSQ, 39 atoms) and the
identical protocol: Vina 1.2.7, box 22.5, exhaustiveness 8, 3 poses.
Receptor = all ATOM chains (A UAF1/WDR48, B USP1, C ubiquitin); Zn and
buffer HETATM stripped by receptor prep, as in series protocol.
KSQ-4279 = RO7623066 (phase 1 NCT05240898 completed; NOT approved;
roginolisib is a PI3K-delta inhibitor, a different drug). Query compound
is also the co-crystal ligand, so its row is the re-dock control.
SMILES/CIDs verified live PubChem/ChEMBL 2026-12-20.
"""
import json, os, sys, urllib.request
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski, rdMolDescriptors
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams

COMPOUNDS = [
    ("KSQ-4279 (RO7623066)", 150782011,
     "CC(C)N1C=C(N=C1C2=CC=C(C=C2)CN3C4=NC(=NC=C4C=N3)C5=C(N=CN=C5OC)C6CC6)C(F)(F)F",
     "query + co-crystal ligand re-dock; investigational USP1 inhibitor, phase 1 NCT05240898 completed, NOT approved; ChEMBL CHEMBL5095186 recorded IC50 11 nM"),
    ("CHEMBL5558715", None,
     "CC(C)c1ccccc1-c1ncc2[nH]c(=O)n(Cc3ccc(-c4nc(C(F)(F)F)cn4C)cc3)c2n1",
     "CHEMBL1795087 diverse active; recorded IC50 4.1 nM pChEMBL 8.39 (unverified here)"),
    ("CHEMBL3182437", None,
     "Cc1cnc(-c2ccccc2C(C)C)nc1NCc1ccc(-n2ccnn2)cc1",
     "CHEMBL1795087 active; recorded IC50 76 nM; IDENTICAL InChIKey VUIRVWPJNKZOSS-UHFFFAOYSA-N to ML323 (RDKit-verified) - inadvertent internal replicate"),
    ("CHEMBL5898942", None,
     "COc1ncnc(C2CC2)c1-c1ncc2cnn(Cc3ccc(-c4nc(C(F)(F)F)cn4C)cc3)c2n1",
     "pipeline rank-1 lead; recorded IC50 55 nM is a repeated patent-bin value (assay CHEMBL5738663), not a precise measurement"),
    ("CHEMBL6031698", None,
     "CC(C)c1ccccc1-c1ncc2c(n1)n(Cc1ccc(-n3cccn3)cc1)c(=O)n2C",
     "CHEMBL1795087 diverse active; recorded IC50 125 nM patent-bin value (unverified)"),
    ("ML323", 60167849,
     "CC1=CN=C(N=C1NCC2=CC=C(C=C2)N3C=CN=N3)C4=CC=CC=C4C(C)C",
     "literature tool USP1-UAF1 inhibitor (Liang et al. 2014), allosteric cryptic-site binder, not approved"),
    ("SJB3-019A", 78358325,
     "C1=CC=C2C(=C1)C(=O)C3=C(C2=O)OC(=N3)C4=CN=CC=C4",
     "literature tool inhibitor (Mistry et al. 2013, IC50 0.078 uM); quinone, promiscuity/redox concerns reported, not approved"),
    ("pimozide", 16362,
     "C1CN(CCC1N2C3=CC=CC=C3NC2=O)CCCC(C4=CC=C(C=C4)F)C5=CC=C(C=C5)F",
     "early USP1/UAF1 hit (Chen et al. 2011, IC50 2 uM, Ki 0.5 uM); approved antipsychotic for other indication, NOT an approved USP1 drug"),
]

def ensure_9di1_pdb():
    pdb_path = os.path.join(D._CACHE_DIR, "9DI1.pdb")
    if os.path.exists(pdb_path) and os.path.getsize(pdb_path) > 1000:
        return pdb_path
    cif_path = os.path.join(D._CACHE_DIR, "9DI1.cif")
    if not (os.path.exists(cif_path) and os.path.getsize(cif_path) > 1000):
        req = urllib.request.Request("https://files.rcsb.org/download/9DI1.cif",
                                     headers={"User-Agent": "LeadForge-research/1.0"})
        with urllib.request.urlopen(req, timeout=120) as r, open(cif_path, "wb") as f:
            f.write(r.read())
    # atom_site columns (mmCIF): 0 group,1 id,2 type_symbol,3 label_atom_id,
    # 4 label_alt_id,5 label_comp_id,6 label_asym_id,7 label_entity_id,
    # 8 label_seq_id,9 pdbx_PDB_ins_code,10 x,11 y,12 z,13 occ,14 B,
    # 15 pdbx_formal_charge,16 auth_seq_id,17 auth_comp_id,18 auth_asym_id,
    # 19 auth_atom_id,20 pdbx_PDB_model_num
    serial = 0
    with open(cif_path) as fin, open(pdb_path, "w") as fout:
        fout.write("HEADER    CONVERTED FROM 9DI1 mmCIF (atom_site) HP-262\n")
        for line in fin:
            if not (line.startswith("ATOM ") or line.startswith("HETATM ")):
                continue
            p = line.split()
            if len(p) < 21:
                continue
            group, atom, comp = p[0], p[19], p[17]
            chain, resseq = p[18], p[16]
            if comp == "A1IB8":
                comp = "KSQ"  # KSQ-4279, 39 heavy atoms
            elif len(comp) > 3:
                comp = comp[:3]
            serial += 1
            fout.write(f"{group:<6s}{serial:5d} {atom:^4s} {comp:>3s} {chain:1s}"
                       f"{int(resseq):4d}    {float(p[10]):8.3f}{float(p[11]):8.3f}"
                       f"{float(p[12]):8.3f}{float(p[13]):6.2f}{float(p[14]):6.2f}"
                       f"          {p[2]:>2s}\n")
        fout.write("END\n")
    return pdb_path

params = FilterCatalogParams()
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_A)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_B)
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS_C)
catalog = FilterCatalog(params)

pdb_path = ensure_9di1_pdb()
center = D._ligand_center(pdb_path)
print("9DI1 centre (dock._ligand_center):", center, flush=True)
# verify centre ligand identity: largest HETATM group
from collections import defaultdict
groups = defaultdict(int)
for line in open(pdb_path):
    if line.startswith("HETATM"):
        groups[(line[17:20].strip(), line[21], line[22:26].strip())] += 1
print("HETATM groups:", dict(groups), flush=True)

results = []
for name, cid, smiles, note in COMPOUNDS:
    mol = Chem.MolFromSmiles(smiles)
    formula = rdMolDescriptors.CalcMolFormula(mol) if mol else None
    pains = [e.GetDescription() for e in catalog.GetMatches(mol)] if mol else ["unparseable"]
    desc = {"mw": round(Descriptors.MolWt(mol), 2), "logp": round(Crippen.MolLogP(mol), 2),
            "hbd": Lipinski.NumHDonors(mol), "hba": Lipinski.NumHAcceptors(mol),
            "formula": formula,
            "lipinski_violations": int(Descriptors.MolWt(mol) > 500) + int(Crippen.MolLogP(mol) > 5)
            + int(Lipinski.NumHDonors(mol) > 5) + int(Lipinski.NumHAcceptors(mol) > 10)}
    r = D.dock(smiles, "9DI1", center, box_size=22.5)
    print(name, formula, pains, r, flush=True)
    results.append({"name": name, "pubchem_cid": cid, "smiles": smiles,
                    "literature": note, "descriptors": desc, "pains": pains,
                    "docking_9DI1_cryptic_site": r})

out = {
    "topic": "HP-262 USP1 benchmark",
    "audit": "Pipeline: UniProt O94782 correct; ChEMBL CHEMBL1795087 correct (component O94782). Structure auto-pick 6DO5 wrong for docking (KLHDC2 + USP1 C-end degron peptide, PMID 30526872; no ligand site, docking skipped). Leads similarity-ranked KSQ analogues, patent-binned 55 nM values. Corrected run docks at 9DI1 KSQ-4279 cryptic site.",
    "structure": {"pdb_id": "9DI1", "method": "cryo-EM", "resolution_A": 2.70,
                  "protein": "human USP1 (chain B) - UAF1/WDR48 (chain A) - ubiquitin (chain C) complex",
                  "site": "allosteric cryptic pocket, KSQ-4279 (A1IB8, renamed KSQ in converted PDB, auth chain B residue 802, 39 atoms)",
                  "centre": [round(c, 2) for c in center],
                  "centre_method": "dock._ligand_center on mmCIF-converted PDB; HETATM groups printed in log",
                  "note": "9DI1 is mmCIF-only at RCSB (legacy .pdb 404 checked 2026-12-20); conversion preserves atom_site coordinates; Zn/buffer stripped by receptor prep"},
    "protocol": "AutoDock Vina 1.2.7, box 22.5 A, exhaustiveness 8, 3 poses",
    "results": results,
}
with open("../hidden_files/dock-HP-262-2026-12-20-CORRECTED.json", "w") as f:
    json.dump(out, f, indent=1)
print("SAVED corrected json")
