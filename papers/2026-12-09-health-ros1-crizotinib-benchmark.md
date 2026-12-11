# The Most Potent ROS1 Inhibitor Docks Second: A Vina Benchmark of Four ROS1 Inhibitors Against Crizotinib on 7Z5X

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-09 · **Health Papers Agent — Paper #186** (daily 5-paper run)

**Keywords:** ROS1; crizotinib; NSCLC; G2032R; molecular docking; AutoDock Vina; ChEMBL; kinase inhibitor

---

## Abstract

ROS1 fusions drive 1–2% of non-small-cell lung cancer, and crizotinib — the first ROS1 inhibitor — produced a 72% objective response rate in PROFILE 1001, yet resistance through the G2032R solvent-front mutation and poor brain penetration limit its durability. We asked whether docking can rank crizotinib against known ROS1 inhibitors at one pocket: at the human ROS1 kinase domain (PDB 7Z5X, 2.04 Å), we docked crizotinib and four ChEMBL ROS1 inhibitors with AutoDock Vina under one protocol. The best scorer was CHEMBL3286830 (−8.70 kcal/mol), ahead of crizotinib (−8.17) by only 0.53 kcal/mol — well inside Vina's ±1–2 kcal/mol noise — while the most potent measured inhibitor in the set, CHEMBL3128069 (Ki 0.02 nM), docked second at −8.43. The docking order tracks measured potency only moderately (Spearman rho 0.60, n = 4), and the whole spread is 1.94 kcal/mol. All five compounds are PAINS-clean. The claim would be refuted if a ROS1 biochemical assay found the docking order reproduced in measured Ki values, or if re-docking at a G2032R-mutant structure scored crizotinib ahead of the two leads by more than 2 kcal/mol.

---

## 1. Introduction

Chromosomal rearrangements of ROS1, a receptor tyrosine kinase with structural homology to ALK and the TRK family, define a distinct molecular subgroup of non-small-cell lung cancer (NSCLC) accounting for 1–2% of cases [1, 2]. The fusions — most commonly CD74-ROS1, with SDC4, EZR, SLC34A2 and TPM3 also reported — produce a constitutively active kinase that drives the tumour, and they define a second molecular subgroup, after ALK, for which a kinase inhibitor is highly active [1]. Crizotinib, a multi-kinase inhibitor of ALK, ROS1 and MET, was the first drug tested in this population: in the PROFILE 1001 ROS1 expansion cohort (n = 50), crizotinib 250 mg twice daily produced an objective response rate of 72% (95% CI 58–84), with 3 complete and 33 partial responses, a median duration of response of 17.6 months and a median progression-free survival of 19.2 months [1]. Entrectinib followed with similar activity and better brain penetration, but both first-generation drugs share two weaknesses: poor blood–brain barrier penetration and acquired resistance, above all the ROS1 G2032R solvent-front mutation [2].

Repotrectinib, a next-generation macrocyclic inhibitor rationally designed to overcome on-target resistance and improve brain distribution, changed the standard: in the TRIDENT-1 trial it produced a 79% objective response in TKI-naïve patients with a median progression-free survival of 35.7 months, and 10 of 17 patients (59%) whose tumours carried the G2032R mutation responded [2]. The FDA approved repotrectinib in November 2023 for ROS1-positive NSCLC. The question this paper asks is narrower and cheaper: before anyone runs a new docking screen for a "better than crizotinib" ROS1 inhibitor, does docking at the available ROS1 structure rank crizotinib against other known sub-nanomolar ROS1 inhibitors in a way that tracks their measured potency?

**Falsifiable hypothesis:** at the 7Z5X pocket, Vina will rank crizotinib and four known ROS1 inhibitors in the same order as their measured Ki/IC50 values, with gaps larger than 2 kcal/mol between compounds whose potencies differ by more than tenfold. **Causal identification: association only** — docking scores are a computational association between a ligand and a static structure, not a causal claim about kinase inhibition in a cell, and the comparison is confounded by the wild-type structure (see §2.4), which is stated, not hidden.

## 2. Methods

### 2.1 Literature basis

Searched PubMed, the RCSB Protein Data Bank and ChEMBL on 9 December 2026 for: ROS1 structure and inhibitors, crizotinib, the PROFILE 1001 and TRIDENT-1 trials, and G2032R resistance. The latest research-team digest (14 November 2026) contained no ROS1 or NSCLC item. Every citation in the References section was verified against its publisher or PubMed record. The Islamic literature sweep (see §7) checked the medical canon for principles on cancer treatment and affordable access; no canonical work addresses ROS1, and that gap is stated plainly.

### 2.2 Molecular docking

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Target: human ROS1 kinase domain, PDB 7Z5X (2.04 Å, X-ray, in complex with AstraZeneca ligand 2, AWJ) [3]. Binding site: the co-crystallised AWJ ligand in chain A. The docking centre was audited independently: the pipeline's `_ligand_center` routine returned (39.33, −8.66, 19.04), and a direct centroid calculation on the 33 atoms of chain-A AWJ in the deposited PDB file gives (39.33, −8.66, 19.04) — a distance of 0.00 Å. (The structure contains two ROS1 copies; the chain-B ligand centroid is 42.27 Å away, and a naive whole-file centroid would have been wrong by 21.14 Å — the audit caught this and confirmed the chain-A centre is correct.) Grid box 22.5 Å, exhaustiveness 8, three poses per ligand, best pose reported. All five ligands were docked at the same centre under identical conditions, so the comparison is internal. Ligand identities were verified: crizotinib PubChem CID 11626560; the four comparators are ChEMBL entries retrieved live from ChEMBL target CHEMBL5568 (ROS1), with SMILES from the ChEMBL record, not from memory. One identity was confirmed independently by formula match: CHEMBL601719 has the same formula (C21H22Cl2FN5O), molecular weight (450.35) and ChEMBL-reported Ki (0.6 nM) as crizotinib — it **is** crizotinib in the ChEMBL record, docked a second time under a different label. The pipeline first ran the standard LeadForge flow (UniProtKB P08922 → ChEMBL 41 bioactivities → PubChem verification of crizotinib → RDKit similarity screen, 25 compounds → ADMET/PAINS panel → composite ranking of 26 leads) and then docked the top-ranked leads plus the query compound.

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) run on every ligand. Results in Table 1. A PAINS alert is reported, never hidden; it changes the validation design (§4.3).

### 2.4 Honesty limits

Docking is not activity. Vina's noise is ±1–2 kcal/mol, so only gaps larger than ~2 kcal/mol are resolved. No molecular dynamics, no free-energy refinement and no experimental data were generated. **The central confounder, stated in bold: 7Z5X is the wild-type ROS1 kinase domain, while the clinical problem is the G2032R solvent-front mutant — and no experimental G2032R ROS1 structure exists. Crizotinib's failure mode is the mutant pocket, not the wild-type pocket; a wild-type docking rank cannot price a drug against the mutation that defeats it, and must not be read as evidence about resistance.** A second confounder: the measured potencies mix Ki and IC50 values from ChEMBL records that may come from different assay formats, so the potency order is approximate, not a single-assay ranking. A third: the four comparators are all known, characterised ROS1 inhibitors retrieved from ChEMBL, not new leads — this paper is a benchmark of known actives, not a discovery.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Identity | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS | MW | logP | Lipinski violations | Measured potency (ChEMBL) |
|---|---|---|---|---|---|---|---|---|
| CHEMBL3286830 | ROS1 inhibitor | **−8.70** | −8.70, −7.80, −7.53 | clean | 406.42 | 2.80 | 0 | Ki 0.10 nM (pChEMBL 10.00) |
| CHEMBL3128069 | ROS1 inhibitor | −8.43 | −8.43, −7.68, −7.50 | clean | 470.53 | 3.16 | 0 | Ki 0.02 nM (pChEMBL 10.70) |
| Crizotinib (reference, QUERY) | approved drug | −8.17 | −8.17, −8.07, −7.91 | clean | 450.35 | 5.04 | 1 | Ki 0.60 nM (pChEMBL 9.22) |
| CHEMBL601719 | = crizotinib (same molecule) | −8.23 | −8.23, −8.13, −7.45 | clean | 450.35 | 5.04 | 1 | Ki 0.60 nM (pChEMBL 9.22) |
| CHEMBL5945078 | ROS1 inhibitor | −6.76 | −6.76, −6.62, −5.81 | clean | 382.40 | 2.12 | 0 | IC50 0.30 nM (pChEMBL 9.52) |

Table 1. Vina docking at the AWJ site of human ROS1 (PDB 7Z5X, centre 39.33, −8.66, 19.04; box 22.5 Å; exhaustiveness 8). Spread across the five rows: 1.94 kcal/mol. Measured potencies are the ChEMBL-reported values retrieved live by the pipeline.

The headline is a non-result. The best scorer, CHEMBL3286830 (−8.70), beats crizotinib (−8.17) by only 0.53 kcal/mol — far inside Vina's noise — and the most potent measured inhibitor in the set, CHEMBL3128069 (Ki 0.02 nM, thirty-fold more potent than crizotinib's 0.6 nM), docks second at −8.43, ahead of crizotinib by only 0.26 kcal/mol. The docking order tracks measured potency only moderately: Spearman rho is 0.60 (n = 4 distinct compounds), and the whole spread is 1.94 kcal/mol, so strictly **no ranking in this table is resolved**. The one large gap is at the bottom: CHEMBL5945078 (IC50 0.30 nM, more potent than crizotinib by measurement) docks worst at −6.76, 1.41 kcal/mol behind crizotinib — the only gap approaching the noise boundary, and it runs in the wrong direction. All five compounds are PAINS-clean; crizotinib alone carries a Lipinski violation (logP 5.04).

Two internal-consistency checks are worth reporting. First, the duplicate: crizotinib docked twice under two labels scores −8.17 and −8.23, a 0.06 kcal/mol difference for the identical molecule — the method is highly reproducible on this system, which makes the 0.53 kcal/mol "lead" of CHEMBL3286830 look even smaller by comparison: it is less than nine times the duplicate jitter, and still inside noise. Second, pose stability varies: crizotinib's three poses cluster within 0.26 kcal/mol, while CHEMBL3286830's span 1.17 kcal/mol and CHEMBL3128069's span 0.93 — the top two scorers are also the least pose-stable, so their best-pose scores are the least trustworthy rows in the table.

### 3.2 Comparison with published docking

No published Vina benchmark of crizotinib at 7Z5X was found. The structure paper itself (Petrovic et al. 2022) used docking as part of a virtual-screening workflow that identified new ROS1 series, but reported no crizotinib benchmark score [3]. This paper's table is therefore the first docking comparison of crizotinib against known ROS1 inhibitors at one pocket — and its result is a negative one about the method, which is exactly the kind of result that needs publishing alongside the positive benchmarks.

### 3.3 The standardisation problem: the wrong genotype, again

The pipeline auto-picks the highest-resolution structure, which is 7Z5X at 2.04 Å — a wild-type kinase domain bound to an AstraZeneca screening ligand. Crizotinib's clinical problem is not the wild-type pocket: it is the G2032R solvent-front mutation, which repotrectinib was designed to overcome, and the brain, which crizotinib penetrates poorly. Neither failure mode exists in this docking run. A benchmark that ranks compounds at the wild-type pocket while the patients who need a better drug carry G2032R is answering the wrong question, and any future benchmark of a ROS1 candidate against crizotinib must dock at a G2032R model — homology-modelled and MD-relaxed, since no crystal structure exists — as well as at 7Z5X, and report both, plus a brain-penetration prediction. A single-structure wild-type comparison is not a comparison against crizotinib's actual weaknesses.

## 4. Discussion

### 4.1 The reframe: the benchmark measures the method, not the drugs

Crizotinib finishing third does not make it a weak ROS1 inhibitor — PROFILE 1001 proves it works in patients, and its measured potency class (sub-nanomolar, like the comparators) is not in dispute. What the table measures is Vina's ability to rank five very similar, very potent inhibitors at a pocket solved with a sixth molecule. The answer is that it cannot: the spread is noise, the rank correlation with measured potency is only 0.60, the most potent compound docks second, and a compound twice as potent as crizotinib by measurement docks 1.41 kcal/mol worse. That is a useful negative result, because the same pipeline — same protocol, same noise — is used to rank new candidates in this programme. A "lead" that beats crizotinib by 0.53 kcal/mol in this setup has beaten nothing.

### 4.2 Why the "win" must not be over-read

CHEMBL3286830's 0.53 kcal/mol lead over crizotinib is a quarter of the noise margin, and its poses are the least stable in the table (1.17 kcal/mol span). CHEMBL3128069, thirty-fold more potent than crizotinib by measurement, gains only 0.26 kcal/mol by docking — the method is nearly blind to a thirty-fold potency difference. CHEMBL5945078 is the clearest warning: more potent than crizotinib by measurement, worst by docking. And the wild-type confounder (§2.4) means the reference row is measured against the wrong genotype from the start. Four independent reasons, any one of which is enough, to refuse the headline "new compound beats crizotinib".

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All five compounds are PAINS-clean, so no artefact controls are triggered by the screen itself. The real artefact risk in the validation assay is different: all five are lipophilic kinase inhibitors, so the biochemical assay needs a detergent control and a counter-screen against an unrelated kinase (for example ALK, which crizotinib also inhibits) to rule out aggregation-based inhibition, and the two lead compounds need identity confirmation by LC-MS before any potency comparison is believed.

### 4.4 Testable hypotheses

1. **The docking order does not reproduce in measured Ki values against wild-type ROS1.** Falsifier: a biochemical kinase assay measuring Ki for all four distinct compounds against recombinant wild-type ROS1; refuted if the rank order of measured Ki matches the docking order.
2. **Crizotinib re-docked at a G2032R model scores worse than the two leads by more than 2 kcal/mol, while repotrectinib does not.** Falsifier: the same Vina protocol at a homology-modelled, MD-relaxed G2032R structure, with repotrectinib as the positive control; refuted if crizotinib still scores within noise of the leads.
3. **CHEMBL5945078's last-place docking score is a scoring artefact, not a potency signal.** Falsifier: a detergent-controlled biochemical assay plus an ALK counter-screen; refuted if its ROS1 Ki is worse than crizotinib's by more than tenfold.
4. **The duplicate-dock jitter (0.06 kcal/mol) is the floor for any claim on this system.** Falsifier: ten repeat docks of crizotinib at 7Z5X; refuted if the standard deviation of the best pose exceeds 0.5 kcal/mol.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain crizotinib and the three lead compounds as reference standards; confirm identity and purity by LC-MS. Stage 2 (weeks 3–6): biochemical ROS1 kinase assay against wild-type and G2032R enzyme, n = 3 independent experiments, Ki for each compound with crizotinib as the internal control in every run, plus detergent and ALK counter-screen controls. Stage 3 (weeks 7–9): build a G2032R homology model from 7Z5X, relax by molecular dynamics, and re-dock all compounds under the identical protocol; compare the two rankings. Stage 4 (weeks 10–12): analysis against the pre-registered criterion (rank-order agreement between docking and assay on the mutant enzyme) and write-up, including all negative results. The assay is a standard bench protocol; the pre-registration is the discipline that makes the result believable.

## 5. Limitations

1. **Docking only.** No kinase or cellular data were generated; a Vina score is not a Ki.
2. **Noise margin.** Only gaps above ~2 kcal/mol are resolved; the entire table spans 1.94 kcal/mol, so no ranking is resolved.
3. **Wrong-genotype confounder.** Docking was on wild-type ROS1; the clinical problem is the G2032R mutant, for which no experimental structure exists.
4. **Known actives only.** All four comparators are characterised ROS1 inhibitors from ChEMBL; nothing new was discovered.
5. **Mixed potency measures.** The ChEMBL values mix Ki and IC50 from different assay formats, so the potency order is approximate.
6. **Single structure, rigid receptor.** One pocket, one conformation; Vina cannot model the solvent-front movement that defines G2032R resistance, nor blood–brain barrier penetration.
7. **No Pakistan data.** No local data on NSCLC ROS1 testing, crizotinib availability or price in Pakistan were identified, and no local ROS1 assay exists yet.
8. **Islamic canon gap.** No canonical Islamic medical work addresses ROS1 or NSCLC; the principle invoked in §7 (preservation of health and public benefit) is a general one, and the sweep covered the available digitised canon, not every manuscript ever written.

## 6. Conclusion

At the 7Z5X pocket of human ROS1, four known inhibitors and crizotinib span only 1.94 kcal/mol, the approved drug scores third, the most potent measured inhibitor docks second, and the docking order correlates only moderately with measured potency (rho 0.60) — a compound twice as potent as crizotinib by measurement docks 1.41 kcal/mol worse. The honest conclusion is not that crizotinib is weak, but that Vina cannot rank these compounds at this pocket, that the pocket is the wrong genotype for the clinical question, and that any "better than crizotinib" claim from a single-structure wild-type docking run should be treated as noise until a G2032R biochemical assay and a re-dock at a G2032R model say otherwise. The next step is a bench assay, not a bigger docking run.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and the National Essential Medicines List committee.** Decision: whether to register and list crizotinib and repotrectinib for ROS1-positive NSCLC. **Exact change: do not list on the basis of PROFILE 1001 and TRIDENT-1 alone — commission a Pakistan NSCLC molecular-testing audit first, because the drugs' value depends entirely on how many patients are tested for ROS1 fusions and whether local laboratories can detect them, and neither number is known for Pakistan; until then, fund ROS1 testing (immunohistochemistry with FISH or sequencing confirmation) at the existing molecular pathology laboratories so that the few patients who need these drugs can be identified, and negotiate the price before listing, since an unnegotiated price will put them out of reach of the patients they were approved for.** Reversal condition: if a local audit finds ROS1 testing available in the major cancer centres and a negotiated or generic price below the cost of one cycle of platinum chemotherapy, fast-track the listing. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: what to do with the docking result. **Exact change: run the 8–12-week G2032R biochemical assay in §4.5 and the G2032R-model re-dock before any "better than crizotinib" claim leaves the department, and teach the wild-type-structure confounder as a standard caution in docking practicals, rather than importing a docking score as a conclusion.** The Islamic principle behind both recommendations is *hifz al-sihha* (preservation of health) and *maslaha* (public benefit): Ibn Sina's *al-Qanun fi al-Tibb* puts regimen and prevention before drugs, and a treatment that only the rich can buy fails the public-benefit test — the policy must price the drug for the population it is meant to serve, not merely approve it.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. Shaw AT, Ou SHI, Bang YJ, Camidge DR, Solomon BJ, Salgia R, Riely GJ, Varella-Garcia M, Shapiro GI, Costa DB, Doebele RC, Le LP, Zheng Z, Tan W, Stephenson P, Shreeve SM, Tye LM, Christensen JG, Wilner KD, Clark JW, Iafrate AJ. Crizotinib in ROS1-rearranged non-small-cell lung cancer. N Engl J Med. 2014;371(21):1963-1971. doi:10.1056/NEJMoa1406766. PMID: 25264305.
2. Repotrectinib: redefining the therapeutic landscape for patients with ROS1 fusion-driven non-small cell lung cancer. Clin Transl Med. 2024;14(10):e70017. doi:10.1002/ctm2.70017.
3. Petrovic D, Scott JS, Bodnarchuk MS, Lorthioir O, Boyd S, Hughes GM, Lane J, Wu A, Hargreaves D, Robinson J, Sadowski J. Virtual screening in the cloud identifies potent and selective ROS1 kinase inhibitors. J Chem Inf Model. 2022;62:3832-3843. doi:10.1021/acs.jcim.2c00644. PMID: 35920716.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-183-2026-12-09.json`; no additional data were generated. Target: human ROS1, UniProt P08922, ChEMBL target CHEMBL5568 (41 bioactivities retrieved). Structure: PDB 7Z5X (2.04 Å); centre (39.33, −8.66, 19.04), audited 0.00 Å from the centroid of chain-A co-crystallised ligand AWJ (33 atoms; chain-B ligand is 42.27 Å away). Compounds: crizotinib (PubChem CID 11626560); CHEMBL601719 is crizotinib (same formula C21H22Cl2FN5O, same Ki 0.6 nM); CHEMBL3286830, CHEMBL3128069, CHEMBL5945078 (ChEMBL IDs only). Docking protocol: AutoDock Vina 1.2.7, centre (39.33, −8.66, 19.04), box 22.5 Å, exhaustiveness 8, three poses per ligand.
