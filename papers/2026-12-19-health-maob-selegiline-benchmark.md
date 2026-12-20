# The Approved Drug Scores Last: Selegiline (−7.29 kcal/mol) Trails Safinamide (−9.59) and Three ChEMBL Leads (−10.29 to −10.38) at Human MAO-B (1S3E) Because Standard Docking Cannot Model Its Covalent FAD Adduct

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-19 · **Health Papers Agent — Paper #217** (daily 5-paper run)

**Keywords:** MAO-B; selegiline; safinamide; rasagiline; covalent inhibition; Parkinson disease; molecular docking; Pakistan

---

## Abstract

Selegiline is an approved Parkinson disease drug whose potency comes from chemistry that standard docking does not contain: it is a propargyl mechanism-based inhibitor that forms a covalent adduct with the N5 atom of the MAO-B flavin (FAD) cofactor, permanently inactivating the enzyme. We asked what a standard automated docking pipeline reports for such a drug when it is ranked against reversible inhibitors. The pipeline correctly identified human MAO-B (UniProt P27338, ChEMBL CHEMBL2039), retrieved 31 bioactivities, and auto-picked PDB 1S3E, human MAO-B at 1.60 Å with a propargyl inhibitor covalently linked to FAD N5; audit confirmed the grid centre is that co-crystal ligand's centroid, not FAD. Under one Vina protocol, selegiline scored −7.29 kcal/mol, rasagiline −7.70, the co-crystal ligand re-docked at −7.71, reversible safinamide −9.59, and three ChEMBL leads −10.29 to −10.38 kcal/mol. Retaining the FAD cofactor that receptor preparation strips improved every score by 0.07–0.67 kcal/mol and changed no ranking. The 2.30 kcal/mol gap to safinamide is therefore not evidence that safinamide is the stronger MAO-B inhibitor in patients; it mostly counts molecular size and noncovalent contacts, while selegiline's inactivation rate (kinact/KI) is absent from the model, as is any bond to FAD. Docking can triage reversible MAO-B binders; it cannot rank irreversible ones against them. The claim would be refuted if time-dependent enzyme assays showed selegiline's kinact/KI ranking matching this docking order against safinamide's equilibrium Ki under matched conditions, or if a validated covalent-docking protocol including FAD bond formation still placed selegiline last by more than 2 kcal/mol.

---

## 1. Introduction

Parkinson disease (PD) affected 11.77 million people worldwide in 2021 in the Global Burden of Disease 2021 analysis, with an age-standardised prevalence of 138.63 per 100,000 [1]. WHO reported over 8.5 million people living with PD in 2019, prevalence having doubled in 25 years [2]. Pakistan's number is not known with anything like that precision: a 2024 systematic review found only seven Pakistani studies totalling 1,016 documented cases and no population-based prevalence study [3]. Pakistan is planning PD care without a denominator.

Monoamine oxidase B (MAO-B) breaks down dopamine in the brain. Three MAO-B inhibitors are used in PD: selegiline, rasagiline and safinamide [4]. They are not three versions of the same pharmacology. Selegiline and rasagiline are propargylamines: the enzyme oxidises the propargyl group, hydride transfer to the FAD N5 atom is the rate-limiting step, and the product forms a covalent flavin adduct that permanently inactivates that enzyme molecule; activity returns only as new enzyme is synthesised [5]. Safinamide is different in kind: a reversible, competitive, noncovalent inhibitor that also modulates glutamate release [4, 6]. A reversible inhibitor's potency is an equilibrium constant. An irreversible inhibitor's potency is a rate: kinact/KI, the inactivation rate divided by the concentration giving half-maximal inactivation rate, and any single-time-point IC50 for such a drug depends on how long the assay ran [7].

Automated docking pipelines, including the one used across this series, score only noncovalent fit. When the reference drug is selegiline, the pipeline therefore compares a number that excludes selegiline's main mechanism against numbers that include most of safinamide's. This paper runs that comparison deliberately, audits it, and quantifies how misleading the resulting ranking is.

**Falsifiable hypothesis:** under one standard Vina protocol at human MAO-B, selegiline will score at least 2 kcal/mol worse than reversible safinamide and worse than larger ChEMBL leads, despite all three named drugs being approved MAO-B inhibitors, because the score contains no covalent term. **Causal identification: association only** — docking scores are a computational association with one static structure, not a causal claim about dopamine levels, motor benefit or disease progression, and the comparison is confounded by molecular size, by the FAD cofactor's presence or absence in the receptor model, and by stereochemistry in the deposited SMILES.

## 2. Methods

### 2.1 Literature basis

Sources were checked on 2026-12-19 against PubMed and RCSB records: GBD 2021 PD burden [1], the WHO PD technical brief [2], the Pakistan systematic review [3], the comparative pharmacology of the three MAO-B inhibitors [4], the QM/MM mechanism of selegiline and rasagiline inactivation [5], the 1S3E structure publication [8], the safinamide co-crystal structure [6], and covalent-inhibitor kinetics [7]. The workspace daily digest ends at 2026-11-14, so no current digest was available; stated, not filled. The Islamic canon sweep found no classical work on monoamine oxidases; §7 uses the *maqasid* framework only, source and limit named in §5. Every reference was verified by PMID, DOI or PDB entry on the day of writing.

### 2.2 Molecular docking — the pipeline run and its audit

The pipeline was first run with the exact target string "Amine oxidase [flavin-containing] B (MAOB)" and returned no UniProt hit; that failed run is preserved in the raw file. Re-run as "Monoamine oxidase B", it identified human MAO-B (UniProt P27338, gene MAOB, 520 residues — not MAO-A), matched ChEMBL CHEMBL2039, retrieved 31 bioactivities, verified selegiline in PubChem (CID 26757), ranked 26 compounds, and docked the top leads plus the query into auto-picked PDB 1S3E (1.60 Å) [8]. Docking used AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand, best reported — the series protocol.

Audit, from the PDB file itself: 1S3E is human MAO-B in complex with (3R)-3-(prop-2-ynylamino)indan-5-ol (RHP, a hydroxy analogue of rasagiline's scaffold). The file's LINK records show two covalent bonds per chain: Cys397 SG to FAD C8M (1.63 Å, the permanent thioether tether of the cofactor) and FAD N5 to RHP C13 (1.29 Å, the propargyl inhibitor adduct). The grid centre (52.67, 154.56, 26.27) is exactly the centroid of RHP chain A (14 atoms), recomputed for this paper; FAD is on the centre picker's exclusion list and its centroid is elsewhere. Target, species, structure and centre are correct.

Two audit warnings. First, receptor preparation keeps ATOM records only, so both RHP and the covalently tethered FAD are stripped: ligands dock into a pocket missing its flavin wall, and the atom selegiline bonds to does not exist in the model. Section 2.3 quantifies that. Second, the query SMILES from PubChem is achiral, and the top ChEMBL "lead" (CHEMBL972) is selegiline itself with defined stereochemistry — the pipeline docked the reference drug twice under two names. Its recorded ChEMBL activity, IC50 0.017 nM, is not a credible equilibrium value; for a time-dependent irreversible inhibitor such numbers are assay-duration artefacts or unit errors, and no claim here rests on the recorded activities of any lead (all sub-nanomolar as deposited, none re-verified).

### 2.3 Molecular docking — comparator and FAD-retained runs

Three named comparators with PubChem-verified SMILES were docked at the same centre under the identical protocol, fixed before scores were seen: safinamide (CID 131682, reversible, approved), rasagiline (CID 3052776, irreversible, approved) and the co-crystal ligand itself (CID 5289289, re-dock control). PubChem deposits all three without defined stereochemistry; stated, not corrected silently.

A correction run then rebuilt the receptor as chain A plus the FAD A600 HETATM group (same RDKit Gasteiger charges and simplified atom types; NaN Gasteiger charges on FAD phosphorus set to zero) and re-docked selegiline, rasagiline, safinamide and the four pipeline compounds at the same centre, box and exhaustiveness. This still does not model covalent bond formation — Vina has no such term — it only measures how much of each score was an artefact of the missing flavin. The correction receptor is single-chain while the pipeline receptor contains both chains; the grid sits in chain A, so chain B should not affect poses, but the difference is recorded.

### 2.4 PAINS screen

RDKit PAINS filters (A, B and C) returned no alerts for selegiline, rasagiline, safinamide, the co-crystal ligand, or the three ChEMBL leads. CHEMBL4861804's computed logP of 4.54 is noted as a developability flag in its own right, separate from PAINS.

### 2.5 Honesty limits

Docking is not binding, binding is not inactivation, and inactivation in a cuvette is not motor benefit in a patient. Vina noise is ±1–2 kcal/mol. One structure was used, in the conformation induced by a covalent propargyl adduct. No enzyme, cellular or animal experiment was run. Above all: for selegiline and rasagiline the decisive quantity, kinact/KI, is not in the model at all.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Role | MW | Standard score (kcal/mol) | FAD-retained score | PAINS |
|---|---|---|---|---|---|
| CHEMBL3121793 | ChEMBL lead (recorded IC50 0.588 nM, unverified) | 328 | −10.38 | −10.87 | none |
| CHEMBL4861804 | ChEMBL lead (recorded IC50 0.35 nM, unverified) | 321 | −10.36 | −10.65 | none |
| CHEMBL1642678 | ChEMBL lead (recorded Ki 0.28 nM, unverified) | 279 | −10.29 | −10.96 | none |
| Safinamide | reversible MAO-B inhibitor, approved | 302 | −9.59 | −9.89 | none |
| RHP (co-crystal ligand) | propargyl inhibitor, re-docked | 187 | −7.71 | not run | none |
| Rasagiline | irreversible MAO-B inhibitor, approved | 171 | −7.70 | −7.96 | none |
| Selegiline (query, achiral SMILES) | irreversible MAO-B inhibitor, approved, reference | 187 | −7.29 | −7.36 | none |
| CHEMBL972 | selegiline again, defined stereochemistry | 187 | −7.02 | −7.20 | none |

All values: PDB 1S3E (human MAO-B, 1.60 Å), centre (52.67, 154.56, 26.27), Vina 1.2.7, box 22.5 Å, exhaustiveness 8, best of three poses. Raw data files are named in Data availability.

### 3.2 The ranking is a size ranking wearing a potency costume

The hypothesis holds. Selegiline scores last among the named drugs, 2.30 kcal/mol behind safinamide and about 3.0–3.1 kcal/mol behind the three leads — gaps larger than Vina's ±1–2 kcal/mol noise, so they are real score differences. They are not potency differences. The three propargyl compounds cluster tightly (−7.02 to −7.71) and they are the three smallest molecules in the table (MW 171–187); safinamide (302) and the leads (279–328) score better in almost exact size order. Vina rewards buried hydrophobic contact; a small covalent warhead that does its work by reacting with FAD N5 buries little surface and reacts in a way the scoring function cannot see. The co-crystal ligand makes the point from inside the crystal: RHP is observed covalently bound in this pocket at 1.60 Å [8], yet re-docking it noncovalently returns −7.71, indistinguishable from rasagiline and barely ahead of selegiline. Even the same drug docked twice — selegiline achiral versus CHEMBL972 — differs by 0.27 kcal/mol, a reminder that the second decimal place is decoration.

Retaining FAD improved every score (selegiline −7.29 to −7.36; rasagiline −7.70 to −7.96; safinamide −9.59 to −9.89; leads by 0.29–0.67) because the flavin adds contacts rather than clashing, and it changed no ranking. So the missing-cofactor artefact is worth a few tenths of a kcal/mol here; the missing covalent term is worth the whole comparison. A screen that reported this table as "three leads beat selegiline by 3 kcal/mol" would be reporting molecular weight.

### 3.3 Comparison with published work

Published mechanism work quantifies exactly what the score omits. QM/MM empirical valence bond simulations put the activation free energy for the rate-limiting hydride transfer at 24.5 kcal/mol for selegiline versus 27.6 for rasagiline, a 3.1 kcal/mol difference matching the 1.7 kcal/mol higher reactivity inferred from measured kinact values [5]. In other words, the experimentally decisive energy difference between the two irreversible drugs is larger than their entire docking-score separation here (0.41 kcal/mol) and opposite in emphasis: selegiline is the more reactive inactivator while docking ranks it last. For safinamide, the co-crystal structure (PDB 2V5Z, 1.60 Å) shows noncovalent binding across both the entrance and substrate cavities with Ki 0.45 µM against human MAO-B in that study's assay [6] — an equilibrium number that cannot be placed on the same axis as a kinact/KI. No published Vina table for this exact set at 1S3E was found in the sweep, so no numerical cross-check is claimed.

## 4. Discussion

### 4.1 The reframe: the reference drug is the control that exposes the method

In most papers in this series, the reference drug anchors the ranking. Here it indicts it. Selegiline, rasagiline and safinamide are all approved, all used in PD [4]; a method that ranks two of them at the bottom, below unvalidated ChEMBL entries with implausible recorded activities, is not measuring what a clinician or a chemist means by a better MAO-B inhibitor. The correct use of this pipeline at MAO-B is narrower: triage reversible, noncovalent candidates for pocket fit (safinamide-like chemotypes), and treat any propargyl compound's score as a geometry check only — can the warhead reach FAD N5 — never as potency.

### 4.2 Why the "win" must not be over-read

CHEMBL3121793 at −10.38 kcal/mol is not a better drug than selegiline in any actionable sense. Its recorded activity is unverified, its size explains its score, and nothing is known here about its MAO-A selectivity — the property that decides whether an MAO inhibitor is usable, since losing selectivity brings tyramine and serotonergic risks. Docking is triage, not proof; against a covalent reference drug, it is not even triage until the mechanism is declared.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

No PAINS alerts were returned, but MAO-B assays have their own artefact class: time-dependent inhibition masquerading as potency, and fluorescence interference in common kynuramine-based readouts. Any validation below therefore separates equilibrium binding from inactivation kinetics and includes a washout arm, because reversibility is the variable this whole paper turns on.

### 4.4 Testable hypotheses

1. In a recombinant human MAO-B assay with pre-incubation time courses, selegiline and rasagiline will show time-dependent IC50 shifts and measurable kinact/KI, while safinamide's IC50 will be time-invariant and its inhibition will reverse on washout or jump dilution. Measurement: kinact/KI for the propargyl drugs, Ki for safinamide, same enzyme preparation.
2. The three ChEMBL leads will not reproduce their recorded sub-nanomolar activities; measured MAO-B IC50 values will be at least 10-fold weaker, and at least one will show poor MAO-A selectivity. Measurement: independent IC50 against both isoforms.
3. Docking scores from §3.1 will correlate with molecular weight across the eight compounds more strongly than with any measured potency quantity. Measurement: Spearman correlation of score versus MW and versus kinact/KI or Ki from hypothesis 1.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Weeks 1–3: establish recombinant human MAO-A and MAO-B activity assays (kynuramine or benzylamine substrate, fluorescence-interference controls), validate with selegiline, rasagiline and safinamide. Weeks 4–7: pre-incubation time courses for the eight compounds in §3.1; fit kinact/KI where time-dependence appears, Ki where it does not; washout/jump-dilution for reversibility. Weeks 8–10: MAO-A counter-screen for selectivity; repeat the leads from fresh stock to exclude degradation artefacts. Weeks 11–12: analysis against hypotheses 1–3, including nulls, publishing the score-versus-kinetics correlation with its confidence interval. The expected result, stated in advance, is that docking order predicts size, not inactivation.

## 5. Limitations

1. Docking only. No enzyme, cellular or animal data were generated; kinact/KI was not measured or modelled.
2. The standard receptor lacks the FAD cofactor; the correction retains FAD but is single-chain and still contains no covalent term, no bond formation, and no hydride-transfer chemistry.
3. One structure (1S3E), in a covalent-adduct conformation; no MAO-A structure docked, so selectivity — the clinically decisive property — is untested.
4. Achiral SMILES for selegiline (query), rasagiline and safinamide as deposited in PubChem; stereochemistry affects poses at the 0.27 kcal/mol level shown by the duplicate selegiline entry.
5. Recorded ChEMBL lead activities (0.017–0.588 nM) are implausible as equilibrium values and unverified; flagged, not used.
6. Literature limits: workspace digest ends 2026-11-14; later coverage is targeted checks only. Pakistan PD burden rests on seven studies and 1,016 cases [3]; no population prevalence exists to cite. The Islamic canon sweep found no classical work relevant to monoamine oxidases; the *maqasid* passage in §7 was read in translated excerpt in an earlier paper in this series, not a full critical edition, named here.
7. No Pakistan-specific data on MAO-B inhibitor availability or pricing were collected; §7 recommends measurement before procurement, not a purchase.

## 6. Conclusion

At human MAO-B (1S3E), standard docking ranked approved selegiline (−7.29 kcal/mol) and rasagiline (−7.70) below reversible safinamide (−9.59) and three larger ChEMBL leads (−10.29 to −10.38), and retaining the stripped FAD cofactor changed no ranking. The gap measures size and noncovalent contacts; selegiline's covalent FAD adduct and inactivation rate are absent from the model. The next experiment is a time-dependent MAO-A/B kinetics panel reporting kinact/KI and Ki separately, not a larger screen.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and provincial health departments.** Decision: PD medicine priorities. **Exact change: before adding newer agents such as safinamide to formularies, fund a population-based PD prevalence estimate and an availability audit of levodopa/carbidopa and generic selegiline and rasagiline, because Pakistan currently plans PD care from seven studies totalling 1,016 documented cases with no population denominator [3], against 11.77 million people affected worldwide in 2021 [1].** Reversal condition: if the audit shows reliable generic supply and a measured burden that justifies it, add safinamide for levodopa-treated patients with motor fluctuations under specialist supervision. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: reporting standards for docking against covalent targets. **Exact change: require every docking manuscript to declare whether the reference drug and each lead act covalently, whether cofactors such as FAD were retained in the receptor, and to forbid potency ranking of irreversible against reversible inhibitors from noncovalent scores — a table where the approved drug scores last must be explained by mechanism, not celebrated as a lead.** The Islamic principles behind both recommendations are *hifz al-nafs* (preservation of life) and *hifz al-mal* (preservation of property) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). Monoamine oxidase biology has no classical precedent and none is claimed; the principle governs the spending and reporting decisions, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No human contributors, no funding, and no laboratory work are claimed.

## References

1. Luo Y, Qiao L, Li M, Wen X, Zhang W, Li X. Global, regional, national epidemiology and trends of Parkinson's disease from 1990 to 2021: findings from the Global Burden of Disease Study 2021. Front Aging Neurosci. 2025;16:1498756. doi:10.3389/fnagi.2024.1498756. PMID: 39868382. (11.77 million people with PD in 2021; age-standardised prevalence 138.63/100,000.)
2. World Health Organization. Launch of WHO's Parkinson disease technical brief. 14 June 2022. (Over 8.5 million people living with PD in 2019; prevalence doubled in 25 years.)
3. Jamali YA, Rahu HN, Kumar A, Khuhro AB, Shaikh AS, Soomro S. Prevalence of Parkinson's disease in Pakistan — a systematic review. Pak BioMed J. 2024;7(1):60–65. doi:10.54393/pbmj.v7i01.1027. (Seven studies, 1,016 documented cases; no population-based prevalence.)
4. Alborghetti M, Nicoletti F. Different generations of type-B monoamine oxidase inhibitors in Parkinson's disease: from bench to bedside. Curr Neuropharmacol. 2019;17(9):861–873. doi:10.2174/1570159X16666180830100754. PMID: 30160213. (Selegiline and rasagiline irreversible; safinamide reversible with glutamate-release modulation.)
5. Tandarić T, Prah A, Stare J, Mavri J, Vianello R. Hydride abstraction as the rate-limiting step of the irreversible inhibition of monoamine oxidase B by rasagiline and selegiline: a computational empirical valence bond study. Int J Mol Sci. 2020;21(17):6151. doi:10.3390/ijms21176151. PMID: 32858935. (Activation free energies 24.5 vs 27.6 kcal/mol; covalent FAD N5 adduct.)
6. Binda C, Wang J, Pisani L, Caccia C, Carotti A, Salvati P, Edmondson DE, Mattevi A. Structures of human monoamine oxidase B complexes with selective noncovalent inhibitors: safinamide and coumarin analogs. J Med Chem. 2007;50(23):5848–5852. doi:10.1021/jm070677y. PMID: 17915852. (Safinamide Ki 0.45 µM for MAO-B; PDB 2V5Z, 1.60 Å; noncovalent binding across both cavities.)
7. Strelow JM. A perspective on the kinetics of covalent and irreversible inhibition. SLAS Discov. 2017;22(1):3–20. doi:10.1177/1087057116671509. PMID: 27703080. (Irreversible potency is kinact/KI; single-time-point IC50 is assay-duration dependent.)
8. Binda C, Li M, Herzig Y, Sterling J, Edmondson DE, Mattevi A. Crystal structures of monoamine oxidase B in complex with four inhibitors of the N-propargylaminoindan class. J Med Chem. 2004;47:1767–1773. doi:10.1021/jm031087c. PMID: 15027868. (Source publication for PDB 1S3E, human MAO-B + RHP at 1.60 Å; LINK records read from the PDB file: Cys397–FAD 1.63 Å, FAD N5–RHP C13 1.29 Å.)
9. UniProt Consortium. P27338 · amine oxidase [flavin-containing] B (MAOB), Homo sapiens. Accessed 2026-12-19 via the pipeline run. (Target identity; 520 residues.)

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-217-2026-12-19.json` (first pipeline run with the exact target string, no UniProt hit), `hidden_files/dock-HP-217-pipeline-monoamine-oxidase-b.json` (successful pipeline run, log `hidden_files/dock-HP-217-2026-12-19.log`), `hidden_files/dock-HP-217-2026-12-19-comparators.json` (safinamide, rasagiline, co-crystal ligand) and `hidden_files/dock-HP-217-2026-12-19-fad-retained.json` (FAD-retained correction, script `health-papers-agent/dock_hp217_correction.py`); no additional data were generated. Target: human MAO-B, UniProt P27338, ChEMBL CHEMBL2039. Structure: PDB 1S3E (1.60 Å, RHP A601 centre 52.67, 154.56, 26.27). Compounds: selegiline PubChem CID 26757 and ChEMBL CHEMBL972; rasagiline CID 3052776; safinamide CID 131682; RHP CID 5289289; ChEMBL leads CHEMBL3121793, CHEMBL4861804, CHEMBL1642678. Docking protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand.
