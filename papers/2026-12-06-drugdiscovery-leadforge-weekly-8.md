# Computational triage of small-molecule leads against six high-burden disease targets: a one-week, fully automated UniProt–ChEMBL–PubChem–RDKit–AutoDock Vina pipeline with honest noise accounting (week of 1–6 Dec 2026)

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification.**

**Author:** Zubair Ali, Pharm-D student, SMBBMU Larkana, Pakistan · **Drafting assistant:** Lapis (AI)

## Week of 2026-12-01 → 2026-12-06 (6 daily targets)

**STATUS: DRAFT ONLY — never submit. Journal submission is Zubair's action under his own name.**

---

## Proposed title (placeholder)
"Computational triage of small-molecule leads against six high-burden disease targets: a one-week, fully automated UniProt–ChEMBL–PubChem–RDKit–AutoDock Vina pipeline with honest noise accounting"

## Abstract
We report a one-week, fully automated drug-discovery triage campaign covering six targets from cancer, tuberculosis and Gram-negative antimicrobial resistance: *Pseudomonas aeruginosa* PBP3, human CDK9, human FGFR2, *Mycobacterium tuberculosis* KasA, *Escherichia coli* PBP3, and human NAMPT. For each target, known ligands were retrieved live from ChEMBL, ranked by a composite score (Morgan-fingerprint similarity, Lipinski/Veber, PAINS, Tox21 kNN read-across), and the top five leads were docked with AutoDock Vina against a verified RCSB structure, alongside a re-dock of the reference drug. Three of six targets produced a lead docking better than its reference drug by more than the demonstrated Vina noise floor: CHEMBL5998092 against NAMPT (−10.23 vs FK866 −9.12 kcal/mol), CHEMBL5171314 against FGFR2 (−9.31 vs pemigatinib −8.20), and CHEMBL3927078 against CDK9 (−9.98 vs atuveciclib −9.07). Two targets produced only ties (both PBP3 runs), and the KasA run produced a single lead on thin data (one ChEMBL ligand). Every lead is a known ChEMBL active with measured sub-nanomolar to micromolar potency; no new chemotype was designed. All results are computational triage only: no efficacy, safety or treatment claim is made, and every lead requires wet-lab enzymatic and cellular validation. The campaign also documents recurring failure modes — wrong-target ChEMBL fallbacks, modified-residue docking centres, and a flexible-ligand Vina stall — and the corrections applied to each.

## Introduction
- Drug discovery is slow and expensive; computational triage narrows the search before any wet-lab work, but only if its error bars are reported as honestly as its hits.
- LeadForge AI is an automated pipeline (UniProtKB → ChEMBL → PubChem → RDKit → ADMET/ToxGuard → AutoDock Vina) run daily against one new disease target.
- This paper compiles one week (1–6 Dec 2026, runs #60–#65): three cancer targets (CDK9, FGFR2, NAMPT), two antimicrobial targets (P. aeruginosa PBP3, E. coli PBP3), one tuberculosis target (KasA).
- Scope statement: all compounds are existing ChEMBL actives; this is rediscovery and re-ranking, not de novo design.

## Methods
1. **Target identification.** UniProtKB accession → ChEMBL target mapping, verified live; text-search fallbacks were rejected when the mapped target did not match the accession (PBP3 run, 1 Dec).
2. **Known-ligand retrieval.** ChEMBL bioactivities for the mapped target; numeric IC50/Ki retained.
3. **Query verification.** Reference drug verified via PubChem PUG REST; SMILES used for docking.
4. **Similarity screen.** RDKit Morgan fingerprints, Tanimoto vs the reference drug (top 25).
5. **ADMET + safety panel.** RDKit Lipinski/Veber/PAINS + ToxGuard Tox21 kNN read-across (12 assays).
6. **Lead ranking.** Composite score: similarity×40 + Lipinski×20 + Veber×10 + PAINS×10 + tox×20.
7. **Molecular docking.** AutoDock Vina (meeko), box 22.5 Å, exhaustiveness 8, 3 poses; centre from `dock._ligand_center` (never hand-rolled); centre audited against the largest drug-like HETATM group; PDB title verified in-script. Reference drug re-docked in the same pocket as the control. Where the structure was not a reference co-crystal, the comparison is labelled a cross-dock.
8. **Noise accounting.** Same-molecule re-docks and reference-copy docks were used to measure the setup's own spread (FGFR2: 0.70 kcal/mol for pemigatinib from two SMILES variants; PBP3-ecoli: 0.06 for aztreonam re-docked twice). Margins inside that spread are reported as ties.
9. **Fallbacks.** Where ChEMBL had no target-specific bioactivities, PubChem `fastsimilarity_2d` was used (E. coli PBP3, 5 Dec) with the explicit note that no measured potency attaches to fallback leads.

## Results summary

| Date | Target | Reference | Ligands | Best lead (dock) | Ref re-dock | Margin | Verdict |
|---|---|---|---|---|---|---|---|
| 1 Dec | *P. aeruginosa* PBP3 | ceftazidime | 7 | Ceftobiprole −8.20 | −7.95 | 0.25 | Tie / rediscovery |
| 2 Dec | Human CDK9 | atuveciclib | 51 | CHEMBL3927078 −9.98 | −9.07 | 0.91 | Lead docks better; ties flavopiridol control (−9.99) |
| 3 Dec | Human FGFR2 | pemigatinib | 40 | CHEMBL5171314 −9.31 | −8.20 | 1.11 | Lead docks better; margin shrinks to 0.41 vs pemigatinib's own ChEMBL-copy dock |
| 4 Dec | *M. tuberculosis* KasA | thiolactomycin | 1 | CHEMBL2204380 −7.10 | −6.11 | 0.99 | Lead docks better; thin data, floppy lead |
| 5 Dec | *E. coli* PBP3 | aztreonam | 0 (fallback) | CID 53320058 −8.02 | −7.92 | 0.10 | Tie; no measured potency |
| 6 Dec | Human NAMPT | FK866 | 49 | CHEMBL5998092 −10.23 | −9.12 | 1.11 | Lead docks better; scaffold hop, IC50 0.8 nM |

- **Best single result of the week:** CHEMBL5998092 vs NAMPT — −10.23 kcal/mol, tight top-3 poses, measured IC50 0.8 nM, PAINS-clean, 0 Lipinski violations, Tanimoto 0.235 to FK866 (scaffold hop).
- **Rediscovery validation:** FK866 (NAMPT), pemigatinib (FGFR2) and ceftazidime (PBP3) were all recovered from their targets' own ChEMBL records, validating target–ligand linkage.
- **Failures recorded:** CHEMBL4440516 (NAMPT, Ki 0.2 nM) could not be docked — Vina stalled 20+ min on a 40-rotatable-bond ligand and was stopped; the first PBP3 run was discarded after a maltase-glucoamylase fallback; the CDK9 auto-pick (3MI9) was rejected for having no drug-like ligand; the KasA run first used the wrong accession (P9WQG9, an acetyltransferase) and was corrected to P9WQD9.

## Discussion
- Three of six targets yielded a docking win above noise; all three wins are known actives, and in two cases (FGFR2, CDK9) the win shrinks or vanishes against a stricter baseline (reference's own ChEMBL-copy dock; co-crystallised ligand self re-dock). The honest headline is "three pocket-fit edges, all needing assays", not "three better drugs".
- Docking and measured potency disagree more often than they agree this week (best measured FGFR2 compound docked worst; best measured NAMPT binder could not be docked at all). A single Vina score does not track potency across scaffolds.
- The week's most valuable output may be methodological: the noise floor measured from same-molecule re-docks (0.06–0.70 kcal/mol) is the yardstick every margin must clear, and the centre-audit rule (never hand-roll; verify the picked residue is a drug-like ligand) caught two bad centres.
- Limitations: single rigid-receptor structure per target; no molecular dynamics, no induced fit, no water network; cross-dock baselines where no reference co-crystal exists; thin ligand sets for KasA and PBP3; no selectivity panels (CDK family, FGFR family, NAD-pathway enzymes); NAMPT's narrow toxicity window untested.

## Conclusion
Automated weekly triage across six targets produced three leads that dock better than their reference drugs by more than the measured noise floor, headed by CHEMBL5998092 against NAMPT. All are known actives requiring enzymatic and cellular validation. The pipeline's value this week is as much in its documented corrections and noise accounting as in its shortlist.

## References (to be completed)
- UniProtKB, ChEMBL, PubChem PUG REST, RCSB PDB — live data sources accessed 1–6 Dec 2026 (per-run accession/target/PDB IDs in the daily reports).
- AutoDock Vina; RDKit; meeko.
- Daily run reports #60–#65: `leadforge-daily-PBP3-2026-12-01.md`, `leadforge-daily-cdk9-2026-12-02.md`, `leadforge-daily-fgfr2-2026-12-03.md`, `leadforge-daily-KasA-2026-12-04.md`, `leadforge-daily-PBP3-ecoli-2026-12-05.md`, `leadforge-daily-NAMPT-2026-12-06.md` (raw data: matching `run_*_raw.json` files).
- Compound activity values as recorded in ChEMBL (IC50/Ki, assay-dependent; see daily reports for assay notes).

---
*LeadForge AI — weekly paper draft skeleton, compiled 2026-12-06 from runs #60–#65. DRAFT ONLY, never submitted. No cure or treatment claims. All numbers are computational triage; wet-lab validation decides.*
