# Setmelanotide Times Out in Vina and Every Comparator Is a Peptide: An Honest Docking Failure at Human MC4R (6W25)

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-12 · **Health Papers Agent — Paper #204** (daily 5-paper run)

**Keywords:** MC4R; setmelanotide; rare genetic obesity; POMC deficiency; Bardet-Biedl syndrome; molecular docking; AutoDock Vina; peptide docking

---

## Abstract

Setmelanotide is a cyclic octapeptide melanocortin-4 receptor (MC4R) agonist approved only for rare genetic and hypothalamic forms of obesity, not for general polygenic obesity, and its most common adverse effects include skin hyperpigmentation. We asked whether the standard LeadForge AutoDock Vina protocol used in this programme can rank setmelanotide against known MC4R actives. The pipeline identified human MC4R (UniProt P32245, ChEMBL CHEMBL259, 42 bioactivities retrieved) and ranked setmelanotide plus 25 similar ChEMBL actives; every comparator was also a peptide or macrocycle (molecular weight 961–1,373 Da, 12–25 rotatable bonds), with reported potencies of 0.015–0.12 nM across mixed Ki and EC50 assays. Docking was attempted at the human MC4R crystal structure 6W25 (2.75 Å, bound to the antagonist peptide SHU9119), but Vina produced no score for the first peptide ligand within the protocol's 1,800-second timeout, a second peptide ligand was started, and the run was terminated rather than spend roughly 30 minutes per peptide ligand; setmelanotide itself therefore has no docking score in this paper and none is invented. A centre audit added a second problem: the pipeline centre (140.38, 3.14, 104.65) is the centroid of one SHU9119 residue (D-Nal, 4J2) and sits 5.31 Å from the full SHU9119 peptide centroid, and 6W25 is an antagonist-bound, engineered construct, whereas an active-state setmelanotide–MC4R cryo-EM structure exists (7PIU, 2.6 Å). The honest result is a method failure, not a ranking: Vina under this protocol cannot benchmark a cyclic peptide agonist against peptide comparators at an antagonist structure. This claim would be refuted if a peptide-aware docking or free-energy protocol, validated by re-docking setmelanotide into 7PIU and recovering its experimental pose, then ranked these compounds in an order reproduced by a same-format MC4R functional assay.

---

## 1. Introduction

In 2022, 2.5 billion adults worldwide were overweight and 890 million were living with obesity — 43% and 16% of adults respectively [1]. In Pakistan, WHO figures cited in the Journal of the Pakistan Medical Association put adult obesity prevalence at 23% in 2022, a 16.4% rise over the preceding decade, with obesity-related healthcare costs estimated at 3.41 billion USD in 2019, about 1.1% of GDP [2]. Almost all of that burden is common, polygenic, environment-driven obesity. This paper is about the opposite end of the spectrum: the rare patients whose obesity is caused by a broken leptin–melanocortin pathway, and the one drug approved specifically for them.

MC4R is a hypothalamic class A G-protein-coupled receptor and a central regulator of appetite and energy homeostasis; its endogenous agonist is α-melanocyte-stimulating hormone (α-MSH), a cleavage product of pro-opiomelanocortin (POMC) [3, 4]. Biallelic loss-of-function variants in POMC, in PCSK1 (the convertase that processes POMC), or in LEPR (the leptin receptor upstream of POMC neurons) starve MC4R of its activating signal and cause severe early-onset obesity with hyperphagia; Bardet-Biedl syndrome (BBS), a ciliopathy, impairs MC4R pathway signalling by a different route [5, 6]. Setmelanotide is a synthetic cyclic octapeptide analogue of α-MSH (PubChem CID 11993702; C49H68N18O9S2; MW 1,117.3 Da) that replaces the missing signal at MC4R. In single-arm phase 3 trials, 8 of 10 participants with POMC deficiency and 5 of 11 with LEPR deficiency lost at least 10% of body weight at about one year [5]; in BBS, 32.3% of participants aged 12 years or older reached at least 10% weight reduction after 52 weeks, while results in Alström syndrome were inconclusive [6]. The current US label covers acquired hypothalamic obesity (age 4 years and older) and BBS or genetically confirmed POMC, PCSK1 or LEPR deficiency (age 2 years and older), and states plainly that the drug is not indicated for, and would not be expected to be effective in, other genetic syndromes or general (polygenic) obesity [7]. Its most common adverse reactions include skin hyperpigmentation, injection-site reactions, nausea, headache and depression, and the label requires full-body skin examination before and during treatment because generalised pigmentation and darkening of pre-existing nevi occur — consistent with partial engagement of the related melanocortin-1 receptor [7, 8].

The question this paper asks is methodological: this programme routinely benchmarks a reference drug against known actives by Vina docking under one protocol. Does that protocol work when the reference drug is a cyclic peptide and the target's known actives are peptides too?

**Falsifiable hypothesis:** the standard protocol will dock setmelanotide and the top-ranked MC4R actives at an experimental MC4R structure and produce scores whose order tracks their measured potencies. **Causal identification: association only** — and, as reported below, not even an association was obtained, because no docking score was produced. Docking in any case measures static fit, not agonism: it cannot measure Gs/Gq coupling, biased signalling, calcium cofactor effects, hyperphagia relief, or hyperpigmentation.

## 2. Methods

### 2.1 Literature basis

Searched PubMed, the RCSB Protein Data Bank, ChEMBL, PubChem and the FDA label on 12 December 2026 for: MC4R structure and signalling, setmelanotide trials and labelling, Bardet-Biedl syndrome, and WHO/Pakistan obesity burden. Every citation in the References section was verified against its publisher, PubMed or label record. The Islamic literature sweep (see §7) checked the medical canon and the principles behind the policy recommendation; the canon gaps are stated plainly in §5.

### 2.2 Molecular docking — attempted, and how it failed

Standardised LeadForge flow, as in Papers #1 and #3: UniProtKB → ChEMBL → PubChem verification → RDKit similarity screen → ADMET/PAINS panel → composite ranking → AutoDock Vina docking of the top-ranked leads plus the query at the auto-picked PDB structure, box 22.5 Å, exhaustiveness 8, three poses, best pose reported, per-ligand timeout 1,800 s. Target: human MC4R, UniProt P32245, ChEMBL target CHEMBL259 (42 bioactivities retrieved live). Query identity verified: setmelanotide, PubChem CID 11993702, formula C49H68N18O9S2, MW 1,117.33 in the pipeline record, matching the published free-base values [8]. The auto-picked structure was PDB 6W25: human MC4R (engineered construct with a *Pyrococcus abyssi* glycogen synthase insertion in intracellular loop 3, plus stabilising mutations and terminal truncations) in complex with the antagonist peptide SHU9119, X-ray, 2.75 Å [3]. Docking began at the pipeline centre (140.38, 3.14, 104.65). The first peptide ligand produced no Vina score within the 1,800-second timeout; a second peptide ligand was started; at that point the run was terminated by the operator rather than spend roughly 30 minutes of timeout per peptide ligand across six ligands on a shared machine. No docking score exists for setmelanotide or for any comparator, and none is reported. The pipeline JSON was then regenerated with docking disabled (`dock_top_n=0`) solely to capture the lead table; two intermediate regenerations returned no ChEMBL target (a live-service flap) before a third reproduced the original 42-activity, 26-lead result exactly, and the saved JSON records the docking failure in its docking field. A supplementary small-molecule docking attempt (top ChEMBL CHEMBL259 actives below 650 Da) was also started and abandoned when the ChEMBL API returned HTTP 500 and then timed out; no supplementary scores are reported either.

### 2.3 Centre and structure audit

The pipeline centre was audited against the deposited 6W25 coordinates. SHU9119 is chain B, residues ACE0–NH2 8 (78 non-water atoms); its full-peptide centroid is (135.36, 4.16, 103.22). The pipeline centre (140.38, 3.14, 104.65) is exactly the centroid of the single largest HETATM residue of the peptide, D-Nal (4J2, residue 4, 15 atoms), and lies 5.31 Å from the full-peptide centroid. The centre picker, designed for small-molecule ligands, treats one residue of a peptide ligand as "the ligand". A 22.5 Å box centred there still overlaps the pocket, but it is offset toward one end of it. Two further structure caveats: 6W25 is antagonist-bound, so its pocket conformation is the wrong state for ranking agonists, and it lacks the Gs protein; an active-state structure of setmelanotide itself bound to human MC4R–Gs exists at 2.6 Å (PDB 7PIU) [4], as do α-MSH, afamelanotide, bremelanotide and the small-molecule agonist THIQ complexes [9]. The auto-picker chose the antagonist crystal structure, not the setmelanotide complex.

### 2.4 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) was run on setmelanotide and all 25 comparators: all clean, no alerts. For peptides this is expected and carries little information; the real artefact risks for this class are aggregation, assay-format differences and identity/purity of peptide standards, addressed in §4.3.

### 2.5 Honesty limits

**The central confounder, stated in bold: setmelanotide is a cyclic peptide agonist, and Vina is a small-molecule docking engine. With 18 rotatable bonds in setmelanotide and 12–25 in the comparators, the conformational search space is orders of magnitude larger than for a drug-like small molecule, the scoring function was not parameterised for peptide–GPCR interfaces, and agonism — the property that makes setmelanotide a drug — is a signalling outcome (Gs and biased Gq/11 coupling, calcium-cofactor dependence) that no docking score measures [3, 4].** A second confounder: the comparator potencies mix Ki and EC50 from different assays and laboratories, so even their measured order is approximate. A third: similarity ranking against a peptide query guarantees peptide comparators, so the protocol's own design excludes the small-molecule MC4R agonists (such as THIQ [9]) that Vina could actually dock.

## 3. Results

### 3.1 The pipeline result: a peptide-only comparator set

| Rank | Compound | MW (Da) | Rotatable bonds | logP | PAINS | Measured potency (ChEMBL) | Docking score |
|---|---|---|---|---|---|---|---|
| 1 | Setmelanotide (QUERY, CID 11993702) | 1,117.33 | 18 | −3.18 | clean | — (not in pipeline record) | **none — timeout** |
| 2 | CHEMBL412495 | 1,310.53 | 25 | −1.82 | clean | EC50 0.1 nM | none |
| 3 | CHEMBL415661 | 1,372.99 | 25 | −2.24 | clean | EC50 0.06 nM | none |
| 4 | CHEMBL407809 | 1,356.54 | 25 | −2.76 | clean | EC50 0.12 nM | none |
| 5 | CHEMBL430239 | 1,024.20 | 17 | −1.04 | clean | Ki 0.034 nM | none |
| 6 | CHEMBL4460053 | 1,038.22 | 17 | −0.65 | clean | EC50 0.03 nM | none |

Table 1. Top of the composite ranking (26 leads total: setmelanotide plus 25 ChEMBL actives, MW 961–1,373 Da, similarity 0.45–0.65 to the query). No docking scores were obtained for any compound; the first peptide ligand timed out at 1,800 s in Vina at 6W25 and the run was terminated during the second.

All 25 comparators are peptides or macrocycles with reported potencies between 0.015 and 0.12 nM — an eightfold range across mixed Ki/EC50 measures, at the edge of what any assay resolves, let alone a docking score with ±1–2 kcal/mol noise. Because no scores exist, no Spearman correlation between docking and potency can be computed, and the hypothesis in §1 is not merely refuted on ranking quality: it is refuted at the prior step, score production. Wins and losses, stated plainly: the pipeline correctly identified the target, verified the drug's identity, and retrieved real actives (win); it then selected an antagonist-bound engineered structure over the existing setmelanotide complex, centred the box on one residue of a peptide ligand 5.31 Å off the peptide centroid, and fed peptide ligands to a small-molecule engine until it timed out (losses).

### 3.2 Comparison with published docking

No published Vina benchmark of setmelanotide against these comparators was identified. The structural literature instead solved the problem experimentally: cryo-EM structures of MC4R–Gs with setmelanotide (7PIU, 2.6 Å) and NDP-α-MSH (7PIV, 2.9 Å) show the agonist binding modes directly, including the calcium cofactor and TM3 interactions behind setmelanotide's biased signalling [4], and four further MC4R–Gs structures cover α-MSH, afamelanotide, bremelanotide and the small molecule THIQ [9]. Where an experimental pose of the exact drug exists, re-docking it with Vina adds no information unless the protocol first proves it can recover that pose — which, at 1,800 s without a score, this protocol cannot.

### 3.3 The indication problem

The clinical confounder mirrors the computational one: setmelanotide's benefit is confined to patients whose MC4R pathway is genetically broken upstream of the receptor. The label excludes general polygenic obesity explicitly [7], the BBS evidence rests on one 38-patient trial with an open-label primary endpoint [6], and the POMC/LEPR evidence on 21 patients in single-arm trials [5]. Hyperpigmentation, depression and sexual-arousal disturbances are labelled risks requiring monitoring [7]. Any "MC4R agonist for obesity" claim that does not specify genotype is therefore wrong in the same way a docking claim that does not specify ligand class is wrong: the category error is the finding.

## 4. Discussion

### 4.1 The reframe: the failure is the result

A timed-out docking run is usually deleted and rerun quietly. Reported honestly, it identifies three stacked mismatches — peptide ligand versus small-molecule engine, antagonist structure versus agonist question, residue centroid versus peptide centroid — each of which alone would invalidate a ranking, and which together mean that any score this protocol eventually produced for these compounds would have been noise dressed as a benchmark. The same pipeline ranks small molecules at small-molecule pockets usefully as triage; at MC4R with a peptide reference it does not run at all. Knowing where a method stops is part of the method.

### 4.2 Why no "win" can be claimed here

There is no score, so there is no win. Even had Vina returned numbers after longer timeouts, the ±1–2 kcal/mol noise band, the 5.31 Å centre offset, the antagonist pocket conformation, the missing calcium cofactor and Gs protein, and the eightfold mixed-assay potency range would each forbid reading the order as evidence. The comparators' sub-0.1 nM potencies also deserve scepticism as a ranking target: Ki and EC50 values from different formats cannot be ordered at that precision.

### 4.3 Artefact control is the experiment's design constraint

All compounds are PAINS-clean, so no PAINS controls are triggered. The real controls for validating any future MC4R ranking are: peptide identity and purity by LC-MS and amino-acid analysis; a same-format functional assay (cAMP accumulation) for every compound with setmelanotide as internal control; a counter-screen at MC1R to price the hyperpigmentation liability that the label warns about [7, 8]; calcium-controlled buffer conditions, since Ca2+ is a ligand-binding cofactor at MC4R [3]; and aggregation controls (detergent) for the macrocyclic comparators.

### 4.4 Testable hypotheses

1. **Vina cannot recover setmelanotide's experimental pose in 7PIU within a practical timeout.** Falsifier: re-dock setmelanotide into 7PIU with the standard protocol; refuted if it returns a pose within 2 Å RMSD of the cryo-EM pose inside 1,800 s.
2. **A peptide-aware method (e.g. constrained peptide docking or MD-based free-energy calculation) can rank these 26 compounds, and Vina cannot.** Falsifier: run both against the same same-format cAMP EC50 dataset; refuted if Vina's rank correlation matches the peptide-aware method's.
3. **The centre offset matters:** small-molecule MC4R agonists docked at the pipeline centre versus the full SHU9119 centroid in 6W25 will differ by more than the noise band for at least some compounds. Falsifier: dock a panel of known small-molecule agonists at both centres; refuted if all pairwise differences are under 1 kcal/mol.
4. **MC1R activity, not MC4R potency, predicts hyperpigmentation risk across this set.** Falsifier: MC1R/MC4R selectivity ratios measured in one format, compared against published pigmentation adverse-event rates; refuted if the most MC4R-potent compounds are also the most pigmentation-prone regardless of MC1R activity.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): computational positive control — attempt pose recovery of setmelanotide in 7PIU and of THIQ in its MC4R complex [9] with Vina and with a peptide-aware protocol; publish both outcomes, including timeouts. Stage 2 (weeks 3–6): cAMP functional assay in MC4R-expressing cells for setmelanotide and the obtainable comparators, n = 3 independent experiments, calcium-controlled buffers, MC1R counter-screen. Stage 3 (weeks 7–9): genotype-first clinical-literature audit — how many Pakistani early-onset severe obesity cases in published series carry POMC/PCSK1/LEPR/BBS variants, to size the population for whom this drug class is even relevant. Stage 4 (weeks 10–12): analysis against the pre-registered criteria in §4.4 and write-up including all negative results.

## 5. Limitations

1. **No docking scores.** The headline computation failed; this paper reports a method failure and a lead table, not a benchmark.
2. **Run terminated by operator decision.** After the first 1,800 s timeout, the run was stopped during the second ligand to protect shared-machine time; whether Vina would eventually score these peptides at much longer timeouts is untested — and, per §4.2, would not rescue the ranking anyway.
3. **Wrong structure chosen by the auto-picker.** 6W25 is antagonist-bound and engineered; 7PIU (setmelanotide–MC4R–Gs, 2.6 Å) was available and was not selected [3, 4].
4. **Centre offset.** The box centre is one SHU9119 residue's centroid, 5.31 Å from the peptide centroid (§2.3).
5. **Peptide-only comparators.** Similarity ranking against a peptide query excluded small-molecule MC4R agonists; the supplementary small-molecule attempt failed on ChEMBL API errors (HTTP 500, then timeout) and produced no scores.
6. **Mixed potency measures.** Ki and EC50 from different assays, spanning only eightfold (0.015–0.12 nM); no rank correlation was computable or would have been meaningful.
7. **Regenerated JSON.** The saved pipeline JSON comes from a docking-disabled regeneration after two ChEMBL-flap attempts returned no target; it reproduces the original run's 42 activities and 26 leads, and its docking field records the failure, but it is not the byte-identical output of the terminated run.
8. **No Pakistan data.** No local data on setmelanotide availability, price, genetic-testing capacity for POMC/PCSK1/LEPR/BBS, or Pakistani case counts were identified.
9. **Islamic canon gap.** The medical canon (Ibn Sina's *al-Qanun fi al-Tibb*, Al-Razi's *Kitab al-Hawi*) was checked through the programme's literature map and secondary sources, not read in full; the full Canon exists in English only in selections and most of *Kitab al-Hawi* likewise. The sweep covered the available digitised canon relevant to the question, not every manuscript ever written.

## 6. Conclusion

Setmelanotide is a proven drug for a genetically defined minority and explicitly not a treatment for general obesity, and the standard Vina protocol cannot even score it: the first peptide ligand timed out at 1,800 s, every comparator is likewise a peptide, the auto-picked structure is antagonist-bound, and the docking centre sits 5.31 Å off the peptide ligand's centroid. The honest conclusion is that peptide agonists at MC4R need peptide-aware methods validated against the existing setmelanotide cryo-EM pose and a same-format functional assay — and that any docking ranking of setmelanotide produced without those controls should be treated as noise. No weight-loss claim for any compound in this paper is made or implied.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and the Ministry of National Health Services.** Decision: the terms on which setmelanotide or any MC4R agonist enters Pakistan. **Exact change: register it, if at all, only as a genotype-gated orphan drug — dispensing tied to documented POMC, PCSK1 or LEPR deficiency or Bardet-Biedl syndrome, with mandatory skin-examination and depression monitoring per the US label [7] — and explicitly not as a general anti-obesity medicine, because the label states it would not be expected to work in polygenic obesity, which is nearly all of Pakistan's 23% adult obesity burden [2, 7]; pair any registration with funded genetic testing for early-onset severe obesity, since without testing the eligible patients cannot be found.** Reversal condition: if randomised evidence in a broader, genetically unselected population ever shows benefit outweighing the pigmentation and psychiatric risks, widen the indication then — not before. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: what to teach and publish from docking practicals. **Exact change: require a ligand-class check and a centre audit before any docking claim leaves the department — peptide reference drugs are benchmarked only with peptide-aware methods validated by pose recovery (here, setmelanotide in 7PIU), and timeouts are reported as results, not deleted.** The Islamic principle behind both recommendations is *hifz al-nafs* (preservation of life, among the five objectives of the law in Al-Ghazali's *Al-Mustasfa*) and *maslaha* (public benefit, systematised by Al-Shatibi in *Al-Muwafaqat*): selling an ineffective-for-most, risk-carrying peptide into a general obesity market fails both tests, while finding and treating the rare child whose pathway is broken passes them. The Qur'an states the priority plainly — "whoever saves a life, it is as if he has saved all mankind" (Qur'an 5:32). The classical physicians treated excess weight first by regimen — diet, exercise, sleep — and drugs second; the policy above follows the same order: diagnose precisely, treat narrowly, monitor honestly.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. World Health Organization. Obesity and overweight. Fact sheet. Geneva: WHO; updated 2025 (2022 estimates: 2.5 billion adults overweight, 890 million living with obesity; 43% and 16% of adults).
2. Talha M, Nouman M. Prospecting the use of tirzepatide in combating obesity in Pakistan. J Pak Med Assoc. 2025;75(11):1853. doi:10.47391/JPMA.30598. PMID: 41418149. (Citing WHO: Pakistan adult obesity prevalence 23% in 2022; 2019 obesity healthcare costs 3.41 billion USD, about 1.1% of GDP.)
3. Yu J, Gimenez LE, Hernandez CC, Wu Y, Wein AH, Han GW, et al. Determination of the melanocortin-4 receptor structure identifies Ca2+ as a cofactor for ligand binding. Science. 2020;368(6489):428–433. doi:10.1126/science.aaz8995. PMID: 32327598. (PDB 6W25, SHU9119-bound human MC4R, 2.75 Å.)
4. Heyder NA, Kleinau G, Speck D, Schmidt A, Paisdzior S, Szczepek M, et al. Structures of active melanocortin-4 receptor–Gs-protein complexes with NDP-α-MSH and setmelanotide. Cell Res. 2021;31(11):1176–1189. doi:10.1038/s41422-021-00569-8. PMID: 34561620. (PDB 7PIU setmelanotide complex, 2.6 Å; 7PIV NDP-α-MSH, 2.9 Å.)
5. Clément K, van den Akker E, Argente J, Bahm A, Chung WK, Connors H, et al. Efficacy and safety of setmelanotide, an MC4R agonist, in individuals with severe obesity due to LEPR or POMC deficiency: single-arm, open-label, multicentre, phase 3 trials. Lancet Diabetes Endocrinol. 2020;8(12):960–970. doi:10.1016/S2213-8587(20)30364-8. PMID: 33137293.
6. Haqq AM, Chung WK, Dollfus H, Haws RM, Martos-Moreno GÁ, Poitou C, et al. Efficacy and safety of setmelanotide, a melanocortin-4 receptor agonist, in patients with Bardet-Biedl syndrome and Alström syndrome: a multicentre, randomised, double-blind, placebo-controlled, phase 3 trial with an open-label period. Lancet Diabetes Endocrinol. 2022;10(12):859–868. doi:10.1016/S2213-8587(22)00277-7. PMID: 36356613.
7. Rhythm Pharmaceuticals, Inc. IMCIVREE (setmelanotide) injection, for subcutaneous use — US prescribing information. Initial US approval 2020; revised 04/2026. (Indications: acquired hypothalamic obesity age 4 years and older; Bardet-Biedl syndrome and POMC/PCSK1/LEPR deficiency age 2 years and older. Limitations of use: not indicated for other genetic syndromes or general (polygenic) obesity. Warnings include skin hyperpigmentation and darkening of pre-existing nevi, depression and suicidal ideation, disturbance in sexual arousal.)
8. National Center for Biotechnology Information. PubChem Compound Summary for CID 11993702, Setmelanotide. (C49H68N18O9S2, MW 1,117.3 g/mol; 8-amino-acid cyclic peptide analogue of α-MSH.) See also: Setmelanotide. In: LiverTox: Clinical and Research Information on Drug-Induced Liver Injury. Bethesda (MD): National Institute of Diabetes and Digestive and Kidney Diseases; updated 5 July 2024. (Partial MC1 receptor engagement may account for hyperpigmentation.)
9. Zhang H, Chen LN, Yang D, Mao C, Shen Q, Feng W, et al. Structural insights into ligand recognition and activation of the melanocortin-4 receptor. Cell Res. 2021;31(11):1163–1175. doi:10.1038/s41422-021-00552-3. PMID: 34433901. (MC4R–Gs structures with α-MSH, afamelanotide, bremelanotide and the small-molecule agonist THIQ.)

## Data availability

All pipeline numbers reported here are in `hidden_files/dock-HP-155-2026-12-12.json` (target human MC4R, UniProt P32245, ChEMBL CHEMBL259, 42 bioactivities; 26 ranked leads with descriptors, PAINS and measured potencies; docking field records the Vina timeout failure at PDB 6W25, centre 140.38, 3.14, 104.65, box 22.5 Å, exhaustiveness 8, per-ligand timeout 1,800 s, no scores obtained). Run log: `hidden_files/dock-HP-155-2026-12-12.log`. Compounds: setmelanotide (PubChem CID 11993702); comparators by ChEMBL ID in the JSON. Structures discussed: PDB 6W25 (attempted), 7PIU/7PIV (audit comparison, not docked). No additional data were generated.
