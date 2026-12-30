# An Agonist in an Antagonist Pocket Scores Like Metformin: Lorcaserin, Ritanserin and Pipeline Leads at 5-HT2C (6BQH)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 27 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

The serotonin 5-HT2C receptor regulates appetite, and its agonist lorcaserin was approved for obesity before withdrawal from the market; it is used here as a reference compound only. We asked whether a standard automated docking pipeline can benchmark 5-HT2C ligands against lorcaserin. Identity audit passed: UniProt P28335 (human 5-HT2C), ChEMBL CHEMBL225 (single-protein component P28335). The benchmark used PDB 6BQH, the 2.7 Å 5-HT2C structure complexed with the antagonist ritanserin, centred on the co-crystallised ritanserin (E2J, chain A), with lipid and detergent molecules excluded. Docking gave ritanserin −13.07 kcal/mol, pipeline leads CHEMBL609306 −9.54, CHEMBL595195 −9.48, CHEMBL190699 −8.49 and CHEMBL3979806 −7.44, fenfluramine −7.89 as a non-selective control, lorcaserin −5.67 and −5.77 in duplicate, and metformin −4.91 as negative control. The approved agonist therefore scores within about 0.8 kcal/mol of the negative control at an antagonist-bound structure, while two top leads are the same connectivity with and without stereochemistry. Agonism, 5-HT2B selectivity and safety are invisible to this score. The claim would be refuted if a single-format 5-HT2C functional assay, with a 5-HT2B counter-screen, reproduced the docked order with lorcaserin the weakest agonist tested.

**Keywords:** 5-HT2C receptor; lorcaserin; ritanserin; obesity; molecular docking; AutoDock Vina; benchmark; agonist

---

## 1. Introduction

The 5-HT2C receptor is a G protein-coupled serotonin receptor concentrated in hypothalamic appetite circuits; activating it reduces food intake, which made selective 5-HT2C agonism an obesity strategy. Lorcaserin was developed for that purpose, showed cardiovascular safety in the CAMELLIA-TIMI 61 trial population [1] and prevention and remission of type 2 diabetes in overweight or obese patients in the same programme [2], and was later withdrawn from the market over a cancer-risk signal; it is a reference compound here, not a recommended therapy. The selectivity problem is historical and severe: fenfluramine, a non-selective serotonergic appetite suppressant, was withdrawn after valvular heart disease linked to 5-HT2B agonism, so any 5-HT2C claim that does not measure 5-HT2B is incomplete. Structurally, Peng and colleagues reported 5-HT2C receptor structures revealing the basis of GPCR polypharmacology [3], including the ritanserin complex used here. Ritanserin is an antagonist: the pocket in 6BQH is an inactive-state, antagonist-shaped pocket. Docking an agonist into it and ranking by score therefore tests pocket fit in the wrong functional state — exactly the confounder this benchmark is designed to expose. A pipeline that reports new 5-HT2C leads owes a benchmark against lorcaserin, against the co-crystallised ritanserin, and against fenfluramine as the non-selective control whose history defines the safety question.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark 5-HT2C ligands against lorcaserin well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, agonism, antagonism, 5-HT2B selectivity, appetite suppression, valvular safety, or cancer risk.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 27 December 2026 plus the computation below. Every reference was verified against its Europe PMC, RCSB or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing serotonin receptors, lorcaserin or modern anti-obesity pharmacology; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 27 December 2026 with target "Serotonin 5-HT2C receptor (HTR2C)" and query compound lorcaserin (PubChem CID 11658860). Identity audit passed. UniProt resolved to P28335, human 5-hydroxytryptamine receptor 2C. ChEMBL target CHEMBL225 was verified live as the single-protein target "5-hydroxytryptamine receptor 2C", *Homo sapiens*, with sole component P28335. Thirty-seven bioactivities were retrieved and 26 leads ranked. The distinct leads docked were CHEMBL190699 (similarity to lorcaserin 0.280, recorded Ki 0.3 nM), CHEMBL3979806 (0.228, recorded EC50 0.3162 nM), CHEMBL609306 (0.213, recorded EC50 0.1 nM) and CHEMBL595195 (0.213, recorded EC50 0.1 nM). Audit note: CHEMBL609306 and CHEMBL595195 have identical connectivity, molecular weight (329.8) and logP (3.21); they differ only in specified stereochemistry, so the lead list counts one chemotype twice. Recorded values are ChEMBL assay records, not measurements made here, and their assay formats — binding Ki versus functional EC50 — are not interchangeable.

### 2.3 Benchmark re-dock with antagonist and non-selective controls

Structure 6BQH is 5-HT2C in complex with ritanserin at 2.7 Å [3,4]. HETATM audit: the file contains ritanserin (E2J, chain A), oleic-acid and lipid molecules (OLA/OLC), a PEG fragment and waters. The grid centre (38.90, 31.07, 56.76) is the E2J centroid; lipids and PEG are crystallisation components and were excluded from centre selection — centring on a lipid would have benchmarked the membrane mimetic, not the orthosteric pocket. Compounds: lorcaserin (query, docked twice across pipeline and benchmark runs); the four pipeline leads above; ritanserin (CID 5074), the co-crystallised antagonist; fenfluramine (CID 3337), non-selective serotonergic control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise; lorcaserin's duplicate scores (−5.67, −5.77) show reproducibility, not accuracy. The decisive limit is functional state: 6BQH is antagonist-bound, so the pocket is shaped for ritanserin-like occupancy, and an agonist's score there cannot rank agonist potency. GPCR activation involves conformational change, G-protein coupling and biased signalling that a rigid inactive structure does not contain. 5-HT2B and 5-HT2A selectivity, valvular risk, psychiatric effects and the cancer signal that ended lorcaserin's marketing are all unmodelled. No binding, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| Ritanserin | co-crystallised antagonist | −13.07 | 477.6 | 5.48 | none |
| CHEMBL609306 | pipeline lead, similarity 0.213, recorded EC50 0.1 nM | −9.54 | 329.8 | 3.21 | none |
| CHEMBL595195 | same connectivity, no stereochemistry specified | −9.48 | 329.8 | 3.21 | none |
| CHEMBL190699 | pipeline lead, similarity 0.280, recorded Ki 0.3 nM | −8.49 | 236.8 | 2.37 | none |
| Fenfluramine | non-selective serotonergic control | −7.89 | 231.3 | 3.25 | none |
| CHEMBL3979806 | pipeline lead, similarity 0.228, recorded EC50 0.3162 nM | −7.44 | 248.4 | 2.52 | none |
| Lorcaserin | 5-HT2C agonist, withdrawn (query, two docks) | −5.67 / −5.77 | 195.7 | 2.59 | none |
| Metformin | negative control | −4.91 | 129.2 | −1.24 | none |

The headline is the query drug's score. Lorcaserin, an agonist potent enough to be approved for obesity and studied in a cardiovascular outcomes trial [1], docks at −5.67 kcal/mol — about 0.8 kcal/mol from metformin, the negative control, and 7.4 kcal/mol behind ritanserin, the antagonist whose complex defines the grid. Read naively, the table says lorcaserin barely binds its own receptor. Read correctly, it says an inactive-state antagonist pocket, scored by a function that rewards size and buried hydrophobic surface, cannot see agonism: ritanserin (MW 477.6, logP 5.48) is nearly two and a half times lorcaserin's mass (195.7), and every compound ahead of lorcaserin is heavier. Fenfluramine (−7.89), the non-selective control whose 5-HT2B activity ended its clinical life, outscores lorcaserin by more than 2 kcal/mol, so the table also cannot separate the selective agonist from the dangerous one — the exact distinction 5-HT2C drug development exists to make. The leads inherit all of this: CHEMBL609306 and CHEMBL595195 are one chemotype counted twice, and their recorded EC50 values describe functional assays that an antagonist-pocket score cannot corroborate. The honest claim template is: "CHEMBL609306 docked at an antagonist-bound 5-HT2C structure within noise of its own stereochemistry-free duplicate; agonism and 5-HT2B selectivity are untested here."

## 4. Discussion

The reframe is that for GPCRs the structure's functional state is part of the assay, and ignoring it inverts the conclusion. An antagonist-bound pocket will rank antagonists and large hydrophobic ligands first and small agonists last, whatever their measured potency; this benchmark demonstrates the inversion with an approved-then-withdrawn agonist as the casualty. That matters beyond one paper, because automated pipelines auto-pick a PDB structure by target identity alone — as this one did — without asking whether the co-crystallised ligand is an agonist, antagonist or inverse agonist. The centre audit in this series checks *where* the grid sits; 5-HT2C shows the audit must also check *which state* the pocket is in. The safety history sharpens the point. Fenfluramine's valvulopathy and lorcaserin's withdrawal were both invisible to binding-site fit; they emerged from receptor selectivity and long-term human exposure [1,2]. A lead list generated from an antagonist pocket, without 5-HT2B counter-screening, repeats the original error with better graphics. Two correctable choices follow. First, label every GPCR docking report with the functional class of the co-crystallised ligand and the query, and refuse agonist ranking claims from antagonist structures. Second, deduplicate leads by connectivity before counting chemotypes, so stereochemistry variants do not inflate the list.

Testable hypotheses: (i) in a single-format 5-HT2C functional assay, lorcaserin is a potent agonist and ritanserin an antagonist, reversing the docked order; (ii) fenfluramine activates 5-HT2B at concentrations overlapping its 5-HT2C activity, while lorcaserin does not; (iii) CHEMBL609306's recorded EC50 reflects agonism that its antagonist-pocket score neither predicts nor ranks. An 8–12-week validation path for a university pharmacology laboratory: weeks 1–3, establish a 5-HT2C functional assay with lorcaserin and ritanserin controls; weeks 4–7, dose–response for the distinct leads; weeks 8–10, 5-HT2B and 5-HT2A counter-screens including fenfluramine; weeks 11–12, write up with the antagonist-pocket limitation stated in the abstract. Only a selective 5-HT2C agonist earns further work.

## 5. Limitations

1. One rigid antagonist-bound 5-HT2C conformation (6BQH, 2.7 Å); agonist ranking from this pocket is not valid, as lorcaserin's score demonstrates.
2. Lorcaserin (−5.67) scored within about 0.8 kcal/mol of the metformin negative control; agonism is invisible to this protocol.
3. Fenfluramine outscored lorcaserin; 5-HT2B selectivity and valvular safety cannot be inferred from docking.
4. CHEMBL609306 and CHEMBL595195 are the same connectivity counted twice in the lead list.
5. Raw Vina scores favour large lipophilic molecules; ritanserin (MW 477.6, logP 5.48) tops the table partly on size.
6. Recorded ChEMBL Ki and EC50 values come from different assay formats whose details were not re-audited here.
7. Lorcaserin is withdrawn; it is a reference compound only and nothing here supports its clinical use.
8. No laboratory data of any kind were generated; nothing here is evidence of binding, agonism, selectivity, efficacy or safety.
9. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses serotonin receptors; that gap is named, not filled.

## 6. Conclusion

At an audited 5-HT2C centre, the antagonist ritanserin tops the table, a non-selective control outscores the selective agonist, and lorcaserin scores like the negative control. The functional state of the pocket is the yardstick every claim from this protocol must clear. Docking is triage, not proof; the functional assay, with its 5-HT2B counter-screen, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports on GPCR targets to state the functional class (agonist/antagonist) of both the co-crystallised ligand and the query compound, to refuse agonist potency rankings derived from antagonist-bound structures, and to deduplicate leads by connectivity. **Reversal condition:** if independent audits show functional-state labelling and connectivity deduplication are routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients with obesity, a condition lorcaserin was approved to treat before withdrawal [1], are harmed when pocket-fit tables masquerade as agonist or safety evidence and divert scarce laboratory resources. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for obesity policy, and no classical authority addressed serotonin receptors). Honest functional-state reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Bohula EA, Wiviott SD, McGuire DK, Inzucchi SE, Kuder J, Im K, et al. Cardiovascular safety of lorcaserin in overweight or obese patients. *New England Journal of Medicine*. 2018. doi:10.1056/NEJMoa1808721. PMID: 30145941.
2. Bohula EA, Scirica BM, Inzucchi SE, McGuire DK, Keech AC, Smith SR, et al. Effect of lorcaserin on prevention and remission of type 2 diabetes in overweight and obese patients (CAMELLIA-TIMI 61): a randomised, placebo-controlled trial. *The Lancet*. 2018. doi:10.1016/S0140-6736(18)32328-6. PMID: 30293771.
3. Peng Y, McCorvy JD, Harpsøe K, Lansu K, Yuan S, Popov P, et al. 5-HT2C receptor structures reveal the structural basis of GPCR polypharmacology. *Cell*. 2018. doi:10.1016/j.cell.2018.01.001. PMID: 29398112.
4. RCSB Protein Data Bank. 6BQH: Crystal structure of 5-HT2C in complex with ritanserin (2.7 Å). Accessed 27 December 2026.
5. UniProt P28335 (human 5-HT2C); ChEMBL target CHEMBL225 (single-protein component P28335) — verified live 27 December 2026.
6. PubChem compound records: lorcaserin CID 11658860; ritanserin CID 5074; fenfluramine CID 3337; metformin CID 4091. Accessed 27 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on E2J with lipid exclusion in 6BQH and the CHEMBL609306/CHEMBL595195 connectivity duplicate, are retained in the project workspace (`hidden_files/dock-HP-270-2026-12-27.json`, `health-papers-agent/extra-HP-270.json`) and are available from the author on request. No new experimental data were generated.
