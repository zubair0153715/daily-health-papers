import json, sys, urllib.request, urllib.parse
sys.path.insert(0, "/home/hatch/workspace/clinic-demo")
from app.discovery import dock as D
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, FilterCatalog
from collections import defaultdict

def pubchem(name):
    q = urllib.parse.quote(name)
    d = json.load(urllib.request.urlopen(f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{q}/property/CanonicalSMILES,ConnectivitySMILES/JSON", timeout=60))
    p = d["PropertyTable"]["Properties"][0]
    return p["CID"], p.get("CanonicalSMILES") or p.get("ConnectivitySMILES")

def pains(s):
    m = Chem.MolFromSmiles(s); params = FilterCatalog.FilterCatalogParams()
    for c in [FilterCatalog.FilterCatalogParams.FilterCatalogs.PAINS_A, FilterCatalog.FilterCatalogParams.FilterCatalogs.PAINS_B, FilterCatalog.FilterCatalogParams.FilterCatalogs.PAINS_C]:
        params.AddCatalog(c)
    return [e.GetDescription() for e in FilterCatalog.FilterCatalog(params).GetMatches(m)]

def hetatm(pdb):
    txt = urllib.request.urlopen(f"https://files.rcsb.org/download/{pdb}.pdb", timeout=60).read().decode()
    g = defaultdict(list)
    for line in txt.splitlines():
        if line.startswith("HETATM"):
            g[(line[17:20].strip(), line[21], line[22:26].strip())].append((float(line[30:38]), float(line[38:46]), float(line[46:54])))
    return [{"res":k[0],"chain":k[1],"seq":k[2],"atoms":len(v),"centroid":[round(sum(p[i] for p in v)/len(v),2) for i in range(3)]} for k,v in sorted(g.items()) if k[0] not in ("HOH","WAT")]

if __name__ == "__main__":
    # pipe_json pdb center_xyz(comma) out control...
    src, pdb, center_s, out = sys.argv[1:5]
    controls = sys.argv[5:]
    center = [float(x) for x in center_s.split(",")]
    het = hetatm(pdb)
    print("HETATM_NONWATER", json.dumps(het), flush=True)
    print("CENTER", center, flush=True)
    pipe = json.load(open(src))
    items = []
    for l in [x for x in pipe.get("leads",[]) if x.get("label")!="QUERY"][:4]:
        items.append((l["label"], None, l["smiles"], f"pipeline lead sim {l.get('similarity')} {l.get('known_activity')}"))
    for name in controls:
        cid, smi = pubchem(name); items.append((name, cid, smi, "reference/control"))
    res = {"pdb":pdb,"center_used":center,"hetatm_nonwater":het,"pipeline_target":pipe.get("target"),"pipeline_docking":pipe.get("docking"),"compounds":[]}
    for name,cid,smi,role in items:
        m = Chem.MolFromSmiles(smi)
        r = D.dock(smi, pdb, center, box_size=22.5)
        e = {"name":name,"cid":cid,"role":role,"smiles":smi,"mw":round(Descriptors.MolWt(m),1),"logp":round(Crippen.MolLogP(m),2),"pains":pains(smi),"dock":r}
        res["compounds"].append(e)
        print(name, cid, r.get("affinity_kcal_mol"), r.get("poses"), e["mw"], e["logp"], e["pains"], role, flush=True)
    json.dump(res, open(out,"w"), indent=1)
    print("SAVED", out)
