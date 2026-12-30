# Docking Cannot Settle It, Part II: Eight Daily LeadForge Triage Runs (BCL2, CDK2, Dengue NS2B-NS3, Mtb PknB, FABP4, SHP2, Mtb LeuS, MAT2A) and the Audits That Changed the Answer (week of 21–27 Dec 2026)

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification.**

**Author:** Zubair Ali, Pharm-D student, SMBBMU Larkana, Pakistan · **Drafting assistant:** Lapis (AI)

## Week of 2026-12-21 → 2026-12-27 (8 daily targets, Runs #80–#87)

**STATUS: DRAFT ONLY — never submit. Journal submission is Zubair's action under his own name.**

---

## Abstract
We ran a fixed computational triage pipeline (ChEMBL bioactivity retrieval, RDKit similarity/ADMET ranking, AutoDock Vina docking against an audited crystal structure, and a six-stage verify pipeline) on eight disease targets in eight days, each against a named reference inhibitor. In no case did a docked lead provably beat the reference: nominal docking margins (0.04–1.62 kcal/mol) sat inside Vina's typical ±1–2 kcal/mol error, and measured ChEMBL potencies either agreed with the reference staying ahead or contradicted the docking rank outright (MAT2A: best-docked lead 1.62 kcal/mol ahead in silico, ~10× weaker measured). The scientifically useful output was not ranking but auditing: a dimer-interface pocket that monomer docking would have missed (MAT2A), a tautomer artefact that hid the reference drug at similarity 0.58 (MAT2A/AG-270), a boron series Vina cannot score at all (Mtb LeuS benzoxaboroles), an assay-floored Ki ladder (BCL2), and a peptide reference that cannot be docked or compared (dengue NS2B-NS3/aprotinin). Docking is triage, not proof. Only a lab assay decides.

## Methods
- Pipeline: `run_pipeline(target, query_name=reference, top_n=25, dock_top_n=0)` — UniProt + ChEMBL target ID, ChEMBL bioactivities, PubChem query verification, RDKit Morgan-fingerprint similarity, Lipinski/Veber/PAINS + ToxGuard panel, composite ranking.
- Full-pool audit per target: all ChEMBL activity pages fetched live; pChEMBL counts reported; kinetic (kon/k_off) records flagged where they inflate counts.
- Rediscovery check: reference drug must be found in the pool (tautomer-canonical SMILES comparison where similarity looks wrong).
- Docking: AutoDock Vina, box 22.5 Å, exhaustiveness 16 (BCL2 exh. 2, noted), centre always `dock._ligand_center` with HETATM audit (cofactors/glycans/lipids/buffers excluded); reference control docked twice for repeat spread; top-5 distinct leads docked.
- Structure audits before docking: domain/site match, cognate vs same-series ligand, oligomeric state of the pocket (MAT2A dimer build from RCSB assembly1).
- Verify pipeline (top/best-docked lead): docking delta, Boltz-2/Chai-1 inputs (free routes; AlphaFold 3 not used — restricted weights), RDKit ADMET, CellGemma, MedGemma, virtual-patient PK/PD simulation. Blocked stages reported blocked with exact reason.
- Honesty rules: no invented numbers, no cure claims, measured data outrank docking rank, all leads are known measured compounds unless stated.

## Results summary
| Run | Date | Target (ref) | Best docked lead vs control | Measured verdict | Verify |
|---|---|---|---|---|---|
| #80 | 21 Dec | BCL2 (venetoclax) | CHEMBL4228713 -11.84 vs -11.55 (margin 0.29) | Ki assay-floored for all incl. venetoclax; no beat claimable | — |
| #81 | 22 Dec | CDK2 (dinaciclib) | CHEMBL4446357 -10.01 vs -8.91 (margin 1.10, pose ladder inconsistent) | Dinaciclib IC50 1 nM; no clean beat | — |
| #82 | 23 Dec | Dengue NS2B-NS3 (aprotinin) | CHEMBL5092085 -8.43 vs control CHEMBL5075993 -8.30/-8.19 | Lead IC50 12 nM vs control 6 nM; reference peptide undockable | — |
| #83 | 23 Dec | Mtb PknB (GW779439X) | CHEMBL5283041 -9.91 vs -9.81/-9.80 | Lead Kd 180 nM vs ref 26 nM; no beat | — |
| #84 | 24 Dec | FABP4 (BMS309403) | CHEMBL247529 -11.09 vs -11.13/-11.11 cognate | Ranking flips with assay format; no proven win | 1/6-class (ADMET) |
| #85 | 25 Dec | SHP2 (SHP099) | CHEMBL4789817 -9.93 vs -10.11/-10.13 cognate | Later-gen leads genuinely 15–50× more potent measured — docking missed it | ADMET done, rest blocked |
| #86 | 26 Dec | Mtb LeuS (GSK656) | Docking blocked — Vina has no boron atom type (7/7 failed) | CHEMBL4077894 56 nM + CHEMBL4104309 76 nM beat GSK656 200 nM measured; S-stereo essential | 1/6 |
| #87 | 27 Dec | MAT2A (AG-270) | CHEMBL4521249 -13.84 vs -12.22/-12.21 (dimer receptor) | Lead IC50 4.0 nM vs AG-270 0.398 nM — docking/measured discordant | 3/6 |

## Discussion (points to expand)
1. Zero proven docking beats in eight runs is the expected result when references are optimised clinical/tool compounds and leads are their own analog series — the pipeline is a comparison/audit tool, not a discovery claim machine.
2. Audits changed conclusions more than scores did: MAT2A dimer pocket (11/25 contact residues from chain B), MAT2A tautomer rediscovery (sim 0.58 for the reference itself), LeuS boron block, BCL2 assay floor, dengue peptide reference, SHP2 cognate-structure bias favouring the control.
3. Docking-vs-measured discordance (MAT2A, SHP2, PknB) quantifies why a 1–2 kcal/mol margin must never be reported as a win.
4. Verify-pipeline reality on free routes: ADMET (local RDKit) always completes; Boltz-2/CellGemma/MedGemma blocked from VM all week (Space API 404/400, gated weights) — inputs generated, no numbers invented. Virtual-patient occupancy inherits docking error (MAT2A 98.9% artefact) and must be labelled as such.
5. Developability, not potency, is the recurring bottleneck: BCL2 logP 8–9, MAT2A logP >6/insoluble, FABP4 insoluble series.
6. Limitations: single Vina protocol, rigid receptor, no MD/free-energy, ChEMBL cross-assay heterogeneity, pipeline slice (top-50) vs full pool, no wet-lab data. Only a lab assay decides.

## References (to complete before any submission)
- ChEMBL target/activity records per run (CHEMBL ids in daily reports #80–#87).
- UniProt entries: P10415, P24941, P29990, P9WI81, P15090, Q06124, P9WFV1, P31153.
- PDB structures used per run (incl. 7KCF MAT2A dimer assembly1, 7PQK LeuS, 5EHR SHP2, 2NNQ FABP4).
- AutoDock Vina 1.2.7; RDKit; meeko; Boltz-2 (MIT) / Chai-1 routes; CellGemma; MedGemma (gated).
- Daily reports: `leadforge-daily-*-2026-12-2*.md` in this folder (runs #80–#87) with matching JSON.

**Status: skeleton only. Numbers above are copied from the daily reports; re-verify every number against its report JSON before drafting prose. DRAFT ONLY — never submit without Zubair's explicit go-ahead.**
