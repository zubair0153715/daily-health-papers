# The Agonist Outscores the Antagonists: Adenosine Scores −7.51 kcal/mol at the Inactive A2A Receptor (5NM4), Ahead of Caffeine (−6.08) and Theophylline (−5.72), While Istradefylline Scores −8.48

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-18 · **Health Papers Agent — Paper #219** (daily 5-paper run)

**Keywords:** adenosine A2A receptor; ADORA2A; istradefylline; ZM241385; caffeine; Parkinson disease; molecular docking; Pakistan

---

## Abstract

Istradefylline, an adenosine A2A receptor (ADORA2A) antagonist approved by the US FDA in 2019 as add-on treatment to levodopa/carbidopa for Parkinson disease "OFF" episodes, is the reference drug for this benchmark. We asked whether a standard automated docking pipeline ranks A2A ligands in an order that tracks their known pharmacology. The pipeline identified human ADORA2A (UniProt P29274, ChEMBL target CHEMBL251), retrieved 50 ChEMBL bioactivities, ranked 26 compounds, and auto-picked PDB 5NM4 (1.7 Å, thermostabilised human A2A receptor with the inverse agonist ZM241385, inactive state). Audit confirmed the grid centre is the centroid of the co-crystallised ZM241385 (residue ZMA A507), not a lipid or cholesterol molecule. Under one Vina protocol, istradefylline scored −8.48 kcal/mol, the re-docked co-crystal ligand ZM241385 −9.12, preladenant −8.55, and four ChEMBL leads −8.69 to −10.37 kcal/mol. The failure is at the bottom of the table: adenosine, the endogenous agonist, scored −7.51 kcal/mol in this inactive-state structure, ahead of the antagonists caffeine (−6.08) and theophylline (−5.72) by 1.4–1.8 kcal/mol. Docking into one inactive conformation therefore cannot separate agonist from antagonist, and most antagonist-to-antagonist gaps here are inside Vina's ±1–2 kcal/mol noise. The next step is a radioligand binding panel plus a cAMP functional assay, not a larger screen. The claim would be refuted if, in a single-format A2A binding and functional assay, caffeine and theophylline bound more tightly than adenosine displaced them while adenosine showed no agonist activity, or if active-state re-docking reversed the adenosine–caffeine order by more than 2 kcal/mol.

---

## 1. Introduction

Parkinson disease (PD) is present in Pakistan at rates similar to other populations, but it is badly counted. The first door-to-door survey, in two districts of Khyber Pakhtunkhwa with 4,000 people aged 50 years and above, found PD prevalence of 1.28 per 100 (95% CI 0.6–1.94) in people aged 65 years and above, with 5 of 14 parkinsonism cases newly diagnosed by the survey itself [1]. A health system that finds a third of its cases by knocking on doors cannot plan drug supply from clinic records alone, and any new PD medicine has to be judged against cheap, available levodopa first.

Istradefylline is a selective adenosine A2A receptor antagonist. It does not act on dopamine receptors. The US FDA approved it on 27 August 2019 as an add-on to levodopa in PD patients with "OFF" episodes, after clinical studies in more than 4,000 PD patients; it was the first non-dopaminergic drug approved by the FDA for PD in two decades [2]. It is taken once daily, 20 or 40 mg, and reduced "OFF" time in four randomised, double-blind, placebo-controlled studies [3]. A pooled analysis of eight phase 2b/3 trials reported the same direction of effect [7]. Its limits are also plain: it is an adjunct, not a replacement for levodopa; dyskinesia, hallucinations and insomnia occur; and CYP3A4 inhibitors, inducers and smoking change its exposure [3]. A2A receptors are concentrated in the striatum, where they modulate dopaminergic signalling, which is the mechanistic basis for the drug class [8].

The question this paper asks is narrower than drug discovery. Before anyone runs a new docking screen for a "better A2A antagonist," does the standard automated pipeline choose the right receptor state, centre the grid on the right ligand, and rank known compounds in an order that tracks pharmacology — including the basic agonist-versus-antagonist distinction? In this run the structure choice and centre were correct, and the ranking still failed that basic test.

**Falsifiable hypothesis:** at a solved inactive-state human A2A structure, Vina will score the approved antagonist istradefylline and the co-crystal inverse agonist ZM241385 at least 2 kcal/mol better than the weak antagonists caffeine and theophylline, and will score the agonist adenosine worse than both weak antagonists. **Causal identification: association only** — docking scores are a computational association between a ligand and one static, thermostabilised crystal structure, not a causal claim about "OFF" time in a person with PD, and the comparison is confounded by receptor conformational state (inactive versus active), by removal of lipids, sodium and waters in receptor preparation, and by ligand size.

## 2. Methods

### 2.1 Literature basis

Sources were checked on 2026-12-18 against PubMed and RCSB PDB records: the Pakistan PD prevalence survey [1], the FDA-approval review of istradefylline [2], a clinical review of istradefylline [3], the pooled phase 2b/3 analysis [7], the A2A structural work with ZM241385, XAC and caffeine [4], the RCSB entry for PDB 5NM4 [5], and a review of A2A receptors in PD treatment [8]. The daily research digest series in this workspace ends at 2026-11-14, so no current digest was available for this run; that gap is stated rather than filled. The Islamic canon sweep for this topic found no classical work on adenosine receptors or PD pharmacology — the receptor is a twentieth-century discovery — so no classical precedent is claimed; the policy section uses the *maqasid* framework only, with its source named and its limit stated in §5. Every reference below was verified by PMID or DOI on the day of writing; no citation was invented.

### 2.2 Molecular docking — the pipeline run and its audit

The LeadForge pipeline was run as `run_docking.py --target "Adenosine receptor A2a (ADORA2A)" --ref "istradefylline"`. It identified human ADORA2A (UniProt P29274, 412 residues), matched ChEMBL target CHEMBL251, retrieved 50 ChEMBL bioactivities, verified istradefylline in PubChem (CID 5311037), ranked 26 compounds by similarity, Lipinski/Veber properties, PAINS and a Tox21 kNN panel, and docked the top leads plus the query. Docking used AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand, best pose reported — the same protocol as Papers #1 and #3. The pipeline auto-picked PDB 5NM4 (1.7 Å), a thermostabilised human A2A receptor–BRIL fusion in complex with ZM241385 in the inactive state [5].

Audit before drafting: the PDB file contains several non-protein molecules that a naive centre-picker could choose — oleic acid (OLA, five copies), cholesterol (CLR, three copies), a sodium ion, and 59 waters — alongside the actual ligand ZMA (ZM241385). The pipeline centre (0.29, 98.65, 53.41) is exactly the centroid of ZMA residue A507, computed independently from the PDB file for this paper. The centre is therefore the orthosteric antagonist site, and the structure state matches the drug class: an inactive, antagonist-bound receptor for an antagonist benchmark. Receptor preparation keeps ATOM records only, so oleic acid, cholesterol, the sodium ion and all waters were stripped from the receptor; that removal is a stated limit, because A2A pharmacology is modulated by the sodium pocket and by ordered waters in the binding site.

### 2.3 Molecular docking — comparator run

Five named comparators with PubChem-verified SMILES were docked at the same centre under the identical protocol: ZM241385 (CID 176407, re-dock of the co-crystal ligand), preladenant (CID 10117987, an investigational A2A antagonist), adenosine (CID 60961, the endogenous agonist), caffeine (CID 2519) and theophylline (CID 2153), the two weak, non-selective methylxanthine antagonists. The analysis plan — pipeline run, centre audit, then this fixed comparator set — was set before the comparator scores were seen. No post-hoc compounds were added.

### 2.4 PAINS screen

RDKit PAINS filters (A, B and C catalogues) were applied to every docked compound. Istradefylline, the four ChEMBL leads, ZM241385, caffeine, theophylline and adenosine had no PAINS alerts. Preladenant returned one alert, `anil_di_alk_C(246)`. That alert is reported, not hidden: it does not invalidate preladenant's known pharmacology, but any future assay work with this chemotype needs the artefact controls in §4.3.

### 2.5 Honesty limits

Docking is not activity, and a Vina score is not a binding constant. Vina's error is roughly ±1–2 kcal/mol, so gaps smaller than that do not rank compounds. One thermostabilised, fusion-protein crystal structure is not the receptor in a striatal membrane. No molecular dynamics, free-energy calculation, binding assay or functional assay was run. The ChEMBL activities attached to the four leads are reported as recorded in the pipeline output (pChEMBL 10.14–10.38); their assay formats and units were not independently re-verified in this run, so no claim in this paper rests on them.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Role | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| CHEMBL4217248 | ChEMBL lead (MW 495.5) | −10.37 | −10.37, −10.19, −9.97 | none |
| CHEMBL3121726 | ChEMBL lead (MW 340.4) | −9.63 | −9.63, −9.42, −9.26 | none |
| CHEMBL3121727 | ChEMBL lead (MW 380.4) | −9.17 | −9.17, −8.94, −8.75 | none |
| ZM241385 | co-crystal inverse agonist, re-docked | −9.12 | −9.12, −8.96, −8.65 | none |
| CHEMBL3121725 | ChEMBL lead (MW 348.8) | −8.69 | −8.69, −8.55, −8.43 | none |
| Preladenant | investigational antagonist | −8.55 | −8.55, −8.43, −8.26 | anil_di_alk_C(246) |
| Istradefylline | approved reference drug | −8.48 | −8.48, −8.33, −7.26 | none |
| Adenosine | endogenous **agonist** | −7.51 | −7.51, −6.92, −6.88 | none |
| Caffeine | weak antagonist | −6.08 | −6.08, −6.07, −5.90 | none |
| Theophylline | weak antagonist | −5.72 | −5.72, −5.68, −5.67 | none |

All values: PDB 5NM4, centre (0.29, 98.65, 53.41), Vina 1.2.7, box 22.5 Å, exhaustiveness 8. Raw data: `hidden_files/dock-HP-219-2026-12-18.json` and `hidden_files/dock-HP-219-2026-12-18-comparators.json`.

### 3.2 The agonist beats the weak antagonists in an antagonist structure

The top of the table behaves as expected. The re-docked co-crystal ligand ZM241385 (−9.12) and the four ChEMBL leads (−8.69 to −10.37) score ahead of istradefylline (−8.48), and istradefylline scores 2.4 kcal/mol ahead of caffeine and 2.8 kcal/mol ahead of theophylline. The first half of the hypothesis holds.

The second half fails. Adenosine — the agonist this receptor evolved to detect, and the molecule whose binding the inactive conformation is supposed to disfavour — scored −7.51 kcal/mol, 1.43 kcal/mol ahead of caffeine and 1.79 kcal/mol ahead of theophylline. A screen that used this score table alone would rank the endogenous agonist as a better "A2A ligand" than two real, if weak, antagonists, and would have no way to know it had the pharmacology backwards. The likely mechanical reasons are visible in the table itself: adenosine (MW 267, 4 H-bond donors, 8 acceptors) makes more polar contacts in the pocket than the small, flat methylxanthines (caffeine MW 194, theophylline MW 180), and Vina rewards contact count. Ligand size and polarity, not agonist/antagonist function, drive this part of the ranking. The gap is also inside the ±1–2 kcal/mol noise band, so even the direction of the adenosine–caffeine difference is not a secure measurement — which is itself the finding: at this resolution, the method cannot make the distinction the drug class depends on.

### 3.3 Comparison with published work

The structural literature already contains the warning this benchmark reproduces numerically. Doré and colleagues solved thermostabilised A2A structures with ZM241385, XAC and caffeine and showed the receptor in the inactive conformation, with the ionic lock present, and reported that istradefylline behaved as a weak partial inverse agonist in their functional characterisation while ZM241385, XAC and caffeine were inverse agonists [4]. Agonist-bound A2A structures exist separately and show a different pocket geometry. A docking study that does not name which state it docked into — and does not include an agonist control — has not tested the thing that matters for this target. No published Vina score table for this exact compound set at 5NM4 was found in the sweep, so no numerical cross-check against published docking is claimed.

## 4. Discussion

### 4.1 The reframe: the benchmark measures the workflow, not the molecule

Nothing here says istradefylline is a weak drug; its approval rests on randomised trials in more than 4,000 patients [2, 3, 7], not on a docking score. What the benchmark measures is the workflow that produced the score table. That workflow did three things right — correct human target, correct inactive-state structure, correct centre ligand despite five oleic acids and three cholesterols in the file — and still produced a table in which the agonist outranks two antagonists. A correct centre is necessary and not sufficient. For GPCRs, the state of the structure and the choice of controls decide whether a docking table means anything at all.

### 4.2 Why the "win" must not be over-read

CHEMBL4217248 at −10.37 kcal/mol is not a lead compound. It is the largest molecule in the table (MW 495.5), its gap over istradefylline is 1.89 kcal/mol — inside the noise band — and its recorded ChEMBL activity was not re-verified for assay format or units in this run. The same applies to every pairwise gap in §3.1 smaller than about 2 kcal/mol, which is most of them. Docking is triage, not proof. Only a binding assay and a functional assay decide.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

Preladenant's single PAINS alert (`anil_di_alk_C(246)`) is a design constraint for any assay that follows: include detergent and counter-screen controls, test for aggregation and redox activity, and confirm any hit in an orthogonal format before reporting potency. The alert does not erase preladenant's published pharmacology, and its absence in the other nine compounds does not certify them clean — PAINS filters catch known artefact chemotypes, not all artefacts.

### 4.4 Testable hypotheses

1. In a single-format A2A radioligand binding assay, istradefylline and ZM241385 will displace the tracer at nanomolar concentrations while caffeine and theophylline require micromolar concentrations — a separation of at least 100-fold, far larger than the 2.4–2.8 kcal/mol docking gap implies. Measurement: competition binding Ki values, one membrane preparation, one tracer.
2. Adenosine will show agonist activity in a cAMP accumulation assay (increased cAMP) at concentrations where caffeine and theophylline show antagonist activity (blockade of agonist-stimulated cAMP), despite adenosine's better docking score. Measurement: cAMP dose–response, agonist and antagonist modes.
3. Re-docking the same ten compounds into an agonist-bound A2A structure will improve adenosine's relative rank and worsen the antagonists', by more than the ±1–2 kcal/mol noise for at least the adenosine–caffeine pair. Measurement: identical Vina protocol, agonist-state PDB, same centre definition.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Weeks 1–2: obtain or express human A2A membranes (commercial membrane preparation if budget allows; otherwise a documented collaboration), and validate a fluorescent or radioligand tracer displacement format with ZM241385 and caffeine as high- and low-affinity controls. Weeks 3–6: competition binding for the ten compounds in §3.1, three independent replicates, Ki by Cheng–Prusoff, with detergent and aggregation controls for the preladenant chemotype. Weeks 7–10: cAMP functional assay in A2A-expressing cells, agonist mode for adenosine and antagonist mode against a fixed agonist concentration for the other nine. Weeks 11–12: analysis against the pre-stated hypotheses in §4.4, including the null results, and a short report that states plainly whether docking rank predicted binding rank (Spearman correlation with confidence interval) and whether it predicted function at all. Sample-size logic: three independent replicates per curve is the minimum to estimate Ki variability; if the adenosine–caffeine Ki order contradicts the docking order in all three, hypothesis 2's premise is settled without further compounds.

## 5. Limitations

1. Docking only. No binding, functional, cellular or animal data were generated. Every number in §3.1 is a Vina score against one static structure.
2. Noise. Vina error of ±1–2 kcal/mol covers most pairwise gaps in the table, including the headline adenosine–caffeine gap of 1.43 kcal/mol. The direction of small gaps is not established.
3. One structure, one state. PDB 5NM4 is a thermostabilised BRIL fusion in the inactive state. No active-state structure, membrane, molecular dynamics or free-energy refinement was used.
4. Receptor preparation stripped oleic acid, cholesterol, the sodium ion and all waters. Sodium-pocket and water-mediated effects on A2A ligand binding are therefore absent from every score.
5. ChEMBL activities for the four leads are reported as recorded by the pipeline (pChEMBL 10.14–10.38) without independent re-verification of assay format or units; no conclusion rests on them, and they should be audited before any use.
6. Literature limits: the workspace daily digest ends at 2026-11-14, so recent A2A literature after that date was covered only by targeted PubMed/RCSB checks, not a full sweep. The Islamic canon sweep found no classical work relevant to adenosine pharmacology; the *maqasid* passage used in §7 was read in translated excerpt in an earlier paper in this series, not in a full critical edition of *Al-Mustasfa*, and that limit is named here rather than hidden.
7. No Pakistan-specific data on istradefylline availability, price or prescribing were collected; §7 therefore recommends a decision procedure, not a purchase.

## 6. Conclusion

At the inactive human A2A structure 5NM4, correctly centred on ZM241385, istradefylline scored −8.48 kcal/mol and the weak antagonists caffeine and theophylline scored −6.08 and −5.72 — but the agonist adenosine scored −7.51, ahead of both antagonists. Standard docking at one GPCR state cannot separate agonist from antagonist, and most antagonist gaps here are inside scoring noise. The next experiment is a binding-plus-cAMP panel on these ten compounds, not a bigger screen.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and provincial health departments.** Decision: whether A2A antagonists such as istradefylline belong in Pakistani PD formularies. **Exact change: do not add istradefylline to public formularies on the basis of foreign approval or docking claims; first secure uninterrupted levodopa/carbidopa supply — the drug every PD patient needs and the one istradefylline only supplements [2, 3] — and commission a Pakistan price-and-availability check plus a local "OFF"-time burden estimate, given that a third of parkinsonism cases in the only door-to-door survey were undiagnosed before the survey found them [1].** Reversal condition: if a landed price is documented at which istradefylline is affordable without displacing levodopa supply, and local neurologists document a treated population with disabling "OFF" episodes despite optimised levodopa, add it as a restricted adjunct with dyskinesia and hallucination monitoring. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: what to require of GPCR docking work. **Exact change: require every docking manuscript and student project on a GPCR to name the receptor state (active/inactive), the centre ligand with its centroid calculation, what receptor preparation removed, and to include one agonist and one weak-antagonist control — a table that ranks adenosine ahead of caffeine must be caught by the authors, not the reviewers.** The Islamic principles behind both recommendations are *hifz al-nafs* (preservation of life) and *hifz al-mal* (preservation of property) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). A2A biology has no classical precedent and none is claimed; the principle governs the spending decision, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No human contributors, no funding, and no laboratory work are claimed.

## References

1. Khan S, Nabi G, Naeem M, Ali L, Silburn PA, Mellick GD. A door-to-door survey to estimate the prevalence of Parkinsonism in Pakistan. Neuropsychiatr Dis Treat. 2016;12:1499–1506. doi:10.2147/NDT.S86329. PMID: 27382292. (4,000 people aged ≥50 in two Khyber Pakhtunkhwa districts; PD prevalence 1.28/100 at age ≥65; 5 of 14 parkinsonism cases newly diagnosed.)
2. Chen JF, Cunha RA. The belated US FDA approval of the adenosine A2A receptor antagonist istradefylline for treatment of Parkinson's disease. Purinergic Signal. 2020;16(2):167–174. doi:10.1007/s11302-020-09694-2. PMID: 32236790. (FDA approval 27 Aug 2019, add-on to levodopa for "OFF" episodes; studies in >4,000 PD patients.)
3. Cummins L, Cates ME. Istradefylline: a novel agent in the treatment of "off" episodes associated with levodopa/carbidopa use in Parkinson disease. Ment Health Clin. 2022;12(1):32–36. doi:10.9740/mhc.2022.01.032. PMID: 35116210. (Once-daily 20/40 mg; "OFF" time reduced in four randomised placebo-controlled studies; CYP3A4 and smoking interactions.)
4. Doré AS, Robertson N, Errey JC, Ng I, Hollenstein K, Tehan B, Hurrell E, Bennett K, Congreve M, Magnani F, Tate CG, Weir M, Marshall FH. Structure of the adenosine A(2A) receptor in complex with ZM241385 and the xanthines XAC and caffeine. Structure. 2011;19(9):1283–1293. doi:10.1016/j.str.2011.06.014. PMID: 21885291. (Thermostabilised A2A, inactive state, ionic lock; istradefylline a weak partial inverse agonist in their characterisation.)
5. RCSB Protein Data Bank. 5NM4: A2A adenosine receptor room-temperature structure determined by serial femtosecond crystallography. Resolution 1.70 Å; human ADORA2A–BRIL fusion with ZM241385 (ZMA). Accessed 2026-12-18. (Structure, ligand and centre-ligand identity for §2.2; centre centroid recomputed from the PDB file.)
6. UniProt Consortium. P29274 · AA2AR_HUMAN, adenosine receptor A2a, Homo sapiens, 412 residues. Accessed 2026-12-18 via the pipeline run. (Target identity.)
7. Hauser RA, Hattori N, Fernandez H, Isaacson SH, Mochizuki H, Rascol O, et al. Efficacy of istradefylline, an adenosine A2A receptor antagonist, as adjunctive therapy to levodopa in Parkinson's disease: a pooled analysis of 8 phase 2b/3 trials. J Parkinsons Dis. 2021;11(4):1663–1675. doi:10.3233/JPD-21267. (Pooled adjunctive efficacy.)
8. Cieślak M, Komoszyński M, Wojtczak A. Adenosine A(2A) receptors in Parkinson's disease treatment. Purinergic Signal. 2008;4(4):305–312. doi:10.1007/s11302-008-9100-8. PMID: 18438720. (Striatal A2A distribution and dopaminergic modulation rationale.)

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-219-2026-12-18.json` (pipeline run, log `hidden_files/dock-HP-219-2026-12-18.log`) and `hidden_files/dock-HP-219-2026-12-18-comparators.json` (comparator run, script `health-papers-agent/dock_comparators_2026-12-18.py`); no additional data were generated. Target: human adenosine A2A receptor, UniProt P29274, ChEMBL CHEMBL251. Structure: PDB 5NM4 (1.7 Å, inactive-state ADORA2A–BRIL + ZM241385 ZMA A507, centre 0.29, 98.65, 53.41). Compounds: istradefylline PubChem CID 5311037; ZM241385 CID 176407; preladenant CID 10117987; adenosine CID 60961; caffeine CID 2519; theophylline CID 2153; ChEMBL leads CHEMBL4217248, CHEMBL3121726, CHEMBL3121727, CHEMBL3121725. Docking protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand.
