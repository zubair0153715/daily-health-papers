# Computational triage across seven drug targets in one week: a validated open-data pipeline (UniProt → ChEMBL → RDKit → AutoDock Vina) with rediscovery controls, control-repeat noise floors and structure audits (week of 14–20 Dec 2026)

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification.**

**Author:** Zubair Ali, Pharm-D student, SMBBMU Larkana, Pakistan · **Drafting assistant:** Lapis (AI)

## Week of 2026-12-14 → 2026-12-20 (7 daily targets, Runs #73–#79)

**STATUS: DRAFT ONLY — never submit. Journal submission is Zubair's action under his own name.**

---

## Abstract
We ran a fully computational, open-data drug-discovery triage pipeline on seven targets over seven days: human DHODH, human NLRP3, *E. coli* BamA, human AURKA, human IDH2, human HDAC1, and *M. tuberculosis* ATP synthase subunit c (AtpE), each against a named reference drug (brequinar, MCC950, darobactin A, alisertib, enasidenib, vorinostat, bedaquiline). For each target, known ligands were retrieved from ChEMBL (or, where ChEMBL lacked a usable target, by PubChem similarity fallback), ranked by a transparent composite score, and the top leads were docked with AutoDock Vina into an audited experimental structure alongside the reference drug as control, with the control repeated to measure each run's own noise floor. Clear docking wins over the reference were seen for DHODH (CHEMBL4744558, −11.95 vs −9.00 kcal/mol, also the strongest measured activity, IC50 0.12 nM) and, nominally, IDH2 (two leads ahead, margins outside that run's 0.08 kcal/mol noise floor but with size/pose/tox cautions). No lead beat the reference for NLRP3, AURKA, HDAC1 (nominal margin 0.45 kcal/mol, smaller than the 0.57 kcal/mol control repeat spread) or AtpE (bedaquiline self redock −8.31 kcal/mol on both repeats; best lead −7.92). BamA produced no docking scores and no measured potency exists in the fallback data, so no verdict was claimed. Rediscovery passed exactly for NLRP3, BamA, AURKA, IDH2 and HDAC1; it failed for AtpE for a verified reason (bedaquiline's only records under the target are %-inhibition mutant assays without pChEMBL, excluded by the potency filter). Structure/centre audits caught traps in four of seven runs (NLRP3/BamA/AURKA/HDAC1 centre or structure picks, plus a wrong-subunit UniProt label for AtpE). All results are computational triage only; no compound here is a drug, and wet-lab assays decide.

## Methods
Pipeline: UniProtKB target resolution → ChEMBL target verified by component accession/organism (auto-pick never trusted; wrong picks corrected and recorded) → ChEMBL bioactivities (pChEMBL-filtered) → PubChem query verification → RDKit Morgan-fingerprint Tanimoto similarity → ADMET panel (Lipinski/Veber, PAINS, ToxGuard Tox21 kNN) → composite lead score (similarity×40 + Lipinski×20 + Veber×10 + PAINS-clean×10 + low-tox×20). Where ChEMBL had no usable target (BamA), leads came from PubChem similarity to the reference drug, scored identically, with no measured potency attached. Docking: AutoDock Vina, 22.5 Å box, exhaustiveness 8, meeko ligand preparation; centre = co-crystallised ligand (or verified functional residue) centroid after manual HETATM audit of every structure. Reference drug docked in every run as control (self re-dock where the structure is its co-complex, cross-dock otherwise, stated per run) and repeated once, so each run reports its own control repeat spread as the noise floor. A lead "beats" the reference only if its margin exceeds that run's noise floor.

## Results summary
| Run | Date | Target (ref) | Structure | Best lead vs reference (kcal/mol) | Verdict |
|---|---|---|---|---|---|
| #73 | 2026-12-14 | Human DHODH (brequinar) | per report | CHEMBL4744558 −11.95 vs −9.00 | Clear win; IC50 0.12 nM |
| #74 | 2026-12-15 | Human NLRP3 (MCC950) | per report | CHEMBL5422387/CHEMBL5409389 −9.18 vs −10.03 | No beat; rediscovery PASS |
| #75 | 2026-12-16 | E. coli BamA (darobactin A) | — (no scores) | — | Cannot say; no ChEMBL target, fallback only |
| #76 | 2026-12-17 | Human AURKA (alisertib) | per report | CHEMBL3897985 −9.27 vs QUERY −9.28/−9.27 | Tie at best; no beat |
| #77 | 2026-12-18 | Human IDH2 (enasidenib) | per report | CHEMBL5415614 −12.23, margin 0.73, noise 0.08 | Nominal win, cautions stated |
| #78 | 2026-12-19 | Human HDAC1 (vorinostat) | X-ray 5ICN (3.30 Å) | CHEMBL4241807 −7.72 vs best QUERY −7.27, spread 0.57 | Nominal only; margin < noise |
| #79 | 2026-12-20 | Mtb AtpE (bedaquiline) | cryo-EM 8J0S (2.58 Å) | CHEMBL3752792 −7.92 vs redock −8.31/−8.31 | No beat; rediscovery explained-fail |

Full per-run reports: `leadforge-daily-{DHODH-human,NLRP3,BamA,AURKA,IDH2,HDAC1,AtpE}-2026-12-{14..20}.md/.json` in the LeadForge goal workspace (hidden_files).

## Discussion
Two of seven targets produced in-silico wins (one clear, one nominal with cautions); four produced no beat, and one (BamA) produced no verdict at all — reported with the same prominence as the wins. The pattern matches earlier weeks: wins come where the reference leaves headroom or measured potency already favours the lead (DHODH, where docking and assay agree); no win came against highly optimised approved drugs (bedaquiline, vorinostat, alisertib, enasidenib-class pockets) once each run's own control repeat spread is used as the bar — HDAC1 is the cleanest example, where a 0.45 kcal/mol "win" dissolved against a 0.57 kcal/mol noise floor. The week's audits are the methodological result: an auto centre on inositol hexakisphosphate instead of the HDAC1 catalytic tunnel (5ICN), allosteric/wrong-kinase structures rejected for AURKA, a wrong-subunit UniProt label for AtpE (epsilon chain P9WPV1 vs subunit c P9WPS1, with the ChEMBL complex verified component-by-component), and a rediscovery failure traced to %-only mutant records rather than hidden. Automated target/structure/centre picking fails silently; every number here survived a manual check, and the ones that did not were discarded. Limitations: docking scores are not potency; self redocks flatter the reference; mixed IC50/Ki ChEMBL records are not interchangeable; top leads are usually one chemical series and already-known compounds, so novelty/patent value is limited; fallback leads carry no measured activity. Nothing here is a treatment or cure claim. The next step for any lead named here is a wet-lab assay in the same experiment as its reference, not a claim.

## References (sources used live, per run)
UniProtKB (rest.uniprot.org); ChEMBL (ebi.ac.uk/chembl); PubChem PUG REST; RCSB PDB (rcsb.org) — structures 5ICN, 8J0S and per-report structures for DHODH/NLRP3/AURKA/IDH2 (BamA: none docked); RDKit; AutoDock Vina 1.2.7; meeko. Per-compound ChEMBL/PubChem identifiers are in the daily JSON reports.
