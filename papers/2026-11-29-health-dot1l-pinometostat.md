# Pinometostat's Own Analogues Out-Dock It on DOT1L by 0.48 kcal/mol — Inside Vina Noise, While the Measured Ki Crowns CHEMBL3414626 at 0.012 nM

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-11-29 · **Health Papers Agent — Paper #132** (daily 5-paper run)

**Keywords:** DOT1L; KMT2A-rearranged leukaemia; MLL; pinometostat; H3K79 methylation; SAM-competitive inhibitor; molecular docking; ChEMBL; Pakistan

---

## Abstract

KMT2A-rearranged acute leukaemia carries a poor prognosis: rearrangements occur in up to 10% of acute leukaemias and 80% of infant acute lymphoblastic leukaemia, with overall survival below 25%, and the only targeted therapy to reach patients — the menin inhibitor revumenib, FDA-approved in November 2024 — still leaves most patients without a durable remission. DOT1L, the sole H3K79 methyltransferase, is aberrantly recruited by MLL fusion proteins, and its first inhibitor pinometostat (Ki 80 pM) showed proof of concept but only 2 complete remissions in 51 patients in its phase 1 trial, with continuous intravenous infusion required. We re-screened the target with the standardised LeadForge protocol (UniProtKB Q8TEK3 → ChEMBL target CHEMBL1795117, 30 bioactivities → PubChem → RDKit → PAINS/ADMET → AutoDock Vina 1.2.7 against PDB 4HRA, human DOT1L in complex with pinometostat itself, 3.15 Å) and docked the top five leads plus pinometostat in the SAM pocket. The headline result is a near-tie that changes nothing on its own: the best-docking lead, the deaza-analogue CHEMBL4106621 (measured IC50 0.59 nM), scored −9.84 kcal/mol against pinometostat's −9.36 — a 0.48 kcal/mol gap entirely inside Vina's ±1–2 kcal/mol noise — and the molecule with the best measured potency, CHEMBL3414626 (Ki 0.012 nM, 6.7-fold better than pinometostat), docked only third at −9.54. All six docked compounds are pinometostat stereoisomers or close analogues; the screen found no new chemotype. The falsifiable next step is a head-to-head enzyme assay: CHEMBL3414626 and CHEMBL4106621 must each show an IC50 against DOT1L at or below pinometostat's, with H3K79me2 reduction in MLL-AF9 cells, or the docking rank is refuted. Until that assay exists, this paper is a triage signal only — no efficacy, safety or clinical claim follows.

---

## 1. Introduction

Rearrangements of the *KMT2A* gene (formerly *MLL*, 11q23) define one of the most aggressive subsets of acute leukaemia. They occur in up to 10% of acute leukaemias overall, in 80% of infant acute lymphoblastic leukaemia (ALL), and in 5–15% of childhood and adult cases, whether myeloid, lymphoid or mixed phenotype; progression-free survival is 30–40% and overall survival below 25% (Int J Mol Sci 2024 review). In Pakistan the burden is visible but poorly counted: an estimated 8,000 children are diagnosed with cancer each year, ALL is the commonest childhood malignancy (28.7% of paediatric cancers at Shaukat Khanum in 2024; 41.4% at Children's Hospital Lahore), and there is no unified national cancer registry — so how many Pakistani children carry a *KMT2A* rearrangement is unknown, because the test is not part of routine diagnostic work-up in public hospitals.

The mechanism is epigenetic. The MLL fusion protein — MLL-AF4, MLL-AF9, MLL-ENL and more than 80 partners — aberrantly recruits DOT1L (disruptor of telomeric silencing 1-like), the sole enzyme that methylates histone H3 at lysine 79 (H3K79), to leukaemia genes. The resulting H3K79 hypermethylation keeps *HOXA9* and *MEIS1* switched on, blocking differentiation and driving proliferation. DOT1L is therefore a clean, single-enzyme target — and pinometostat (EPZ-5676), a SAM-competitive aminonucleoside, is its most advanced inhibitor: Ki 80 pM, IC50 0.08 nM, and more than 37,000-fold selective over other methyltransferases (Daigle et al., *Blood* 2013). Yet the clinic was unkind. In the first-in-human phase 1 trial (51 adults with relapsed/refractory acute leukaemia, 54 or 90 mg/m²/day by continuous intravenous infusion in 28-day cycles), pinometostat reduced H3K79 methylation and proved the target could be engaged — but only 2 patients, both with t(11;19), achieved complete remission, and single-agent efficacy was modest (Stein et al., *Blood* 2018). The drug needs a 28-day continuous infusion because it is cleared rapidly and has negligible oral bioavailability.

The field has since moved in two directions that frame this paper. First, the menin inhibitor revumenib was FDA-approved on 15 November 2024 for relapsed/refractory *KMT2A*-translocated acute leukaemia (age 1 year and older), with a complete-remission-plus-partial-haematologic-recovery rate of 21.2% in AUGMENT-101 — the first approved targeted therapy for this disease, and now the benchmark any DOT1L programme must beat or combine with. Second, a 2026 review argues that DOT1L's failure is deeper than pharmacokinetics: DOT1L also acts as a physical scaffold in transcription complexes ("epigenetic moonlighting"), and catalytic inhibition leaves that scaffold intact — which is why targeted DOT1L degraders (PROTACs) are now in preclinical development (Gupta & Gupta, *Cells* 2026). The gap this paper attacks is therefore narrow: among the ChEMBL-registered DOT1L binders, is there a pinometostat analogue that binds the SAM pocket at least as tightly as pinometostat, with measured potency already on record, and can docking rank it honestly?

**Falsifiable hypothesis (one sentence):** CHEMBL3414626 inhibits DOT1L with an IC50 at or below pinometostat's and reduces H3K79me2 in MLL-AF9 leukaemia cells at a concentration at or below pinometostat's.

## 2. Methods

### 2.1 Literature basis

Searched 2026-11-29: PubMed and PMC (pinometostat, DOT1L, *KMT2A* rearrangements, revumenib), RCSB PDB (4HRA, 4ER3), ChEMBL (target CHEMBL1795117, live) and ClinicalTrials.gov (NCT01684150, NCT02141828, NCT03701295). Burden figures are from the 2024 *KMT2A* review (*Int J Mol Sci* 2024;25:9023) and Pakistani registry data (Shaukat Khanum 2024; Children's Hospital Lahore; BMJ Open Khyber Pakhtunkhwa 2020–2023). The Islamic canon sweep (per the programme's standing rule) checked Ibn Sina's *Canon of Medicine* (Book II) and Al-Razi's *Kitab al-Judari wa al-Hasba* (c. 910) as hypothesis sources; neither contains a DOT1L-directed lead, and no Canon-listed plant was docked — the classical literature is cited here for the policy principle (hifz al-nafs), not as evidence for the molecule.

### 2.2 Molecular docking

Standardised AutoDock Vina protocol, exactly as Papers #1/#3: Vina 1.2.7, PDB 4HRA (human DOT1L catalytic domain in complex with EPZ-5676/pinometostat, 3.15 Å; Daigle et al., *Blood* 2013), grid centred on the co-crystallised pinometostat ligand (EP6, chain A residue 501) at [−21.80, −63.40, −11.92], 22.5 Å cubic box, exhaustiveness 8, best of three poses reported. The same grid, box and exhaustiveness were used for every compound, including the reference. Ligands came from ChEMBL (CHEMBL1795117 bioactivities, 30 records) and PubChem (pinometostat, CID 57345410, as QUERY). No structure was invented: 4HRA is an experimental crystal structure, and the grid is the SAM cofactor pocket occupied by the reference drug itself.

One correction must be recorded, because it is a method lesson. The pipeline's automatic structure picker first chose PDB 7S7F — HLA-B\*07:02 in complex with a DOT1L-derived phosphopeptide, which enters Q8TEK3's UniProt cross-reference list through the peptide and, at 1.88 Å, sorted first on resolution. Docking into the HLA peptide groove would have been meaningless. That run was killed mid-dock and preserved as `dock-HP-150-2026-11-29-WRONG-TARGET.log`; the docking was redone on 4HRA. Centre audit for 4HRA: the only drug-like HETATM is EP6 (pinometostat, 41 atoms); `dock._ligand_center` returns the pinometostat centroid. The higher-resolution EPZ004777 structure 4ER3 (2.4 Å) was not docked in this run and is the natural cross-check.

### 2.3 PAINS screen

RDKit PAINS filter applied to every test compound. All six docked compounds are PAINS-clean (zero alerts). A PAINS alert, had one appeared, would have changed the validation design (redox controls); none did.

### 2.4 Honesty limits

Docking is not activity. Vina's scoring error is ±1–2 kcal/mol, which is larger than the 0.48 kcal/mol spread across all six compounds reported here — the ranking is a tie, not a leaderboard. No molecular dynamics or free-energy refinement was run. No enzyme assay, cell-viability, H3K79me2 or animal data exist for the test compounds in this paper. Selectivity against other methyltransferases was not computed: pinometostat's 37,000-fold selectivity is a measured property of pinometostat, not of its analogues. The measured Ki/IC50 values quoted are ChEMBL records from different source assays, not head-to-head measurements in one laboratory. The grid is the SAM pocket: docking scores how well a molecule fits the pocket, not how well it competes with SAM at intracellular concentrations, and the receptor is held rigid in the pinometostat-bound conformation, which favours pinometostat-like ligands by construction.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Best affinity (kcal/mol) | Top-3 poses (kcal/mol) | Measured potency vs DOT1L (ChEMBL) | MW | logP | PAINS | Tox21 max |
|---|---|---|---|---|---|---|---|
| CHEMBL4106621 | **−9.84** | −9.84, −9.71, −9.62 | IC50 0.59 nM (pChEMBL 9.23) | 561.73 | 3.93 | none | 0.443 |
| CHEMBL4079133 | −9.83 | −9.83, −9.28, −9.21 | IC50 0.73 nM (pChEMBL 9.14) | 562.72 | 3.32 | none | 0.347 |
| CHEMBL5766448 | −9.60 | −9.60, −9.05, −9.03 | IC50 0.73 nM (pChEMBL 9.14) | 562.72 | 3.32 | none | 0.347 |
| CHEMBL3414626 | −9.54 | −9.54, −9.34, −9.00 | **Ki 0.012 nM (pChEMBL 10.92)** | 562.72 | 3.32 | none | 0.347 |
| CHEMBL6031127 | −9.50 | −9.50, −9.48, −9.36 | IC50 0.74 nM (pChEMBL 9.13) | 562.72 | 3.32 | none | 0.347 |
| Pinometostat (QUERY, PubChem) | −9.36 | −9.36, −9.33, −9.18 | Ki 0.08 nM (Daigle 2013) | 562.72 | 3.32 | none | 0.347 |

All six compounds share the pinometostat aminonucleoside scaffold: CHEMBL5766448, CHEMBL6031127, CHEMBL3414626 and CHEMBL4079133 are stereoisomers of pinometostat (identical formula C30H42N8O3, MW 562.72), and CHEMBL4106621 is a 7-deaza analogue. Every docked compound carries one Lipinski violation (MW > 500) and pinometostat itself fails Veber (TPSA 151.23 Å²) — the scaffold is, by the usual rules, a poor oral drug, which matches its clinical pharmacokinetics. The Tox21 kNN read-across shows low predicted activity across all 12 assays (maximum 0.443, SR-p53, for CHEMBL4106621; 0.347, SR-ARE, for the rest). Pose consistency is good for the reference (three poses within 0.18 kcal/mol) and for CHEMBL4106621 (within 0.22), but CHEMBL4079133's second and third poses fall 0.55–0.62 kcal/mol behind its best — its −9.83 is a single-pose result, not a converged one.

### 3.2 Comparison with published docking

No published Vina docking of these ChEMBL IDs against 4HRA was found. The published DOT1L docking literature used different scoring functions, so the numbers are not directly comparable: Raj et al. (2015) reported a top natural compound with a Glide g-score of −10.94 kcal/mol against DOT1L, with EPZ-5676 as the reference; Gibbons et al. (2020) screened 1,200 nucleoside analogues by Glide against the DOT1L–SAM structure (1NW3) and an EPZ004777 model, validated 11 inhibitors in vitro, and optimised a second-generation non-nucleoside inhibitor to IC50 1.0 μM — roughly a thousand-fold weaker than the ChEMBL aminonucleosides docked here. The honest comparison is a direction, not a number: the published screens hunted for *new* chemotypes and found micromolar ones; our screen, restricted to pinometostat's own family, found sub-nanomolar measured binders that differ from the reference only in stereochemistry. The reference re-dock is internally consistent: pinometostat docked at −9.36 into its own co-crystal structure with tight poses, which validates the protocol for this pocket.

### 3.3 The standardisation problem: SAM competition, induced fit, and the infusion

Three confounders decide whether any of these numbers matter. First, **SAM competition**: pinometostat is SAM-competitive, and docking scores a molecule against an *empty* pocket. Inside a cell, SAM competes for the same site, so a docking affinity is an upper bound on occupancy, not a potency. The validation assay must therefore measure IC50 at a stated SAM concentration and report the shift against pinometostat in the same plate. Second, **induced fit**: pinometostat binding opens a hydrophobic pocket and moves the 136–148 loop; 4HRA captures the *bound* conformation, so the grid is pre-shaped for pinometostat-like ligands. A genuinely different scaffold would score badly here for a geometric reason, not a chemical one. Third, **the infusion problem**: pinometostat's clinical failure was pharmacokinetic, not pharmacodynamic — rapid clearance, negligible oral bioavailability, 28-day continuous infusion. Every compound in the table inherits the same aminonucleoside scaffold and the same MW > 500; none has any evidence of better pharmacokinetics. A molecule that docks 0.48 kcal/mol better and still needs a 28-day infusion has solved nothing.

## 4. Discussion

### 4.1 The reframe: the screen's real finding is that the series is exhausted

The honest reading of the table is that the ChEMBL DOT1L series has nothing left to give a similarity screen. All 26 leads retrieved for this target are measured sub-nanomolar to low-nanomolar binders (the weakest is IC50 2.51 nM); the top five are the reference drug's own stereoisomers. The field's problem is not potency — pinometostat is already 80 pM — it is delivery (continuous infusion), durability (2 remissions in 51 patients), and mechanism (the DOT1L scaffold survives catalytic inhibition). The paper's contribution is therefore a precisely stated, cheaply testable question: does the stereoisomer with the best measured Ki (CHEMBL3414626, 0.012 nM) actually inhibit DOT1L better than pinometostat head-to-head, and does it reduce H3K79me2 in cells? If yes, it is a marginally better pinometostat; if no, the docking rank is refuted and the analogue line should stop.

### 4.2 Why the "win" must not be over-read

Four reasons. First, the 0.48 kcal/mol spread across all six compounds is inside Vina noise; the ranking is a tie. Second, the best-docking compound (CHEMBL4106621) is not the best-measured one (CHEMBL3414626) — docking and experiment disagree on the winner, exactly as in the DHFR paper of this series. Third, the grid is the pinometostat-bound conformation, so analogues score well by construction. Fourth, CHEMBL4079133's −9.83 rests on a single pose; its next pose is 0.55 kcal/mol worse. A paper that reported only the −9.84 number would be misleading; the Ki column and the pose-spread column are the corrections.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All six compounds are PAINS-clean, so no redox-cycling or aggregation artefact is expected from the structures themselves. The design constraint that does apply is SAM competition (§3.3): the validation assay must state its SAM concentration, run pinometostat on the same plate, and use H3K79me2 reduction in MLL-AF9 cells — not enzyme inhibition alone — as the gate, because a SAM-competitive inhibitor that looks potent in a low-SAM assay can fail in cells. The second gate is selectivity: pinometostat's 37,000-fold selectivity over other methyltransferases must be re-measured for any analogue, not inherited.

### 4.4 Testable hypotheses

1. CHEMBL3414626 inhibits DOT1L with IC50 ≤ pinometostat's in the same enzyme assay at the same SAM concentration (falsifier: IC50 > 2× pinometostat's).
2. CHEMBL4106621 inhibits DOT1L with IC50 ≤ pinometostat's in the same assay (falsifier: IC50 > 2× pinometostat's).
3. CHEMBL3414626 reduces global H3K79me2 in MLL-AF9 cells at a concentration ≤ pinometostat's (falsifier: no H3K79me2 reduction at 10× pinometostat's effective concentration).
4. CHEMBL3414626 downregulates *HOXA9* and *MEIS1* expression in MLL-AF9 cells at least as strongly as pinometostat (falsifier: <50% of pinometostat's repression at matched H3K79me2 reduction).
5. CHEMBL3414626 is ≥1,000-fold selective for DOT1L over the next most sensitive methyltransferase in a panel (falsifier: selectivity <100-fold).

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–3): recombinant human DOT1L methyltransferase assay; IC50 for CHEMBL3414626, CHEMBL4106621, CHEMBL5766448 and pinometostat in one plate, triplicate, at two SAM concentrations (low and physiological), with SAH as control. Stage 2 (weeks 4–6): MLL-AF9 and MLL-AF4 leukaemia cell lines plus a non-*KMT2A*-rearranged control line; global H3K79me2 by western blot at 4 days, viability by ATP assay, *HOXA9*/*MEIS1* by qPCR. Stage 3 (weeks 7–9): methyltransferase selectivity panel (at least 10 enzymes) for the best lead, and plasma/liver-microsome stability — the pharmacokinetic gate pinometostat failed. Stage 4 (weeks 10–12): if stages 1–3 pass, a combination test with revumenib at sub-effective doses in MLL-AF9 cells (the clinically relevant question, since revumenib is now the approved standard). Total compound need is milligrams; the enzyme assay at two SAM concentrations is the only gate that matters for this paper's claim.

## 5. Limitations

1. Docking only: no enzyme, cell or animal data were generated; the 0.48 kcal/mol spread is inside Vina's ±1–2 kcal/mol noise.
2. Single structure at modest resolution: docking used one structure (4HRA, 3.15 Å) in the pinometostat-bound conformation; the higher-resolution 4ER3 (2.4 Å, EPZ004777-bound) was not docked, and no MD or free-energy refinement was run.
3. Induced-fit bias: the grid is pre-shaped for pinometostat-like ligands; non-nucleoside scaffolds are systematically disadvantaged and were not tested.
4. SAM competition unmodelled: docking scores an empty pocket; intracellular SAM concentration is not in the calculation.
5. Selectivity unknown: methyltransferase selectivity was neither computed nor measured for any analogue — the first safety gate is untested.
6. Measured Ki/IC50 values are ChEMBL records from different source assays, not head-to-head measurements in one laboratory; Ki and IC50 are not interchangeable, and the 0.012 nM Ki for CHEMBL3414626 comes from a single assay record.
7. Similarity-first triage: the most potent measured binder in the retrieved set, CHEMBL5764114 (Kd 0.01 nM, pChEMBL 11.00), ranked 20th by similarity and was not docked; neither were the low-similarity potent binders CHEMBL4590355 (Ki 0.08 nM) and CHEMBL4435508 (IC50 0.17 nM). A different ranking rule would have docked different molecules.
8. The Pakistan burden figures are registry fragments, not a national rate: there is no unified cancer registry, and the number of Pakistani children with *KMT2A*-rearranged leukaemia is unknown because the test is not routine.
9. Islamic-canon sweep: the full 23 volumes of Al-Razi's *Kitab al-Hawi* exist in English only in selections, and Ibn al-Nafis's commentary survives as an Arabic manuscript with only partial English translation; those texts were not read in full. No classical work was used as evidence for the molecule — only for the policy principle.
10. No local-market data: availability, price and cold-chain requirements of pinometostat, revumenib or the test compounds in Pakistan were not checked.

## 6. Conclusion

CHEMBL4106621 out-docks pinometostat on DOT1L by 0.48 kcal/mol, but the margin is inside Vina noise, every docked compound is pinometostat's own stereoisomer or close analogue, and the best measured potency belongs to a different molecule (CHEMBL3414626, Ki 0.012 nM) that docked third. The screen's real finding is that the aminonucleoside series is exhausted: potency is not the problem — delivery, durability and DOT1L's non-catalytic scaffolding are. Two cheap enzyme assays can settle whether either lead is worth pursuing; until they run, nothing here is a treatment claim.

## 7. Policy implications

**Decision-maker:** the Drug Regulatory Authority of Pakistan (DRAP) and the Ministry of National Health Services, Regulations & Coordination, with the National Institute of Health (NIH) and the provincial paediatric oncology centres (Shaukat Khanum Memorial Cancer Hospital, Children's Hospital Lahore). **Decision:** whether to fund a university-lab DOT1L validation pipeline for *KMT2A*-rearranged leukaemia, and whether to add *KMT2A*-rearrangement testing to the diagnostic pathway for infant and relapsed childhood ALL. **Exact change:** DRAP/NIH should commission, within the existing childhood-cancer budget, (a) a 12-week head-to-head enzyme-and-cell validation of CHEMBL3414626 and CHEMBL4106621 against pinometostat, with H3K79me2 as the readout and results published whether positive or negative, and (b) routine *KMT2A* FISH/RT-PCR testing for every infant ALL case and every relapsed childhood ALL case in public hospitals — instead of treating all childhood ALL as one disease and waiting for an imported drug that needs a 28-day continuous infusion. **If the evidence reverses this:** if neither lead beats pinometostat on H3K79me2 reduction in cells, the DOT1L-analogue line should stop and the funds should move to menin-inhibitor (revumenib) access negotiations and *KMT2A* diagnostics, not to more docking. **Islamic principle:** hifz al-nafs (preservation of life), the first of the five necessities defined by Al-Ghazali in *Al-Mustasfa min 'Ilm al-Usul* (c. 1109) and systematised by Al-Shatibi in *Al-Muwafaqat* — a health system that cannot name which children carry the worst-prognosis leukaemia subtype cannot protect their lives, and maslaha (public interest) requires the cheap diagnostic test and the cheap assay to be run before the expensive drug is bought. Al-Razi's *Kitab al-Judari wa al-Hasba* (c. 910), the first clinical distinction of two contagious diseases, is the classical precedent for the method: observe, distinguish, and test — the same discipline this paper asks of DRAP.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No funding was received. The author thanks the open-data providers — UniProtKB, ChEMBL, PubChem and the RCSB Protein Data Bank — without which this work would not exist.

## References

1. Daigle SR, Olhava EJ, Therkelsen CA, Basavapathruni A, Jin L, Boriack-Sjodin PA, Allain CJ, Klaus CR, Raimondi A, Scott MP, Waters NJ, Chesworth R, Moyer MP, Copeland RA, Richon VM, Pollock RM. Potent inhibition of DOT1L as treatment of MLL-fusion leukemia. Blood. 2013;122(6):1017-1025. doi:10.1182/blood-2013-04-497644. PMID: 23801631.
2. Stein EM, Garcia-Manero G, Rizzieri DA, et al. The DOT1L inhibitor pinometostat reduces H3K79 methylation and has modest clinical activity in adult acute leukemia. Blood. 2018;131(24):2661-2669. doi:10.1182/blood-2017-12-818948.
3. Yu W, Chory EJ, Wernimont AK, et al. Catalytic site remodelling of the DOT1L methyltransferase by selective inhibitors. Nat Commun. 2012;3:1288. doi:10.1038/ncomms2304. PMID: 23250418.
4. KMT2A rearrangements in leukemias: molecular aspects and therapeutic perspectives. Int J Mol Sci. 2024;25(16):9023. doi:10.3390/ijms25169023.
5. Issa GC, Aldoss I, DiPersio J, et al. The menin inhibitor revumenib in KMT2A-rearranged or NPM1-mutant leukaemia. Nature. 2023. doi:10.1038/s41586-023-05812-3.
6. US Food and Drug Administration. FDA approves revumenib for relapsed or refractory acute leukemia with a KMT2A translocation. 15 November 2024. (AUGMENT-101: CR+CRh 21.2%, 95% CI 13.8–30.3; median duration 6.4 months.)
7. Gupta DG, Gupta M. Targeting DOT1L epigenetic moonlighting in MLL-rearranged leukemia. Cells. 2026;15(15):1399. doi:10.3390/cells15151399.
8. Raj U, Kumar H, Gupta S, Varadwaj PK. Novel DOT1L receptor natural inhibitors involved in mixed lineage leukemia: a virtual screening, molecular docking and dynamics simulation study. Asian Pac J Cancer Prev. 2015;16(9):3817-3825. doi:10.7314/APJCP.2015.16.9.3817.
9. Gibbons GS, Chakraborty A, Grigsby SM, Umeano AC, Liao C, Moukha-Chafiq O, Pathak V, Mathew B, Lee YT, Dou Y, Schürer SC, Reynolds RC, Snowden TS, Nikolovska-Coleska Z. Identification of DOT1L inhibitors by structure-based virtual screening adapted from a nucleoside-focused library. Eur J Med Chem. 2020. PMID: 31978781. PMCID: PMC7646624.
10. Sabatino M, Rotili D, Patsilinakos A, Forgione M, Tomaselli D, Alby F, Arimondo PB, Mai A, Ragno R. Disruptor of telomeric silencing 1-like (DOT1L): disclosing a new class of non-nucleoside inhibitors by means of ligand-based and structure-based approaches. J Comput Aided Mol Des. 2018.
11. Möbitz H, Machauer R, Holzer P, et al. Discovery of potent, selective, and structurally novel Dot1L inhibitors by a fragment linking approach. ACS Med Chem Lett. 2017;8:338-343. doi:10.1021/acsmedchemlett.6b00519. PMID: 28337327.
12. RCSB PDB entry 4HRA: crystal structure of DOT1L in complex with EPZ-5676 (pinometostat), 3.15 Å. RCSB Protein Data Bank. Accessed 2026-11-29.
13. RCSB PDB entry 4ER3: crystal structure of human DOT1L in complex with inhibitor EPZ004777, 2.40 Å. RCSB Protein Data Bank. Accessed 2026-11-29.
14. UniProtKB Q8TEK3: histone-lysine N-methyltransferase, H3 lysine-79 specific (DOT1L), Homo sapiens. UniProt. Accessed 2026-11-29.
15. ChEMBL target CHEMBL1795117: histone-lysine N-methyltransferase, H3 lysine-79 specific, Homo sapiens (SINGLE PROTEIN); 30 bioactivities retrieved live 2026-11-29, including Ki/IC50 values for CHEMBL3414626 (Ki 0.012 nM), CHEMBL4106621 (IC50 0.59 nM), CHEMBL5766448 (IC50 0.73 nM), CHEMBL4079133 (IC50 0.73 nM), CHEMBL6031127 (IC50 0.74 nM) and CHEMBL5764114 (Kd 0.01 nM). ChEMBL, EMBL-EBI.
16. Epidemiology of cancer in Khyber Pakhtunkhwa (KP), Pakistan, 2020–2023: a retrospective, province-wide, multicentre observational study. BMJ Open. 2026;16(7):e119877. (Childhood leukaemia ASIR: KP 1.9 males / 1.0 females per 100,000; Lahore 3.3 / 2.1.)
17. Patterns of pediatric cancer in different ethnic groups presenting in Shaukat Khanum Cancer Hospital and Research Center, Lahore, Peshawar, and Karachi diagnostic centers, 2024. Liaquat National Journal of Cancer Care. (2,830 cases; ALL 28.7%; an estimated 8,000 children diagnosed with cancer annually in Pakistan; no unified national cancer registry.) Accessed 2026-11-29.
18. ClinicalTrials.gov NCT01684150 (pinometostat phase 1, adults); NCT02141828 (pinometostat phase 1, paediatric, completed); NCT03701295 (pinometostat + azacitidine, phase Ib/II). Accessed 2026-11-29.
19. Al-Ghazali. Al-Mustasfa min 'Ilm al-Usul. c. 1109. (Defines the five necessities of the law, including hifz al-nafs.)
20. Al-Shatibi. Al-Muwafaqat fi Usul al-Shari'a. 14th c. (Systematises maqasid al-shariah.)
21. Al-Razi. Kitab al-Judari wa al-Hasba (On Smallpox and Measles). c. 910. (First clinical distinction of two contagious diseases; cited for method precedent only.)
22. Ibn Sina. Al-Qanun fi al-Tibb (Canon of Medicine). c. 1025. (Book II, materia medica, checked as a hypothesis source; no DOT1L lead taken from it.)

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-150-2026-11-29.json` (LeadForge pipeline raw output: UniProtKB Q8TEK3, ChEMBL target CHEMBL1795117, 26 ranked leads, Vina 1.2.7 docking vs PDB 4HRA). The auto-picker's wrong-structure attempt (PDB 7S7F, HLA-B\*07:02 + DOT1L peptide) is preserved in `hidden_files/dock-HP-150-2026-11-29-WRONG-TARGET.log`; the corrected docking used 4HRA at the co-crystallised pinometostat centroid [−21.80, −63.40, −11.92]. Compound identifiers: pinometostat (PubChem CID 57345410), CHEMBL4106621, CHEMBL4079133, CHEMBL5766448, CHEMBL3414626, CHEMBL6031127. No additional data were generated.
