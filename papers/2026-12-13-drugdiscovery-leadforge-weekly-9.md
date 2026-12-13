# Computational triage across seven drug targets in one week: a validated open-data pipeline (UniProt → ChEMBL → RDKit → AutoDock Vina) with rediscovery controls and structure audits (week of 7–13 Dec 2026)

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification.**

**Author:** Zubair Ali, Pharm-D student, SMBBMU Larkana, Pakistan · **Drafting assistant:** Lapis (AI)

## Week of 2026-12-07 → 2026-12-13 (7 daily targets, Runs #66–#72)

**STATUS: DRAFT ONLY — never submit. Journal submission is Zubair's action under his own name.**

---

## Abstract
We ran a fully computational, open-data drug-discovery triage pipeline on seven targets over seven days: human SIRT6, human IDO1, *M. tuberculosis* DprE2, human CETP, *P. aeruginosa* PqsR/MvfR, *M. tuberculosis* QcrB, and human HIF-2alpha/EPAS1, each against a named reference drug (MDL-800, epacadostat, BTZ043, anacetrapib, M64, telacebec, belzutifan). For each target, known ligands were retrieved from ChEMBL (or, where ChEMBL lacked usable data, by PubChem similarity fallback), ranked by a transparent composite score, and the top five leads were docked with AutoDock Vina into an audited experimental structure alongside the reference drug as control. Clear docking wins over the reference were seen for SIRT6 (two leads), IDO1 (all five leads, by 1.78–3.48 kcal/mol) and CETP (two leads clearly, ~0.5–0.6 kcal/mol, consistent with their single-digit-nanomolar measured IC50s). No lead clearly beat the reference for DprE2, PqsR, QcrB or HIF-2alpha; in the last case belzutifan itself was rediscovered at rank 2 (similarity 1.0, IC50 9 nM) and cross-docked best (−9.12 kcal/mol). Two structure-audit catches are reported: an auto-picked structure that was the wrong protein/domain (7Q5V, PHD2, for HIF-2alpha) and a docking centre that landed on a cardiolipin lipid (QcrB/7E1W) — both discarded after manual verification. All results are computational triage only; no compound here is a drug, and wet-lab assays decide.

## Methods
Pipeline: UniProtKB target resolution → ChEMBL target by UniProt accession (single-protein human preferred; organism/name checked) → ChEMBL bioactivities (pChEMBL-filtered) → PubChem query verification → RDKit Morgan-fingerprint Tanimoto similarity → ADMET panel (Lipinski/Veber, PAINS, ToxGuard Tox21 kNN) → composite lead score (similarity×40 + Lipinski×20 + Veber×10 + PAINS-clean×10 + low-tox×20). Where ChEMBL had no usable target/activities (DprE2: no target; QcrB: 6 activities, none with pChEMBL; PqsR: fallback used), leads came from PubChem fastsimilarity_2d to the reference drug, scored identically, with no measured potency attached. Docking: AutoDock Vina, 22.5 Å box, exhaustiveness 8, meeko ligand preparation; centre = co-crystallised ligand centroid after manual HETATM audit of every structure (auto-pick never trusted blindly — see Discussion). Reference drug docked in every run as control (self re-dock where the structure is its co-complex, cross-dock otherwise, stated per run). A lead "beats" the reference only if its margin exceeds Vina's noise floor (~0.5 kcal/mol).

## Results summary
| Run | Date | Target (ref) | Structure | Best lead vs reference (kcal/mol) | Verdict |
|---|---|---|---|---|---|
| #66 | 2026-12-07 | Human SIRT6 (MDL-800) | per report | CHEMBL4440358 −10.32 | Two leads beat reference |
| #67 | 2026-12-08 | Human IDO1 (epacadostat) | per report | all five ahead by 1.78–3.48 | Clear win |
| #68 | 2026-12-09 | Mtb DprE2 (BTZ043) | cryo-EM 21GR | CID 73346322 −8.40 vs −8.34 | No beat (0.06 = noise) |
| #69 | 2026-12-10 | Human CETP (anacetrapib) | X-ray 2OBD | CHEMBL3965631 −12.10 vs −11.51 | Two clear beats; IC50 1.9 nM |
| #70 | 2026-12-11 | P. aeruginosa PqsR (M64) | per report | CID 3901842 −8.32 vs −10.19 | No beat |
| #71 | 2026-12-12 | Mtb QcrB (telacebec) | cryo-EM 7E1W | CID 68235232 −10.62 vs −10.35 | Tie (0.27 = noise) |
| #72 | 2026-12-13 | Human HIF-2alpha (belzutifan) | X-ray 6X21 (1.54 Å) | CHEMBL5723338 −8.47 vs −9.12 | No beat; rediscovery PASS |

Full per-run reports: `leadforge-daily-{SIRT6,IDO1,DprE2,CETP,PqsR,QcrB,EPAS1}-2026-12-{07..13}.md/.json` in the LeadForge goal workspace (hidden_files).

## Discussion
Three of seven targets produced clear in-silico wins; four did not, and the negative results are reported with the same prominence. The pattern is informative: wins came where the reference is a tool/clinical-stage compound with headroom (MDL-800, epacadostat) or where measured potency already favoured the leads (CETP); no win came against highly optimised approved drugs (belzutifan) or where leads were similarity-only analogues without measured activity (DprE2, PqsR, QcrB fallbacks). The week's two audit catches — 7Q5V being PHD2 rather than HIF-2alpha PAS-B, and the QcrB centre landing on cardiolipin — show that automated structure/centre picking fails silently and must be verified residue-by-residue; both would have produced confident, wrong numbers. Limitations: docking scores are not potency; mixed IC50/EC50 ChEMBL records are not interchangeable; top leads are usually one chemical series, not independent chemotypes; fallback leads carry no measured activity. Nothing here is a treatment or cure claim. The next step for any lead named here is a wet-lab assay, not a claim.

## References (sources used live, per run)
UniProtKB (rest.uniprot.org); ChEMBL (ebi.ac.uk/chembl); PubChem PUG REST; RCSB PDB (rcsb.org) — structures 21GR, 2OBD, 7E1W, 6X21 and per-report structures for SIRT6/IDO1/PqsR; RDKit; AutoDock Vina 1.2.7; meeko. Per-compound ChEMBL/PubChem identifiers are in the daily JSON reports.
