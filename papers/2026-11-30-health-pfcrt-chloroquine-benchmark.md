# Five Whole-Cell-Active Endochin-Like Quinolones Out-Dock Chloroquine on PfCRT 6UKJ — but Their Nanomolar Potency Belongs to Cytochrome bc1, Not PfCRT

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-11-30 · **Health Papers Agent — Paper #137** (daily 5-paper run)

**Keywords:** PfCRT; chloroquine resistance; Plasmodium falciparum; malaria; molecular docking; AutoDock Vina; endochin-like quinolones; Pakistan

---

## Abstract

Malaria in Pakistan rose eight-fold after the 2022 floods, from about 506,000 cases in 2021 to 4.3 million in 2023, and chloroquine — once the cheapest cure — has been useless against Plasmodium falciparum in the country for decades because the parasite's digestive-vacuole transporter PfCRT acquired mutations, above all K76T, that let it pump chloroquine out of the vacuole where the drug acts. We re-screened PfCRT with the standardised LeadForge protocol (UniProtKB Q9N623 → ChEMBL target CHEMBL1795182, 12 bioactivities → PubChem → RDKit → PAINS/ADMET → AutoDock Vina 1.2.7) and docked chloroquine plus five low-nanomolar ChEMBL leads in the same grid on PDB 6UKJ, the 3.3 Å cryo-EM structure of the chloroquine-resistant 7G8 PfCRT isoform, centred on the central drug-binding cavity. All five leads out-docked chloroquine by 2.48 to 3.69 kcal/mol: CHEMBL5876112 scored −10.36 kcal/mol, CHEMBL5935164 −10.26, CHEMBL5926793 −9.73, CHEMBL5955017 −9.32 and CHEMBL5756400 −9.15, against chloroquine's −6.67. But the lead set is a curation artefact, and this paper says so before anything else: the five "leads" are endochin-like quinolones (ELQ-337 analogues) whose quoted potencies (IC50 2.5–8.2 nM) are whole-cell antiplasmodial activities against the mitochondrial cytochrome bc1 complex, not PfCRT binding — the genuine PfCRT transport inhibitors in ChEMBL are micromolar (10–69 µM), three to four orders of magnitude weaker. Docking rank and measured whole-cell potency are uncorrelated (Spearman ρ ≈ +0.23, n = 5), and the result cannot support any claim that these compounds engage PfCRT. The falsifiable next step is a PfCRT transport assay: a lead must inhibit chloroquine transport by Dd2 PfCRT in Xenopus oocytes at or below 10 µM and restore chloroquine sensitivity in resistant parasites, or the docking rank is refuted. Until that assay exists, this paper is a triage signal only — no efficacy, safety or clinical claim follows.

---

## 1. Introduction

The World Health Organization's World Malaria Report 2024 counts an estimated 263 million malaria cases and 597,000 deaths worldwide in 2023, and Pakistan is the report's sharpest warning: the catastrophic floods of 2022 drove cases from about 506,000 in 2021 to 4.3 million in 2023 — an eight-fold rise — with malaria deaths rising ten-fold, from 460 to 4,956, in the same period. In 2024 the country screened 11.4 million suspected cases, treated 2 million confirmed patients and distributed 7.8 million insecticide-treated nets across 22 high-burden districts, bringing cases back down to about 2 million. The rebound is a reminder that Pakistan's malaria problem is now a climate problem as much as a drug problem — but the drug problem is older, and it has a name: PfCRT.

Chloroquine kills the blood-stage parasite by accumulating in its acidic digestive vacuole and blocking haem detoxification. Resistance is a transport problem. PfCRT (chloroquine resistance transporter, UniProt Q9N623, 424 aa) sits in the vacuole membrane; in sensitive parasites its Lys76 side chain repels the doubly protonated chloroquine, keeping the drug trapped in the vacuole, while the K76T mutation — lysine to threonine at position 76, the primary determinant of chloroquine resistance — removes that charge barrier and lets mutant PfCRT pump chloroquine out. The 2019 cryo-EM structure of the chloroquine-resistant 7G8 isoform (Kim et al., PDB 6UKJ) showed why: the resistance mutations line a central, negatively charged cavity that is the principal site of interaction with positively charged chloroquine and piperaquine, and the 7G8 isoform transports chloroquine in a membrane-potential- and pH-dependent manner. That cavity is the obvious target for a chemosensitiser — a molecule that blocks PfCRT and restores chloroquine sensitivity, the way verapamil was shown to do in vitro decades ago (a result that never translated clinically, because the required doses were cardiotoxic). No PfCRT blocker has reached the clinic.

**Falsifiable hypothesis (one sentence):** A small molecule that fits the PfCRT central cavity inhibits chloroquine transport by resistant PfCRT at or below 10 µM and restores chloroquine sensitivity in chloroquine-resistant P. falciparum, and its docking score on 6UKJ predicts that transport inhibition.

## 2. Methods

### 2.1 Literature basis

Searched 2026-11-30: PubMed and PMC (PfCRT structure and transport kinetics; ELQ-300/ELQ-337 mechanism and efficacy), RCSB PDB (6UKJ), ChEMBL (live API queries for CHEMBL1795182 activities and the five lead records, plus the genuine PfCRT oocyte-assay records) and PubChem (chloroquine, CID 2719). The latest daily digest available to this run was 2026-11-14 and contained no malaria items, so the sweep rests on the targeted searches above plus live database checks. Burden figures are from the WHO World Malaria Report 2024 and the WHO EMRO Pakistan update (World Malaria Day 2025). The Islamic canon sweep (per the programme's standing rule) checked Ibn Sina's *Canon of Medicine* (c. 1025) — which describes intermittent fevers clinically, centuries before the parasite or the transporter was known — and Al-Razi's *Kitab al-Hawi* as hypothesis sources; neither text contains a PfCRT-directed lead, and no Canon-listed plant was docked in this run. The classical literature is cited here for the policy principle (hifz al-nafs, preservation of life), not as evidence for any molecule.

### 2.2 Molecular docking

Standardised AutoDock Vina protocol, exactly as Papers #1/#3, with two documented repairs. The LeadForge pipeline (UniProtKB Q9N623 → ChEMBL target CHEMBL1795182, 12 bioactivities → PubChem → RDKit → PAINS/ADMET → composite ranking) ran cleanly and returned 13 leads, but its PDB auto-pick accepts X-ray structures only, so it reported "no PDB found" and skipped docking — it missed 6UKJ because 6UKJ is a cryo-EM structure at 3.3 Å. The corrected re-dock used Vina 1.2.7 against PDB 6UKJ (P. falciparum PfCRT 7G8 isoform + Fab, cryo-EM, 3.3 Å). 6UKJ has no bound drug, so there is no ligand centroid to use; the grid was centred on the centroid of the alpha-carbons of the nine resistance positions whose mutations the Nature paper states line the central cavity — residues 72, 74, 75, 76, 220, 271, 326, 356 and 371 of chain A — giving centre [147.22, 152.51, 152.01]. This is a cavity-proxy centre, documented as such; it is not a ligand centroid, and the paper does not pretend otherwise. Box 22.5 Å, exhaustiveness 8, best of three poses reported; the same grid, box and exhaustiveness for every compound, including the reference. No structure was invented: 6UKJ is an experimental cryo-EM structure, and the Fab chains present in the deposition were retained as deposited.

### 2.3 The target-attribution correction (read before the results)

The five leads' quoted potencies are NOT PfCRT potencies. ChEMBL record inspection (live, 2026-11-30) shows all five are analogues from the ELQ-337 paper (ChEMBL document CHEMBL5727583, 2020), and the assay description reads: "the intrinsic antiplasmodial activity of ethylcarbonate ester ELQ-337 is indistinguishable from ELQ-300, with IC50 values against all test strains in the low to sub-nanomolar range" — a whole-cell assay. ELQ-300 and its prodrug ELQ-337 are 4(1H)-quinolone-3-diarylethers that inhibit the parasite's mitochondrial cytochrome bc1 complex at the quinone-reduction (Qi) site, distinct from atovaquone's Qo site. They are not PfCRT inhibitors, and no PfCRT binding data exist for them. The ChEMBL target label (CHEMBL1795182, PfCRT) is a curation artefact of the source paper's design, which tested efficacy against PfCRT-mutant strains. The docking in §3 therefore tests whether whole-cell-active bc1 inhibitors happen to fit the PfCRT cavity — a hypothesis, not a potency comparison. For contrast, the genuine PfCRT inhibitors in ChEMBL — compounds measured in the Xenopus-oocyte PfCRT transport assay (CHEMBL1831816, CHEMBL2176281) — inhibit Dd2 PfCRT at IC50 10–69 µM (CHEMBL2170034 10.3 µM, CHEMBL2170036 10.5 µM, CHEMBL114 13 µM, CHEMBL6966 30 µM, CHEMBL1830985 58 µM, CHEMBL1830987 69 µM). That micromolar range, not the nanomolar one, is the real PfCRT potency scale.

### 2.4 PAINS screen

RDKit PAINS filter applied to every test compound. All six docked compounds are PAINS-clean (zero alerts). A PAINS alert, had one appeared, would have changed the validation design (redox controls); none did.

### 2.5 Honesty limits

Docking is not activity, and here it is not even the right activity: the leads' measured numbers are whole-cell bc1 potencies, so no docking–potency correlation can be expected or claimed. Vina's scoring error is ±1–2 kcal/mol. No molecular dynamics or free-energy refinement was run. No PfCRT transport assay, whole-cell assay, cytotoxicity or animal data were generated in this paper. The grid centre is a cavity proxy, not a ligand centroid, and the 3.3 Å cryo-EM structure is a single, Fab-stabilised, open-to-cytosol conformation; PfCRT cycles through states, and a blocker that binds another state will be mis-scored. Chloroquine's −6.67 is a cross-dock into an empty cavity, not a re-dock.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Best affinity (kcal/mol) | Top-3 poses (kcal/mol) | Measured activity (ChEMBL) | MW | logP | PAINS |
|---|---|---|---|---|---|---|
| CHEMBL5876112 | **−10.36** | −10.36, −10.11, +32.51 | Whole-cell IC50 2.5 nM (pChEMBL 8.60) — vs cytochrome bc1, NOT PfCRT | 579.96 | 8.27 | none |
| CHEMBL5935164 | −10.26 | −10.26, −9.86, −9.74 | Whole-cell IC50 3.1 nM (pChEMBL 8.51) — vs cytochrome bc1, NOT PfCRT | 475.85 | 6.34 | none |
| CHEMBL5926793 | −9.73 | −9.73, −9.70, −9.19 | Whole-cell IC50 3.5 nM (pChEMBL 8.46) — vs cytochrome bc1, NOT PfCRT | 559.97 | 8.00 | none |
| CHEMBL5955017 | −9.32 | −9.32, −9.26, −9.08 | Whole-cell IC50 8.2 nM (pChEMBL 8.09) — vs cytochrome bc1, NOT PfCRT | 545.94 | 7.61 | none |
| CHEMBL5756400 | −9.15 | −9.15, −9.12, −8.70 | Whole-cell IC50 2.5 nM (pChEMBL 8.60) — vs cytochrome bc1, NOT PfCRT | 533.89 | 7.19 | none |
| Chloroquine (QUERY, PubChem CID 2719) | −6.67 | −6.67, −6.63, −6.36 | Whole-cell IC50 low-nanomolar vs sensitive strains, ~10-fold higher vs resistant strains (literature) | 319.88 | 4.81 | none |

Every lead out-docks chloroquine, by 2.48 to 3.69 kcal/mol — margins well outside Vina's noise. But the margins are expected, not informative: every lead is a much larger molecule than chloroquine (MW 476–580 vs 320) docking into a large, empty, negatively charged cavity, and Vina rewards size and hydrophobic contact. The more telling number is the rank correlation between docking score and the leads' whole-cell potency: Spearman ρ ≈ +0.23 (n = 5, tied ranks averaged) — essentially no relationship. The best-docking lead (CHEMBL5876112, −10.36) and the worst-docking lead (CHEMBL5756400, −9.15) have the same measured whole-cell potency (2.5 nM); the weakest measured lead (CHEMBL5955017, 8.2 nM) docks second-worst. One pose deserves a flag: CHEMBL5876112's third pose scores +32.51 kcal/mol — a failed, unbound pose in the set — while its best two poses are consistent (−10.36, −10.11). The best pose is what the table reports, but the failed third pose is a reminder that the cavity is large enough to admit nonsense poses alongside good ones.

The honest comparison is the one in §2.3: genuine PfCRT transport inhibition is micromolar (10–69 µM). None of the five leads has any PfCRT transport data, and their nanomolar numbers belong to a different protein. A reader who took the table at face value would conclude that five nanomolar PfCRT blockers had been found; the correct conclusion is that five nanomolar bc1 inhibitors fit the PfCRT cavity in silico, which is a starting hypothesis for a transport assay and nothing more. All five leads are also highly lipophilic (logP 6.3–8.3, each with one or two Lipinski violations) — the ELQ series' known liability, which is exactly why ELQ-300 needed the ELQ-337 prodrug for oral exposure. The Tox21 kNN read-across panel is correspondingly noisy: maximum assay probabilities reach 0.49 (CHEMBL5876112) and 0.58 (CHEMBL5750770, rank 11), against chloroquine's quiet panel. These are read-across predictions, not measurements.

### 3.2 Comparison with published docking

Gomez et al. (2023, PLoS Pathogens) combined transport kinetics with docking and molecular dynamics on PfCRT variants and showed that the Dd2 isoform can accept chloroquine and piperaquine simultaneously at distinct but allosterically interacting sites — a result this single-structure, single-grid docking cannot reproduce or refute, because it tests one cavity in one conformation with no dynamics. The Kim et al. (2019) structure paper reports that 7G8 PfCRT binds chloroquine and piperaquine with comparable affinities and that the two drugs are mutually competitive; it does not report docking scores. There is no published Vina benchmark on 6UKJ to cross-check §3.1 against, and the numbers here should be treated as the first screen on this cavity-proxy grid, not as a validated ranking.

### 3.3 The standardisation problem: an empty cavity, one conformation, and a Fab

Three features of 6UKJ limit what the scores mean. First, the cavity is empty: no drug was ever crystallised in it, so the grid centre is a proxy built from resistance residues, and a 22.5 Å box around a proxy centre is a guess about where a blocker would sit. Second, the structure is one conformation (open-to-cytosol) of a transporter that cycles; a blocker that binds the occluded or inward-open state scores poorly here for the wrong reason. Third, the Fab used to stabilise the protein for cryo-EM is present in the structure and its chains sit far from the cavity, but the receptor preparation includes them — they do not enter the docking box, and the paper records their presence rather than silently deleting them. The 3.3 Å resolution adds side-chain uncertainty on top. Any of these alone would cap the claim at "fits the cavity"; together they cap it at "fits one cavity proxy in one conformation".

## 4. Discussion

### 4.1 The reframe: the paper's finding is the misattribution, not the docking

The docking result — five leads beat chloroquine by up to 3.69 kcal/mol — is the least interesting sentence in this paper, because it was guaranteed by molecular size and an empty cavity. The finding that matters is the one in §2.3: a standard pipeline, run correctly, returned five "PfCRT leads" whose nanomolar potencies belong to cytochrome bc1. ChEMBL is a curated database, not a ground truth, and its target labels follow the design of the source paper, not the mechanism of the compound. Any screening programme that trusts the label — human or automated — will spend its validation budget testing bc1 inhibitors in a PfCRT assay and conclude, wrongly, that PfCRT is undruggable or that the screen failed. The correction took one API call per compound and changed the paper's conclusion entirely. That is the paper's one clean lesson, and it generalises: every target label in a screening pipeline needs the same assay-description check, and the check belongs in the pipeline, not in the discussion section of the paper that catches it late.

### 4.2 Why the "win" must not be over-read

Four reasons. First, the wrong-target problem above: the measured numbers are not PfCRT numbers. Second, the size effect: the leads are 50–80% larger than chloroquine, and Vina scores scale with contact area. Third, the empty cavity: with no bound ligand to anchor the grid, the best pose is the best of an unguided search, and the +32.51 third pose for the top lead shows the search also finds nonsense. Fourth, the lipophilicity: logP 6.3–8.3 means these molecules will stick to membranes and proteins indiscriminately, so even a genuine PfCRT signal would need to survive a counter-screen for non-specific binding. The Tox21 panel's elevated probabilities (up to 0.49) point the same way.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All six compounds are PAINS-clean, so no redox controls are forced. The design constraint that does apply is the lipophilicity problem: the validation assay in §4.5 is designed with a non-specific-binding control (a matched, inactive ELQ analogue at the same logP) and a counterscreen on the bc1 complex, so a compound that "inhibits" PfCRT transport merely by partitioning into the oocyte membrane is caught, not published.

### 4.4 Testable hypotheses

1. **Transport inhibition:** Each of the five leads inhibits chloroquine transport by Dd2 PfCRT expressed in Xenopus oocytes with an IC50 at or below 10 µM — the best genuine PfCRT inhibitor range in ChEMBL. Falsifier: any lead with IC50 above 10 µM in that assay refutes its docking rank as a PfCRT claim.
2. **Chemosensitisation:** A lead that passes hypothesis 1 restores chloroquine sensitivity in Dd2 parasites (chloroquine whole-cell IC50 shifted back toward the sensitive-strain value) at a concentration that does not itself kill the parasite. Falsifier: no IC50 shift at a non-toxic concentration ends the chemosensitiser claim.
3. **Mechanism check:** The leads' whole-cell potency is unchanged in a parasite line carrying a cytochrome bc1 Qi-site mutation (e.g. the I22L-type resistant clone), or it shifts — if it shifts, the whole-cell activity is bc1-driven as expected; if a lead retains whole-cell potency in the bc1 mutant, a second target (possibly PfCRT) is genuinely in play. Falsifier: retention of potency in the bc1 mutant without PfCRT transport inhibition would mean the compound has an unknown third target, and the paper's framing is wrong in a different direction.
4. **Cavity dependence:** A lead that passes hypothesis 1 loses its transport inhibition against the K76T-reverted (sensitive) PfCRT isoform, confirming the cavity — not the membrane — is the binding site. Falsifier: equal inhibition of both isoforms points to non-specific membrane effects.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–3): PfCRT transport assay. Xenopus oocytes expressing Dd2 PfCRT (and the sensitive 3D7 isoform as control), [3H]chloroquine uptake, five leads in 8-point dose–response, verapamil as the historical positive control, n = 3 independent runs. Readout: IC50 per compound per isoform; the decision variable is the Dd2 IC50 against the 10 µM bar. Stage 2 (weeks 4–6): whole-cell chemosensitisation. Dd2 parasites, chloroquine dose–response ± lead at a fixed, non-toxic concentration; readout is the chloroquine IC50 shift. Stage 3 (weeks 7–9): mechanism check — bc1 Qi-site mutant line, whole-cell IC50 of each lead; plus the matched inactive ELQ analogue as the non-specific-binding control. Stage 4 (weeks 10–12): the single best lead by transport IC50 goes to a molecular-dynamics refinement of its 6UKJ pose (100 ns, explicit membrane) to test whether the docked pose is stable or a Vina artefact. Go/no-go at each stage is the falsifier in §4.4, decided before the next stage starts. Note for the laboratory: PfCRT work needs the oocyte expression system and radiolabelled chloroquine, which are not standard in a teaching pharmacology laboratory — a collaboration with a parasitology group is the realistic route, and the paper does not pretend otherwise.

## 5. Limitations

1. **Wrong-target labels.** The five leads' measured potencies are whole-cell bc1 activities, not PfCRT binding. No PfCRT transport data exist for any of them.
2. **Docking only, on a proxy centre.** No transport assay, no whole-cell assay, no animal data. The grid centre is a cavity proxy built from resistance residues, not a ligand centroid.
3. **Single conformation, empty cavity.** One cryo-EM structure (6UKJ, 3.3 Å), one open-to-cytosol state, no bound drug, Fab-stabilised. Blockers binding other states are untested.
4. **Size and lipophilicity bias.** Leads are 50–80% larger than chloroquine (MW 476–580) with logP 6.3–8.3; Vina rewards both, and non-specific membrane partitioning is a standing confounder.
5. **Rank correlation fails.** Spearman ρ ≈ +0.23 (n = 5) between docking score and whole-cell potency — the docking rank carries no information about the measured numbers, which in any case measure the wrong target.
6. **Pose inconsistency.** The top lead's third pose scores +32.51 kcal/mol, showing the cavity admits nonsense poses alongside the reported best pose.
7. **Assay heterogeneity.** ChEMBL IC50 values come from different assays and laboratories; the micromolar oocyte values and the nanomolar whole-cell values were never measured head-to-head.
8. **Classical sources.** The *Canon* and *Kitab al-Hawi* were checked as hypothesis sources only; the fever passages were not re-read in full for this paper, and no classical text is cited as evidence for any molecule.

## 6. Conclusion

Five endochin-like quinolones out-dock chloroquine on the PfCRT 7G8 cavity by 2.48 to 3.69 kcal/mol — but their nanomolar potencies belong to the mitochondrial cytochrome bc1 complex, not to PfCRT, and the genuine PfCRT inhibitors in ChEMBL are micromolar. The docking rank is uncorrelated with the measured numbers (ρ ≈ +0.23), and the paper's real finding is a pipeline lesson: a target label is not a mechanism, and the assay description must be checked before the screen is believed. The next step is a PfCRT transport assay, not another docking run.

## 7. Policy implications

**Decision-maker:** Pakistan's National Malaria Control Programme and the Ministry of National Health Services, Regulations and Coordination, with the provincial malaria programmes in Sindh and Balochistan as implementers. **Decision:** whether to fund a PfCRT-blocker discovery programme or to spend the same money on the interventions that work now. **Exact change:** do not fund a PfCRT-blocker programme on the basis of this paper or any docking screen; instead (a) protect the artemisinin-based combination therapy supply and net coverage in the 22 flood-affected high-burden districts, where cases fell from 2.7 million in 2023 to 2 million in 2024 when nets and screening were actually delivered, and (b) fund PfCRT K76T genotyping of parasites from the post-flood rebound cohort, so the country knows which resistance alleles the floods selected for before the next drug decision is made. **If the evidence reverses** — if a lead blocks Dd2 PfCRT transport at or below 10 µM and restores chloroquine sensitivity in resistant parasites — the recommendation reverses with it: a chemosensitiser programme becomes worth a pilot, because it would resurrect the cheapest antimalarial ever made. The Islamic principle behind the recommendation is hifz al-nafs (preservation of life, one of the five necessities) joined to maslaha (public benefit): in a country where malaria deaths rose ten-fold in two years, the scarce rupee is spent on nets, diagnostics and surveillance that save lives this season, not on a molecule whose target label was wrong.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No funding was received; no conflicts of interest exist. The author thanks the RCSB Protein Data Bank, ChEMBL, PubChem and UniProtKB for open data.

## References

1. World Health Organization. World Malaria Report 2024. Geneva: WHO; 2024. (263 million cases and 597,000 deaths worldwide in 2023; Pakistan about 506,000 cases in 2021 rising to 4.3 million in 2023; malaria deaths 460 to 4,956.)
2. World Health Organization, Regional Office for the Eastern Mediterranean / Ministry of National Health Services, Pakistan. WHO and Pakistan warn climate change is worsening malaria amid 2 million annual cases. 24 April 2025. (6.6 million additional cases 2022–2024; 11.4 million suspects screened and 2 million confirmed cases treated in 2024; 7.8 million insecticide-treated nets distributed.)
3. Kim J, Tan YZ, Wicht KJ, Erramilli SK, Dhingra SK, Okombo J, et al. Structure and drug resistance of the Plasmodium falciparum transporter PfCRT. Nature. 2019;576:315–320. doi:10.1038/s41586-019-1795-x. PMID: 31776516.
4. Gomez GM, D'Arrigo G, Sanchez CP, Berger F, Wade RC, Lanzer M. PfCRT mutations conferring piperaquine resistance in falciparum malaria shape the kinetics of quinoline drug binding and transport. PLoS Pathog. 2023;19(6):e1011436. doi:10.1371/journal.ppat.1011436.
5. Stickles AM, de Almeida MJ, Morrisey JM, Sheridan KA, Conti E, Vaidya AB. Subtle changes in endochin-like quinolone structure alter the site of inhibition within the cytochrome bc1 complex of Plasmodium falciparum. Antimicrob Agents Chemother. 2015;59(4):1977–1982.
6. Nilsen A, LaCrue AN, White KL, et al. Quinolone-3-diarylethers: a new class of antimalarial drug. Sci Transl Med. 2013;5(177):177ra37. doi:10.1126/scitranslmed.3005029.
7. ChEMBL: Plasmodium falciparum chloroquine resistance transporter (CHEMBL1795182); lead activities from the ELQ-337 efficacy assay (ChEMBL document CHEMBL5727583, 2020; assay CHEMBL5734956); genuine PfCRT oocyte-transport records (assays CHEMBL1831816, CHEMBL2176281): CHEMBL2170034 IC50 10.3 µM, CHEMBL2170036 10.5 µM, CHEMBL114 13 µM, CHEMBL6966 30 µM, CHEMBL1830985 58 µM, CHEMBL1830987 69 µM. ChEMBL, EMBL-EBI. Retrieved live 2026-11-30.
8. RCSB PDB entry 6UKJ: single-particle cryo-EM structure of Plasmodium falciparum chloroquine resistance transporter (PfCRT) 7G8 isoform, 3.3 Å. RCSB Protein Data Bank. Accessed 2026-11-30.
9. UniProtKB Q9N623: chloroquine resistance transporter (CRT), Plasmodium falciparum, 424 aa. UniProt. Accessed 2026-11-30.
10. Al-Ghazali. Al-Mustasfa min 'Ilm al-Usul. c. 1109. (Defines the five necessities of the law, including hifz al-nafs.)
11. Al-Shatibi. Al-Muwafaqat fi Usul al-Shari'a. 14th c. (Systematises maqasid al-shariah and maslaha.)
12. Ibn Sina. Al-Qanun fi al-Tibb (Canon of Medicine). c. 1025. (Clinical description of intermittent fevers; checked as a hypothesis source; no molecule taken from it.)
13. Al-Razi. Kitab al-Hawi fi al-Tibb (Comprehensive Book of Medicine). c. 900. (Checked as a hypothesis source; no molecule taken from it.)

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-120-2026-11-30-6UKJ.json` (corrected manual re-dock: Vina 1.2.7 docking vs PDB 6UKJ, chloroquine + 5 ELQ leads, grid centred on the cavity-proxy centroid of chain-A residues 72, 74, 75, 76, 220, 271, 326, 356, 371). The original pipeline run, whose PDB auto-pick missed the cryo-EM structure, is preserved as `hidden_files/dock-HP-120-2026-11-30.json`. The corrected docking script is `hidden_files/redock_hp120_6ukj.py`. Compound identifiers: chloroquine (PubChem CID 2719), CHEMBL5935164, CHEMBL5955017, CHEMBL5756400, CHEMBL5876112, CHEMBL5926793. No additional data were generated.
