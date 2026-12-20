# Docking Cannot Rescue a Failed Target: Verubecestat (−9.89), Lanabecestat (−10.31), Elenbecestat (−9.45) and Atabecestat (−8.81 kcal/mol) All Fit BACE1 (7MYI), and Every One of Them Failed in Patients

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-19 · **Health Papers Agent — Paper #216** (daily 5-paper run)

**Keywords:** BACE1; beta-secretase; verubecestat; lanabecestat; Alzheimer's disease; molecular docking; benchmark; Pakistan

---

## Abstract

No beta-secretase 1 (BACE1) inhibitor is approved for Alzheimer's disease, so this benchmark compares failed investigational compounds, not a reference drug. Verubecestat is the comparator because its record is the clearest cautionary tale in the class: in the Phase 2/3 EPOCH trial it reduced cerebrospinal fluid amyloid-beta by about 63–81% yet did not slow cognitive or functional decline, and in prodromal disease the 40 mg dose was significantly worse than placebo on the primary outcome. We asked whether a standard automated docking pipeline produces scores that mean anything against that record. The pipeline correctly identified human BACE1 (UniProt P56817, ChEMBL CHEMBL4822), retrieved 54 bioactivities, and auto-picked PDB 7MYI, human BACE1 protease domain with compound #6 (ZQS) at 1.25 Å; audit confirmed the grid centre is the centroid of the co-crystallised ZQS in chain A, not a glycerol cryoprotectant. Under one Vina protocol verubecestat scored −9.89 kcal/mol, four ChEMBL leads −8.23 to −10.11, and three named failed comparators lanabecestat −10.31, elenbecestat −9.45 and atabecestat −8.81 kcal/mol. The best score in the table belongs to a drug discontinued for futility, and the full 2.08 kcal/mol spread is inside or near Vina's ±1–2 kcal/mol noise. Docking confirms these amidine chemotypes fit the catalytic cleft; it says nothing about clinical benefit, which randomised trials have already answered in the negative. The claim would be refuted if a prospective, blinded BACE1 programme showed that docking rank predicted clinical cognitive benefit, or if a BACE1 inhibitor with scores in this range produced a replicated slowing of decline in a randomised trial without cognitive worsening.

---

## 1. Introduction

Dementia is a large and growing burden. The Global Burden of Disease 2019 analysis estimated 57.4 million people living with dementia worldwide in 2019, projected to rise to 152.8 million in 2050, with age-standardised prevalence essentially stable and growth driven by population ageing [1]. In Pakistan, a 2023 perspective estimated roughly 150,000–200,000 people living with dementia and described limited specialist services and no governmental policy offering specialised dementia healthcare at that time [2]. Those are estimates without a complete national registry, stated as estimates, not counts.

BACE1, beta-site amyloid precursor protein cleaving enzyme 1, is an aspartyl protease that cleaves amyloid precursor protein (APP) at the N-terminus of the amyloid-beta (Aβ) sequence, between residues 671 and 672 of APP, releasing soluble APPβ and leaving a cell-associated C-terminal fragment that gamma-secretase then processes to Aβ. That first cut is rate-limiting for Aβ production, which made BACE1 one of the most pursued Alzheimer's targets for two decades. The catalytic machinery is the classic aspartyl protease dyad: two aspartates, Asp93 and Asp289 in UniProt P56817 numbering (Asp32 and Asp228 in the mature-enzyme numbering used in most crystal structures), facing each other across a wide substrate cleft under a flexible flap.

The clinical record is now unambiguous, and this paper does not soften it. **Verubecestat failed.** In EPOCH, a randomised, double-blind, placebo-controlled 78-week Phase 2/3 trial in 1,958 patients with mild-to-moderate Alzheimer's disease (NCT01739348), verubecestat 12 mg and 40 mg did not reduce cognitive decline (ADAS-cog change 7.9 and 8.0 versus 7.7 on placebo) or functional decline, the trial was terminated early for futility, and rash, falls and injuries, sleep disturbance, suicidal ideation, weight loss and hair-colour change were more common on verubecestat [3]. Target engagement was not the problem: cerebrospinal fluid Aβ fell by roughly 63–81%. In prodromal Alzheimer's disease (APECS, NCT01953601), verubecestat again did not improve clinical ratings, and the 40 mg group was significantly worse than placebo on the primary CDR-SB outcome (change 2.02 versus 1.58, P = 0.01), with faster progression to dementia [4]. **Lanabecestat failed:** AMARANTH (n = 2,218, early Alzheimer's) and DAYBREAK-ALZ (n = 1,722, mild Alzheimer's dementia) were both terminated early after futility analysis, with no slowing of cognitive or functional decline at 20 mg or 50 mg [5]. **Atabecestat failed with harm signals:** in the truncated EARLY Phase 2b/3 trial in preclinical Alzheimer's disease, dosing was stopped in May 2018 owing to hepatic-related adverse events, and 25 mg produced dose-related cognitive worsening versus placebo, reversible after stopping [6]. **Elenbecestat was discontinued** in September 2019 when its Phase 3 MISSION AD1 and AD2 studies in early Alzheimer's disease were stopped on a Data Safety Monitoring Board recommendation of an unfavourable risk-benefit ratio [7]. No BACE1 inhibitor is approved anywhere. BACE1 inhibition at the exposures tested is a cautionary tale, not a validated route to treatment.

Docking papers at this target keep appearing; a benchmark placing scores next to the trial record is more useful than another "potent hit" at −10 kcal/mol. What does a standard pipeline score for compounds whose human outcomes are already known?

**Falsifiable hypothesis:** at BACE1, Vina will score verubecestat and the other failed clinical inhibitors in a tight, strongly negative band indistinguishable from ChEMBL leads, showing that score magnitude carries no information about clinical benefit. **Causal identification: association only** — docking scores are a computational association with one static protease-domain structure, not a causal claim about Aβ lowering in brain, cognition, or safety, and the comparison is confounded by BACE2 co-inhibition, by non-APP BACE1 substrates, by brain exposure, and by ligand size and basicity.

## 2. Methods

### 2.1 Literature basis

Sources were checked on 2026-12-19 against PubMed and publisher or sponsor records: GBD 2019 dementia forecasting [1], dementia care in Pakistan [2], the EPOCH verubecestat trial [3], the prodromal verubecestat trial [4], the lanabecestat AMARANTH and DAYBREAK-ALZ trials [5], the atabecestat EARLY trial [6], the elenbecestat MISSION AD discontinuation announcement [7], and the 7MYI structure publication [8]. The workspace daily digest ends at 2026-11-14, so no current digest was available; stated, not filled. The Islamic canon sweep found no classical work on secretases or amyloid; §7 uses the *maqasid* framework only, source and limit named in §5. Every reference was verified by PMID, DOI or sponsor record on the day of writing.

### 2.2 Molecular docking — the pipeline run and its audit

The pipeline was run as `run_docking.py --target "Beta-secretase 1 (BACE1)" --ref "verubecestat"`. It identified human BACE1 (UniProt P56817, 501 amino acids), matched ChEMBL CHEMBL4822, retrieved 54 bioactivities, verified verubecestat in PubChem (CID 51352361), ranked 26 compounds, and docked the top leads plus the query into auto-picked PDB 7MYI (1.25 Å), human BACE1 in complex with compound #6 [8]. Docking used AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand, best reported — the series protocol.

Audit: 7MYI is genuinely the human BACE1 protease domain (chains A and B, EC 3.4.23.46, gene BACE1, UniProt P56817 in the PDB header), not a homologue or a different secretase. The grid centre (21.16, 55.41, 87.42) is exactly the centroid of the co-crystallised inhibitor ZQS in chain A (residue 401, 26 atoms), recomputed from the PDB file for this paper. The only other non-water HETATM groups are glycerol molecules in chain B, a cryoprotectant, correctly excluded by the centre picker; a centre on glycerol would have been the classic failure mode and it did not happen. The ZQS ligand sits at the catalytic dyad: its closest atoms are 2.76 Å from Asp32 and 2.82 Å from Asp228 (mature numbering; Asp93/Asp289 in UniProt numbering), as expected for an amidine BACE inhibitor engaging both catalytic aspartates. Target, domain, structure and centre are all correct. Two audit warnings remain. First, the recorded ChEMBL activities attached to the leads are extreme (IC50 0.011–0.25 nM, Ki 0.13 nM; pChEMBL 9.60–10.96); values at or below 10 picomolar for a protease IC50 approach assay detection limits and were not re-verified for assay format, substrate concentration or units, so no claim rests on them. Second, receptor preparation keeps ATOM records only, for both chains A and B, stripping waters and the co-crystal ligand; the catalytic water and the flap dynamics of the real enzyme are absent, and protonation of the Asp dyad at endosomal pH is not modelled.

### 2.3 Molecular docking — comparator run

Three named comparators with PubChem-verified SMILES were docked at the same centre under the identical protocol: lanabecestat (CID 67979346), atabecestat (CID 68254185) and elenbecestat (CID 57827330). All three are verified failed or discontinued clinical BACE inhibitors [5, 6, 7]. The set was fixed before scores were seen. The co-crystal ligand ZQS was not re-docked because no verified SMILES for compound #6 was retrieved in this run; its crystallographic position is used only for the centre audit in §2.2, and that gap is stated rather than filled with a guessed structure.

### 2.4 PAINS screen

RDKit PAINS filters (A, B and C) returned no alerts for verubecestat, the four leads, or the three comparators. Absence of a PAINS alert says nothing about the class liabilities that actually appeared in patients — cognitive worsening, hepatic enzyme elevations, rash, falls and neuropsychiatric events [3, 4, 6] — which no substructure filter predicts.

### 2.5 Honesty limits

Docking is not binding, binding BACE1 is not lowering Aβ in human brain at a tolerated dose, and lowering Aβ by 63–81% in cerebrospinal fluid was not clinical benefit [3] — the chain of gaps is not hypothetical here, it is the published record. Vina noise is ±1–2 kcal/mol. One protease-domain structure was used; BACE2, the membrane context, endosomal pH, the flap motion and non-APP substrates are absent. No enzyme, cellular or animal experiment was run.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Role | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| Lanabecestat | failed Phase 2/3 / Phase 3, futility [5] | −10.31 | −10.31, −10.04, −9.65 | none |
| CHEMBL4861687 | ChEMBL lead (recorded IC50 0.25 nM, unverified) | −10.11 | −10.11, −9.68, −9.51 | none |
| Verubecestat | query; failed Phase 2/3 and Phase 3 [3, 4] | −9.89 | −9.89, −9.73, −9.57 | none |
| CHEMBL3982593 | ChEMBL lead (recorded IC50 0.011 nM, unverified) | −9.51 | −9.51, −9.26, −8.74 | none |
| Elenbecestat | discontinued Phase 3, risk-benefit [7] | −9.45 | −9.45, −9.33, −9.20 | none |
| CHEMBL3916243 | ChEMBL lead (recorded Ki 0.13 nM, unverified) | −9.27 | −9.27, −9.22, −8.99 | none |
| Atabecestat | stopped Phase 2b/3, hepatic events [6] | −8.81 | −8.81, −8.78, −8.77 | none |
| CHEMBL3741617 | ChEMBL lead (recorded IC50 0.2 nM, unverified) | −8.23 | −8.23, −8.02, −7.92 | none |

All values: PDB 7MYI (human BACE1 protease domain, 1.25 Å), centre (21.16, 55.41, 87.42), Vina 1.2.7, box 22.5 Å, exhaustiveness 8. Raw data: `hidden_files/dock-HP-216-2026-12-19.json` and `hidden_files/dock-HP-216-2026-12-19-comparators.json`.

### 3.2 Strong scores for drugs that harmed or did not help patients

The hypothesis is confirmed in the uncomfortable direction. Every compound in the table scores between −8.23 and −10.31 kcal/mol, a spread of 2.08 kcal/mol that is barely wider than Vina's ±1–2 kcal/mol error. The single best score belongs to lanabecestat (−10.31), discontinued for futility after two large trials [5]. Verubecestat (−9.89) sits third, ahead of elenbecestat (−9.45) and atabecestat (−8.81), both stopped for unfavourable risk-benefit or hepatic events [6, 7]. If these scores were reported without the trial record, the natural write-up would be "lanabecestat is a potent BACE1 inhibitor lead" — a sentence that is true about the cleft and false about the medicine. There are no wins to report here in any clinical sense; the only "loss", CHEMBL3741617 at −8.23, is 1.66 kcal/mol behind verubecestat, inside noise, and its recorded activity is unverified.

CHEMBL3916243 and atabecestat share formula (C18H14FN5OS), computed logP (3.14) and near-identical SMILES differing in specified stereochemistry, yet scored −9.27 and −8.81 kcal/mol — a 0.46 kcal/mol gap from stereochemistry specification and conformer generation alone. Gaps of that size fill most of this table.

### 3.3 Comparison with published work

The bar is not binding. Verubecestat lowered cerebrospinal fluid Aβ by about 63–81% with no benefit in mild-to-moderate disease [3] and significantly worse primary-outcome scores at 40 mg in prodromal disease [4]. Atabecestat produced dose-related cognitive worsening that reversed after stopping [6]. Lanabecestat engaged the target and did not slow decline [5]. Even 7MYI comes from a programme (LY3202626) that produced no approved drug [8]. Medicinal chemistry solved binding repeatedly — sub-nanomolar inhibitors, brain penetration, biomarker proof — and patients still did not benefit. No published Vina table for this exact set at 7MYI was found, so no numerical cross-check is claimed.

## 4. Discussion

### 4.1 The reframe: the pocket was never the problem

For most targets in this series, docking cannot rank compounds. At BACE1 the conclusion is stronger: ranking does not matter, because the top of the ranking is occupied by drugs that failed in thousands of randomised patients. The cleft is wide, the amidine warhead engages the Asp dyad reliably, and Vina rewards exactly the features these chemotypes share. Docking here is a fit check against a clinically invalidated mechanism at tested exposures, reported with the trial record beside any score.

### 4.2 Why the "win" must not be over-read

Lanabecestat at −10.31 kcal/mol is not the best BACE1 inhibitor here in any actionable sense; it is 0.42 kcal/mol ahead of verubecestat, inside noise, and its record is two futility terminations totalling 3,940 randomised patients [5]. The leads are not picomolar compounds on available evidence. Docking is triage, not proof — and at this target, triage toward what? Any future claim must answer degree and duration of inhibition, BACE2 selectivity, non-APP substrate effects, disease stage, and cognitive safety margin. A Vina score answers none.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

No PAINS alerts were returned, but that is the least relevant safety screen for this class. The observed liabilities were on-target or class effects in humans — cognitive worsening, neuropsychiatric events, hepatic enzyme elevations [3, 4, 6] — so any validation design needs BACE2 counter-screening, liver-enzyme monitoring logic, and a pre-registered cognitive-worsening stopping rule, not just aggregation controls.

### 4.4 Testable hypotheses

1. In a single-format BACE1 enzyme assay, verubecestat, lanabecestat, elenbecestat and atabecestat IC50 values will fall within 10-fold of each other and will not correlate with the docking order in §3.1. Measurement: IC50, one format, three replicates, Spearman correlation against score with confidence interval.
2. The recorded ChEMBL lead activities (IC50 0.011–0.25 nM) will not reproduce at face value in an independent assay with stated substrate concentration; measured values will be at least 10-fold weaker or at the assay floor. Measurement: independent IC50 determination against the recorded values.
3. Partial BACE1 inhibition (for example 30–50% cerebrospinal fluid Aβ reduction) will show less cognitive worsening than the near-maximal inhibition tested in EPOCH and APECS, if the harm is exposure-driven. Measurement: randomised dose-ranging with pre-registered cognitive safety endpoints — stated as a hypothesis the field would have to test, not as a recommendation from docking.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Weeks 1–3: establish a BACE1 FRET assay at acidic pH with verubecestat control and BACE2 counter-screen, documenting substrate concentration. Weeks 4–7: dose–response for the eight compounds in §3.1, three replicates, interference controls. Weeks 8–10: cellular APP-processing readout (sAPPβ / Aβ) with cytotoxicity arm. Weeks 11–12: analysis against hypotheses 1–2, including nulls. No animal or human work is proposed from these scores; this tests only whether docking rank tracks enzyme potency.

## 5. Limitations

1. Docking only. No enzyme, cellular or animal data were generated.
2. Noise dominates: eight scores span 2.08 kcal/mol against Vina error of ±1–2 kcal/mol. No rank order is claimed.
3. One protease-domain structure (7MYI, both chains in the receptor file), waters stripped, no BACE2 structure docked, no membrane or endosomal-pH model, no flap dynamics, no molecular dynamics or free-energy refinement.
4. Recorded ChEMBL lead activities (IC50 0.011–0.25 nM, Ki 0.13 nM) are extreme, near assay limits, and unverified; they are flagged, not used.
5. The co-crystal ligand ZQS was not re-docked; no verified SMILES was retrieved in this run, so there is no re-dock control row. Stereochemistry specification alone moved one score by 0.46 kcal/mol (§3.2).
6. Literature limits: workspace digest ends 2026-11-14; later coverage is targeted checks only. The Islamic canon sweep found no classical work relevant to secretases or amyloid; the *maqasid* passage in §7 was read in translated excerpt in an earlier paper in this series, not a full critical edition, named here.
7. Pakistan dementia numbers are estimates without a national registry [2]; §7 recommends decision procedures and care investment, not purchases. No Pakistan-specific data on BACE-inhibitor trial access or pricing were collected, and none is needed: no BACE1 inhibitor is approved anywhere.

## 6. Conclusion

In a clean pipeline run — correct human target, correct protease domain, 1.25 Å structure, verified inhibitor centre — verubecestat, lanabecestat, elenbecestat, atabecestat and four ChEMBL leads all scored between −8.23 and −10.31 kcal/mol at BACE1, and the best score belongs to a drug discontinued for futility. Docking confirms these chemotypes fit the catalytic cleft; randomised trials have already shown that fitting this cleft, at tested exposures, does not slow Alzheimer's decline and can worsen cognition. The next experiment, if any, is a BACE1/BACE2 enzyme panel testing whether score tracks potency at all — not a larger screen, and not a clinical claim.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and provincial health departments.** Decision: whether BACE1 inhibitors belong in Pakistani dementia formularies, import permissions or trial priorities. **Exact change: spend nothing on BACE1-inhibitor procurement or promotion — none is approved anywhere, verubecestat failed with cognitive worsening signals [3, 4], lanabecestat failed for futility [5], atabecestat was stopped for hepatic events with dose-related cognitive worsening [6], and elenbecestat was discontinued for unfavourable risk-benefit [7] — and direct dementia funds to diagnosis, caregiver support, and management of modifiable risk factors against an estimated 150,000–200,000 people living with dementia in Pakistan [2] and 57.4 million worldwide in 2019 rising to a projected 152.8 million in 2050 [1]; any future BACE1 registration must require replicated patient-level cognitive benefit without worsening, not Aβ lowering or docking scores.** Reversal condition: if a BACE1 inhibitor completes a randomised trial showing slowed decline on a clinical primary outcome, with no cognitive-worsening signal, at a deliverable price, reconsider with liver and cognition monitoring. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: reporting standards for docking at clinically failed targets. **Exact change: require every docking manuscript at a target with negative Phase 3 data to state that record in the abstract, forbid "potent lead" language based on score alone, and require the ±1–2 kcal/mol noise band beside every score.** The Islamic principles behind both recommendations are *hifz al-nafs* (preservation of life) and *hifz al-'aql* (preservation of intellect) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). A drug class that worsens intellect in trials while lowering a biomarker is exactly the harm that principle tells decision-makers not to purchase. Secretase biology has no classical precedent and none is claimed; the principle governs the spending and reporting decisions, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No human contributors, no funding, and no laboratory work are claimed.

## References

1. GBD 2019 Dementia Forecasting Collaborators. Estimation of the global prevalence of dementia in 2019 and forecasted prevalence in 2050: an analysis for the Global Burden of Disease Study 2019. Lancet Public Health. 2022;7(2):e105–e125. doi:10.1016/S2468-2667(21)00249-8. PMID: 34998485. (57.4 million people with dementia globally in 2019, projected 152.8 million in 2050.)
2. Ali S, Zehra M, Fatima T, Nadeem A. Advancing dementia care in Pakistan: challenges and the way forward. Front Dement. 2023;2:1241927. doi:10.3389/frdem.2023.1241927. PMID: 39081985. (Pakistan dementia prevalence estimated at ~150,000–200,000; limited specialised services.)
3. Egan MF, Kost J, Tariot PN, Aisen PS, Cummings JL, Vellas B, Sur C, Mukai Y, Voss T, Furtek C, Mahoney E, Harper Mozley L, Vandenberghe R, Mo Y, Michelson D. Randomized trial of verubecestat for mild-to-moderate Alzheimer's disease. N Engl J Med. 2018;378(18):1691–1703. doi:10.1056/NEJMoa1706441. PMID: 29719179. (EPOCH, NCT01739348, n = 1,958; terminated early for futility; no cognitive or functional benefit despite cerebrospinal fluid Aβ reduction of about 63–81%; more rash, falls, sleep disturbance, suicidal ideation, weight loss and hair-colour change on verubecestat.)
4. Egan MF, Kost J, Voss T, Mukai Y, Aisen PS, Cummings JL, Tariot PN, Vellas B, van Dyck CH, Boada M, Zhang Y, Li W, Furtek C, Mahoney E, Harper Mozley L, Mo Y, Sur C, Michelson D. Randomized trial of verubecestat for prodromal Alzheimer's disease. N Engl J Med. 2019;380(15):1408–1420. doi:10.1056/NEJMoa1812840. PMID: 30970186. (APECS, NCT01953601; CDR-SB change 1.65 at 12 mg, 2.02 at 40 mg, 1.58 on placebo; 40 mg significantly worse, P = 0.01.)
5. Wessels AM, Tariot PN, Zimmer JA, Selzler KJ, Bragg SM, Andersen SW, et al. Efficacy and safety of lanabecestat for treatment of early and mild Alzheimer disease: the AMARANTH and DAYBREAK-ALZ randomized clinical trials. JAMA Neurol. 2020;77(2):199–209. doi:10.1001/jamaneurol.2019.3988. (AMARANTH n = 2,218 and DAYBREAK-ALZ n = 1,722; both terminated early after futility analysis; no slowing of cognitive or functional decline.)
6. Sperling R, Henley D, Aisen PS, Raman R, Donohue MC, Ernstrom K, Rafii MS, Streffer J, Shi Y, Karcher K, Raghavan N, Tymofyeyev Y, Bogert J, Brashear HR, Novak G, Thipphawong J, Saad ZS, Kolb H, Rofael H, Sanga P, Romano G. Findings of efficacy, safety, and biomarker outcomes of atabecestat in preclinical Alzheimer disease: a truncated randomized phase 2b/3 clinical trial. JAMA Neurol. 2021;78(3):293–301. doi:10.1001/jamaneurol.2020.4857. PMID: 33464300. (EARLY, NCT02569398, n = 557; dosing stopped May 2018 for hepatic-related adverse events; dose-related cognitive worsening, reversible off treatment.)
7. Eisai Co., Ltd. and Biogen Inc. Eisai and Biogen to discontinue Phase III clinical studies of BACE inhibitor elenbecestat in early Alzheimer's disease. News release, 13 September 2019. (MISSION AD1 and AD2 discontinued on Data Safety Monitoring Board recommendation of an unfavourable risk-benefit ratio.)
8. McKinzie DL, Winneroski LL, Green SJ, Hembre EJ, Erickson JA, Willis BA, et al. Discovery and early clinical development of LY3202626, a low-dose, CNS-penetrant BACE inhibitor. J Med Chem. 2021;64:8076–8100. doi:10.1021/acs.jmedchem.1c00489. PMID: 34081466. (Source publication for PDB 7MYI, human BACE1 with compound #6, ZQS, at 1.25 Å, read from the PDB file header and RCSB record.)
9. UniProt Consortium. P56817 · beta-secretase 1 (BACE1), Homo sapiens. Accessed 2026-12-19 via the pipeline run. (Target identity; APP cleavage between residues 671 and 672.)

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-216-2026-12-19.json` (pipeline run, log `hidden_files/dock-HP-216-2026-12-19.log`) and `hidden_files/dock-HP-216-2026-12-19-comparators.json` (comparator run, log `hidden_files/dock-HP-216-2026-12-19-comparators.log`); no additional data were generated. Target: human BACE1, UniProt P56817, ChEMBL CHEMBL4822. Structure: PDB 7MYI (1.25 Å, human BACE1 protease domain + compound #6 ZQS A401, centre 21.16, 55.41, 87.42). Compounds: verubecestat PubChem CID 51352361; lanabecestat CID 67979346; atabecestat CID 68254185; elenbecestat CID 57827330; ChEMBL leads CHEMBL4861687, CHEMBL3982593, CHEMBL3916243, CHEMBL3741617. Docking protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand.
