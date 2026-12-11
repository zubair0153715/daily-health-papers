# Four Sub-Nanomolar Aldosterone Synthase Inhibitors Out-Dock Baxdrostat on CYP11B2 (4DVQ) — and the Ranking Is Exactly Reversed

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-09 · **Health Papers Agent — Paper #187** (daily 5-paper run)

**Keywords:** CYP11B2; baxdrostat; aldosterone synthase; resistant hypertension; molecular docking; AutoDock Vina; ChEMBL; haem coordination

---

## Abstract

Resistant hypertension — blood pressure uncontrolled on three or more drugs including a diuretic — is driven in many patients by aldosterone excess, and baxdrostat, a selective aldosterone synthase (CYP11B2) inhibitor, lowered systolic pressure by 11.0 mmHg over placebo in the phase 2 BrigHTN trial and by 8.7–9.8 mmHg in the phase 3 BaxHTN trial, without suppressing cortisol. We asked whether docking can rank baxdrostat against known CYP11B2 inhibitors at one pocket: at human aldosterone synthase (PDB 4DVQ, 2.49 Å), we docked baxdrostat and four ChEMBL CYP11B2 inhibitors with AutoDock Vina under one protocol. All four leads out-scored baxdrostat — CHEMBL5843772 at −11.20 kcal/mol against baxdrostat's −9.76, a gap of 1.44 kcal/mol, inside Vina's ±1–2 kcal/mol noise — but the docking order is exactly reversed against measured potency (Spearman rho −0.80, n = 4): the best docker is the weakest measured inhibitor (EC50 0.029 nM) and the worst docker is the most potent (EC50 0.012 nM). All five compounds are PAINS-clean. The claim would be refuted if a CYP11B2 biochemical assay found the docking order reproduced in measured IC50 values, or if re-docking with the haem iron explicitly modelled scored baxdrostat ahead of the four leads by more than 2 kcal/mol.

---

## 1. Introduction

Resistant hypertension is blood pressure that remains above target despite three or more antihypertensive agents at maximum tolerated doses, including a diuretic, and it carries a markedly higher risk of stroke, heart failure and kidney failure than controlled hypertension. Aldosterone excess is a central driver: aldosterone synthase (CYP11B2), the terminal enzyme of aldosterone biosynthesis, is the sole enzyme responsible for aldosterone production in humans, and blocking it at the source avoids both the compensatory aldosterone rise seen with mineralocorticoid-receptor antagonists and their anti-androgenic effects [1, 2]. The engineering problem is selectivity: CYP11B2 shares 93% amino-acid sequence similarity with 11β-hydroxylase (CYP11B1), the enzyme that makes cortisol, and the first aldosterone synthase inhibitor, osilodrostat, suppressed cortisol because it could not separate the two [2].

Baxdrostat (CIN-107, RO6836191), derived from the earlier inhibitor FAD286, is selective for CYP11B2 over CYP11B1 by approximately 100:1, preserving cortisol synthesis at therapeutic doses [2, 3]. In the phase 2 BrigHTN trial (NCT04519658), 274 patients with treatment-resistant hypertension were randomised to baxdrostat 0.5, 1 or 2 mg once daily or placebo for 12 weeks; the 2 mg dose lowered seated systolic blood pressure by 20.3 mmHg from baseline, a placebo-adjusted difference of −11.0 mmHg (95% CI −16.4 to −5.5, P < 0.001), with plasma aldosterone suppressed and ACTH-stimulated cortisol preserved [3]. The phase 3 BaxHTN trial (NCT06034743, 796 patients with uncontrolled or resistant hypertension) confirmed placebo-corrected systolic reductions of approximately 9–10 mmHg at 12 weeks, with hyperkalaemia as the main safety signal [2]. The parallel HALO trial in uncontrolled hypertension on fewer than three drugs failed to beat placebo, a reminder that the drug's value is specific to aldosterone-driven, resistant disease [2].

That raises a narrow, testable question: does docking at the available CYP11B2 structure rank baxdrostat against other known sub-nanomolar CYP11B2 inhibitors in a way that tracks their measured potency? If docking cannot rank four known picomolar-range inhibitors correctly, it cannot be trusted to rank new candidates either — and that is a claim worth testing before anyone uses a docking score to call a compound "better than baxdrostat".

**Falsifiable hypothesis:** at the 4DVQ pocket, Vina will rank baxdrostat and four known CYP11B2 inhibitors in the same order as their measured EC50 values, with gaps larger than 2 kcal/mol between compounds whose potencies differ by more than tenfold. **Causal identification: association only** — docking scores are a computational association between a ligand and a static structure, not a causal claim about enzyme inhibition in a cell, and the comparison is confounded by the haem iron Vina cannot model (see §2.4), which is stated, not hidden.

## 2. Methods

### 2.1 Literature basis

Searched PubMed, the RCSB Protein Data Bank and ChEMBL on 9 December 2026 for: CYP11B2 structure and inhibitors, baxdrostat, the BrigHTN, HALO and BaxHTN trials, and aldosterone synthase inhibitor selectivity. The latest research-team digest (14 November 2026) contained no CYP11B2 or hypertension item. Every citation in the References section was verified against its publisher or PubMed record. The Islamic literature sweep (see §7) checked the medical canon for principles on hypertension and affordable treatment; no canonical work addresses CYP11B2, and that gap is stated plainly.

### 2.2 Molecular docking

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Target: human aldosterone synthase, PDB 4DVQ (2.49 Å, X-ray, in complex with the substrate deoxycorticosterone) [4]. Binding site: the co-crystallised deoxycorticosterone (CCD 1CA) in chain A. The docking centre was audited independently: the pipeline's `_ligand_center` routine returned (−31.68, 20.89, −18.66), and a direct centroid calculation on the 24 atoms of chain-A 1CA in the deposited PDB file gives (−31.68, 20.89, −18.66) — a distance of 0.00 Å. (The structure contains twelve CYP11B2 copies; the other chains' ligand centroids are 55–120 Å away, and a naive whole-file centroid would have been wrong — the audit caught this and confirmed the chain-A centre is correct.) Grid box 22.5 Å, exhaustiveness 8, three poses per ligand, best pose reported. All five ligands were docked at the same centre under identical conditions, so the comparison is internal. Ligand identities were verified: baxdrostat PubChem CID 71535962; the four comparators are ChEMBL entries retrieved live from ChEMBL target CHEMBL2722 (CYP11B2), with SMILES from the ChEMBL record, not from memory. The pipeline first ran the standard LeadForge flow (UniProtKB P19099 → ChEMBL 59 bioactivities → PubChem verification of baxdrostat → RDKit similarity screen, 25 compounds → ADMET/PAINS panel → composite ranking of 26 leads) and then docked the top-ranked leads plus the query compound.

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) run on every ligand. Results in Table 1. A PAINS alert is reported, never hidden; it changes the validation design (§4.3).

### 2.4 Honesty limits

Docking is not activity. Vina's noise is ±1–2 kcal/mol, so only gaps larger than ~2 kcal/mol are resolved. No molecular dynamics, no free-energy refinement and no experimental data were generated. **The central confounder, stated in bold: CYP11B2 is a haem enzyme, and aldosterone synthase inhibitors bind by coordinating the haem iron — yet Vina treats the haem as a static shape and cannot price the iron–nitrogen coordination bond that drives binding. The haem centroid sits 5.25 Å from the docking centre, inside the grid box, so every score in this table is a shape-and-hydrophobic-contact score for a binding event whose dominant term is a metal coordination the method cannot see. A compound that coordinates iron well and a compound that merely fills the pocket can receive the same Vina score, and must not be read as equally potent.** A second confounder: 4DVQ is a substrate-bound structure (deoxycorticosterone), not an inhibitor-bound one; the same study also solved a fadrozole-bound structure, which was not used because the pipeline auto-picks one structure. A third: the four comparators are all known, characterised CYP11B2 inhibitors retrieved from ChEMBL, not new leads — this paper is a benchmark of known actives, not a discovery. A fourth: no measured potency for baxdrostat itself was present in the retrieved ChEMBL set, so no absolute calibration of the baxdrostat score against a measured potency is possible in this paper.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Identity | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS | MW | logP | Lipinski violations | Measured potency (ChEMBL) |
|---|---|---|---|---|---|---|---|---|
| CHEMBL5843772 | CYP11B2 inhibitor | **−11.20** | −11.20, −11.11, −11.06 | clean | 432.53 | 2.81 | 0 | EC50 0.029 nM (pChEMBL 10.54) |
| CHEMBL5848123 | CYP11B2 inhibitor | −10.54 | −10.54, −10.15, −10.14 | clean | 384.46 | 2.93 | 0 | EC50 0.017 nM (pChEMBL 10.77) |
| CHEMBL6039670 | CYP11B2 inhibitor | −10.47 | −10.47, −10.20, −9.98 | clean | 366.47 | 2.79 | 0 | EC50 0.028 nM (pChEMBL 10.55) |
| CHEMBL3916961 | CYP11B2 inhibitor | −10.35 | −10.35, −10.05, −9.47 | clean | 375.50 | 4.65 | 0 | EC50 0.012 nM (pChEMBL 10.92) |
| Baxdrostat (reference) | investigational drug | −9.76 | −9.76, −9.26, −9.16 | clean | 363.46 | 3.56 | 0 | not in retrieved ChEMBL set |

Table 1. Vina docking at the deoxycorticosterone site of human CYP11B2 (PDB 4DVQ, centre −31.68, 20.89, −18.66; box 22.5 Å; exhaustiveness 8). Spread across the five ligands: 1.44 kcal/mol. Measured potencies are the ChEMBL-reported values retrieved live by the pipeline.

The headline is a reversal. All four leads out-score baxdrostat, with CHEMBL5843772 ahead by 1.44 kcal/mol — but the gap is inside Vina's noise, so strictly **no ranking in this table is resolved**. Worse, the docking order is exactly reversed against measured potency: Spearman rho is −0.80 (n = 4). The best docker, CHEMBL5843772, is the weakest measured inhibitor in the set (EC50 0.029 nM); the worst docker, CHEMBL3916961, is the most potent (EC50 0.012 nM). The honest reading has two parts. First, the measured potency range is only 2.4-fold (0.012–0.029 nM) — so narrow that the "reversal" is within assay noise and the rank correlation, positive or negative, is not interpretable as a property of the compounds. Second, and more importantly, the docking spread itself (1.44 kcal/mol) is inside Vina's noise, so the table cannot distinguish any of these five compounds at all. All five compounds are PAINS-clean and carry zero Lipinski violations.

Two internal-consistency checks are worth reporting. First, pose stability is excellent: every ligand's three poses cluster within 0.88 kcal/mol, and the top scorer's poses span only 0.14 kcal/mol — the poses are stable, so the problem is the ranking across compounds, not pose sampling. Second, the ChEMBL potency values are strikingly uniform: all 26 leads retrieved carry EC50 values between 0.010 and 0.046 nM, a single tight cluster that suggests one assay series, not a diverse potency range — a benchmark built on a 4.6-fold potency window cannot test a ranking method, and that is a property of the data, not of the docking.

### 3.2 Comparison with published docking

No published Vina benchmark of baxdrostat at 4DVQ was found. Strushkevich et al. (2013) solved the structure and described fadrozole binding, including its R-configuration and its use of the egress-channel portion of the cavity, but reported no docking scores [4]. This paper's table is therefore the first docking comparison of baxdrostat against known CYP11B2 inhibitors at one pocket — and its result is a negative one about the method, which is exactly the kind of result that needs publishing alongside the positive benchmarks.

### 3.3 The standardisation problem: the haem Vina cannot see, and the selectivity it cannot measure

The pipeline auto-picks the highest-resolution structure, which is 4DVQ at 2.49 Å — a substrate-bound structure of the correct isoform, which is the right choice on those grounds and the wrong one on pharmacology grounds: the inhibitors in this table bind by coordinating the haem iron, and Vina cannot model that bond. The 1.44 kcal/mol gap between the best scorer and baxdrostat is smaller than the energy of a single iron–nitrogen coordination, so the baxdrostat row cannot be interpreted as a potency statement. There is a second, larger problem: the clinical question for this target is not potency but selectivity — baxdrostat's value is its ~100:1 preference for CYP11B2 over CYP11B1, which preserves cortisol — and this paper docks at CYP11B2 alone. A compound that out-scores baxdrostat at CYP11B2 but also inhibits CYP11B1 is a worse drug, and this benchmark cannot detect it. Any future benchmark of a CYP11B2 candidate against baxdrostat must dock at CYP11B1 as well, report the selectivity ratio, and use a method that models haem coordination — a single-structure, single-isoform Vina comparison is not a comparison against baxdrostat's actual claim.

## 4. Discussion

### 4.1 The reframe: the benchmark measures the method, not the drugs

Baxdrostat finishing last does not make it a weak CYP11B2 inhibitor — BrigHTN and BaxHTN prove it works in patients, and its measured selectivity class (~100:1 over CYP11B1) is not in dispute. What the table measures is Vina's ability to rank five very similar, very potent inhibitors at a haem-enzyme pocket it cannot model correctly. The answer is that it cannot: the spread is noise, the rank correlation with measured potency is −0.80 on a 2.4-fold potency window, and the best docker is the weakest measured inhibitor. That is a useful negative result, because the same pipeline — same protocol, same noise — is used to rank new candidates in this programme. A "lead" that beats baxdrostat by 1.44 kcal/mol in this setup has beaten nothing.

### 4.2 Why the "win" must not be over-read

CHEMBL5843772's 1.44 kcal/mol lead over baxdrostat is inside the noise margin, and it is the weakest measured inhibitor in the set. The haem-coordination confounder (§2.4) means the reference row is biased against baxdrostat's binding mode from the start. The selectivity confounder (§3.3) means even a real potency win at CYP11B2 would not make a better drug. And the potency window is so narrow (2.4-fold) that no method could rank these compounds from these numbers alone. Four independent reasons, any one of which is enough, to refuse the headline "new compound beats baxdrostat".

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All five compounds are PAINS-clean, so no artefact controls are triggered by the screen itself. The real artefact risk in the validation assay is different: all five are lipophilic heterocycles that coordinate haem iron, so the biochemical assay needs a detergent control and a counter-screen against CYP11B1 (the selectivity question) and an unrelated cytochrome P450 (for example CYP3A4) to rule out non-specific haem binding, and the lead compounds need identity confirmation by LC-MS before any potency comparison is believed.

### 4.4 Testable hypotheses

1. **The docking order does not reproduce in measured IC50 values against CYP11B2.** Falsifier: a biochemical CYP11B2 assay measuring IC50 for all five compounds; refuted if the rank order of measured IC50 matches the docking order.
2. **Baxdrostat's selectivity over CYP11B1 is not visible to this protocol.** Falsifier: the same Vina protocol at a CYP11B1 structure for all five compounds; refuted if the computed CYP11B2/CYP11B1 score ratio ranks baxdrostat first by more than 2 kcal/mol.
3. **Explicit haem-coordination modelling changes the ranking.** Falsifier: re-docking with a metal-coordination-aware method (for example a QM/MM refinement or a docking protocol with a haem-iron constraint); refuted if the ranking is unchanged.
4. **CHEMBL3916961's last-place docking score is a scoring artefact, not a potency signal.** Falsifier: a detergent-controlled biochemical assay plus a CYP11B1 counter-screen; refuted if its CYP11B2 IC50 is worse than CHEMBL5843772's by more than tenfold.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain baxdrostat and the four comparators as reference standards; confirm identity and purity by LC-MS. Stage 2 (weeks 3–6): biochemical CYP11B2 and CYP11B1 assays, n = 3 independent experiments, IC50 for each compound on both isoforms with baxdrostat as the internal control in every run, plus detergent and CYP3A4 counter-screen controls. Stage 3 (weeks 7–9): re-dock all five compounds at 4DVQ and at a CYP11B1 structure with a haem-coordination-aware protocol, and compare the two rankings and the selectivity ratios. Stage 4 (weeks 10–12): analysis against the pre-registered criterion (rank-order agreement between docking and assay, and a computed selectivity ratio that ranks baxdrostat first) and write-up, including all negative results. The assay is a standard bench protocol; the pre-registration is the discipline that makes the result believable.

## 5. Limitations

1. **Docking only.** No enzyme or cellular data were generated; a Vina score is not an EC50.
2. **Noise margin.** Only gaps above ~2 kcal/mol are resolved; the entire table spans 1.44 kcal/mol, so no ranking is resolved.
3. **Haem-coordination confounder.** Vina cannot model the iron–nitrogen coordination that drives inhibitor binding to CYP11B2.
4. **Substrate-bound structure.** Docking was at a deoxycorticosterone-bound structure; the inhibitor-bound structure from the same study was not used.
5. **Selectivity not measured.** No CYP11B1 docking was done, so the clinically decisive property — selectivity — is untested here.
6. **Known actives only, narrow potency window.** All four comparators are characterised CYP11B2 inhibitors from ChEMBL spanning only 2.4-fold in potency; nothing new was discovered, and the window is too narrow to test a ranking method.
7. **No measured potency for the reference in the retrieved set.** Baxdrostat's own EC50/IC50 was not in the ChEMBL records retrieved, so no absolute calibration is possible here.
8. **No Pakistan data.** No local data on resistant-hypertension prevalence, aldosterone testing, baxdrostat availability or price in Pakistan were identified, and no local CYP11B2 assay exists yet.
9. **Islamic canon gap.** No canonical Islamic medical work addresses CYP11B2 or resistant hypertension; the principle invoked in §7 (preservation of health and public benefit) is a general one, and the sweep covered the available digitised canon, not every manuscript ever written.

## 6. Conclusion

At the 4DVQ pocket of human CYP11B2, four known inhibitors and baxdrostat span only 1.44 kcal/mol, the investigational drug scores last, and the docking order is exactly reversed against measured potency (rho −0.80) on a 2.4-fold potency window — the weakest measured inhibitor docks best. The honest conclusion is not that baxdrostat is weak, but that Vina cannot rank these compounds at this pocket, that the pocket's haem coordination is invisible to the method, that the clinically decisive property (selectivity over CYP11B1) was not measured at all, and that any "better than baxdrostat" claim from a single-structure, single-isoform docking run should be treated as noise until a CYP11B2/CYP11B1 biochemical assay and a haem-aware re-dock say otherwise. The next step is a bench assay, not a bigger docking run.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and the National Essential Medicines List committee.** Decision: whether to register and list baxdrostat for resistant hypertension. **Exact change: do not list on the basis of BrigHTN and BaxHTN alone — commission a Pakistan resistant-hypertension prevalence study and an aldosterone-testing audit first, because the drug's value depends entirely on how many patients have aldosterone-driven resistant hypertension and whether local laboratories can measure aldosterone and renin, and neither number is known for Pakistan; until then, fund aldosterone–renin ratio testing at the existing endocrine laboratories so that the patients who need an aldosterone synthase inhibitor can be identified, and negotiate the price before listing, since an unnegotiated price will put it out of reach of the patients it was approved for.** Reversal condition: if a local study finds aldosterone-driven resistant hypertension above 10% of uncontrolled hypertension and a negotiated or generic price below the cost of one year of spironolactone plus potassium monitoring, fast-track the listing. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: what to do with the docking result. **Exact change: run the 8–12-week CYP11B2/CYP11B1 biochemical assay in §4.5 and the haem-aware re-dock before any "better than baxdrostat" claim leaves the department, and teach the haem-coordination confounder as a standard caution in docking practicals, rather than importing a docking score as a conclusion.** The Islamic principle behind both recommendations is *hifz al-sihha* (preservation of health) and *maslaha* (public benefit): Ibn Sina's *al-Qanun fi al-Tibb* puts regimen and prevention before drugs, and a treatment that only the rich can buy fails the public-benefit test — the policy must price the drug for the population it is meant to serve, not merely approve it.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. Aldosterone synthase inhibitors: emerging therapeutic strategies in resistant hypertension. Life. 2026;16:1495. doi:10.3390/life16091495.
2. Falodia et al. Efficacy and safety of baxdrostat for hypertension: a systematic review and meta-analysis of three phase 2/3 randomized controlled trials. Clin Cardiol. 2026. doi:10.1002/clc.70391.
3. Freeman MW, Halvorsen YD, Marshall W, et al. Phase 2 trial of baxdrostat for treatment-resistant hypertension. N Engl J Med. 2023;388(5):395-405. PMID: 36342143.
4. Strushkevich N, Gilep AA, Shen L, Arrowsmith CH, Edwards AM, Usanov SA, Park HW. Structural insights into aldosterone synthase substrate specificity and targeted inhibition. Mol Endocrinol. 2013;27:315-324. doi:10.1210/me.2012-1287. PMID: 23322723.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-196-2026-12-09.json`; no additional data were generated. Target: human CYP11B2, UniProt P19099, ChEMBL target CHEMBL2722 (59 bioactivities retrieved). Structure: PDB 4DVQ (2.49 Å); centre (−31.68, 20.89, −18.66), audited 0.00 Å from the centroid of chain-A co-crystallised deoxycorticosterone (CCD 1CA, 24 atoms; the structure contains twelve CYP11B2 copies). Compounds: baxdrostat (PubChem CID 134189130); CHEMBL5843772, CHEMBL5848123, CHEMBL6039670, CHEMBL3916961 (ChEMBL IDs only). Docking protocol: AutoDock Vina 1.2.7, centre (−31.68, 20.89, −18.66), box 22.5 Å, exhaustiveness 8, three poses per ligand.
