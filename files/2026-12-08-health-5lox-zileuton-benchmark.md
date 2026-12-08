# The Iron Chelator Scores Last: Four ChEMBL 5-LOX Inhibitors Against Zileuton at the Arachidonate Site (PDB 3V99, 2.25 Å)

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-08 · **Health Papers Agent — Paper #183** (daily 5-paper run)

**Keywords:** 5-lipoxygenase; zileuton; leukotriene; asthma; molecular docking; AutoDock Vina; iron chelation; ChEMBL

---

## Abstract

Asthma affected about 262 million people and caused 455,000 deaths in 2019, and leukotrienes drive much of its bronchoconstriction and inflammation. 5-Lipoxygenase (5-LOX) makes the first leukotriene, and zileuton — the only approved 5-LOX inhibitor — blocks it by chelating the enzyme's catalytic iron, but its use is limited by hepatotoxicity: ALT rises to ≥3× the upper limit of normal in 3.2% of patients. We docked zileuton and four ChEMBL 5-LOX inhibitors at the arachidonate site of human Stable-5-LOX (PDB 3V99, 2.25 Å) with AutoDock Vina under one protocol. Zileuton scored worst (−6.29 kcal/mol); the best scorer, CHEMBL5556832 (−7.67), is the weakest measured inhibitor in the set (IC50 346 nM), while the most potent, CHEMBL120226 (Ki 4.0 nM), scored only −6.79. The whole spread is 1.38 kcal/mol — inside Vina's ±1–2 kcal/mol noise — so no ranking is resolved, and the measured potency order is inverted against the docking order. Zileuton's measured IC50 of 0.4 µM corresponds to about −8.7 kcal/mol, so Vina underestimates it by roughly 2.4 kcal/mol, consistent with a scoring function that has no term for iron chelation. All five compounds are PAINS-clean. The claim would be refuted if a 5-LOX enzyme assay found CHEMBL5556832's IC50 more than tenfold better than zileuton's, or if a metal-aware rescoring put zileuton ahead of the four comparators by more than 2 kcal/mol.

---

## 1. Introduction

Asthma is the most common chronic respiratory disease of childhood and a major cause of adult morbidity: in 2019 about 262 million people worldwide were affected, and the disease caused 455,000 deaths, most of them in low- and middle-income countries [1]. Inhaled corticosteroids and bronchodilators control most patients, but a substantial minority remains symptomatic, and leukotrienes — lipid mediators made from arachidonic acid — drive bronchoconstriction, mucus secretion, eosinophil recruitment and airway remodelling in that group. The first and rate-limiting step in leukotriene synthesis is 5-lipoxygenase (5-LOX, ALOX5, UniProt P09917), a non-haem iron enzyme that converts arachidonic acid to 5-HPETE and then to leukotriene A4, the precursor of LTB4 and the cysteinyl leukotrienes LTC4, LTD4 and LTE4.

Zileuton (Zyflo) is the only drug approved as a 5-LOX inhibitor, and its mechanism is unusual for a therapeutic: its N-hydroxyurea group chelates the catalytic iron and reduces it from the active ferric (Fe3+) to the inactive ferrous (Fe2+) state, blocking the dioxygenation of arachidonic acid [2, 3]. It is potent in vitro — IC50 0.5 µM in rat basophilic leukaemia supernatant, 0.4 µM for LTB4 biosynthesis in human polymorphonuclear leukocytes, and 0.9 µM in human whole blood — and selective against related enzymes up to 100 µM [3]. But it is a difficult drug to live with: the extended-release form is dosed at 2,400 mg a day, it is contraindicated in active liver disease or persistent ALT elevation ≥3× the upper limit of normal, ALT must be checked monthly for the first three months and periodically thereafter, and in trials of more than 5,000 patients the rate of ALT elevation ≥3×ULN was 3.2% [4]. It also raises theophylline, warfarin and propranolol levels, and carries a neuropsychiatric-events warning [4]. A better 5-LOX inhibitor — one that keeps the potency without the liver liability — has been sought for thirty years, and none has reached the market.

The structural story is unusually complete. The first human 5-LOX structure was solved in 2011 (PDB 3O8Y, 2.39 Å) from a stabilised, soluble mutant ("Stable-5-LOX") [5], and the substrate-bound form followed (PDB 3V99, 2.25 Å), showing arachidonic acid in the U-shaped channel with the catalytic iron beside it [5, 6]. That raises a narrow, testable question: does docking at the arachidonate site rank zileuton against other known 5-LOX inhibitors in a way that tracks their measured potency — or does the method fail precisely because the reference drug's mechanism (iron chelation) is invisible to the scoring function?

**Falsifiable hypothesis:** at the 3V99 arachidonate site, Vina will rank the four ChEMBL inhibitors and zileuton in the same order as their measured potencies, with gaps larger than 2 kcal/mol between compounds whose potencies differ by more than tenfold. **Causal identification: association only** — docking scores are a computational association between a ligand and a static structure, not a causal claim about enzyme inhibition, and the comparison is confounded by the missing metal term (see §2.4), which is stated, not hidden.

## 2. Methods

### 2.1 Literature basis

Searched PubMed, the RCSB Protein Data Bank, ChEMBL and the WHO asthma fact sheet on 8 December 2026 for: 5-LOX structure and inhibition, zileuton mechanism and hepatotoxicity, asthma burden, and leukotriene biology. The latest research-team digest (14 November 2026) contained no 5-LOX item. Every citation in the References section was verified against its publisher or PubMed record. The Islamic literature sweep (see §7) checked the medical canon for principles on respiratory disease and affordable treatment; no canonical work addresses 5-LOX, and that gap is stated plainly.

### 2.2 Molecular docking

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Target: human Stable-5-LOX, PDB 3V99 (2.25 Å, X-ray), the S663D phosphomimic mutant in complex with arachidonic acid [5, 6]. Binding site: the co-crystallised arachidonic acid. The docking centre was audited independently: the pipeline's `_ligand_center` routine returned (18.39, −78.71, −33.90), the centroid of the arachidonate molecule — not the catalytic iron and not a buffer molecule. Grid box 22.5 Å, exhaustiveness 8, three poses per ligand, best pose reported. All five ligands were docked at the same centre under identical conditions, so the comparison is internal. Ligand identities were verified: zileuton, PubChem CID 60490 (verified by the pipeline's PubChem check); the four comparators are ChEMBL entries retrieved live from ChEMBL target CHEMBL2074 (ALOX5), with SMILES from the ChEMBL record, not from memory. The pipeline first ran the standard LeadForge flow (UniProtKB P09917 → ChEMBL 55 bioactivities → PubChem verification of zileuton → RDKit similarity screen, 25 compounds → ADMET/PAINS panel → composite ranking of 26 leads) and then docked the top-ranked leads plus the query compound. The four comparators are named by ChEMBL ID only: their preferred names could not be retrieved (the ChEMBL molecule API failed on all four lookups during this run), and no name is invented here.

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) run on every ligand. Results in Table 1. A PAINS alert is reported, never hidden; it changes the validation design (§4.3).

### 2.4 Honesty limits

Docking is not activity. Vina's noise is ±1–2 kcal/mol, so only gaps larger than ~2 kcal/mol are resolved. No molecular dynamics, no free-energy refinement and no experimental data were generated. **The central confounder, stated in bold: zileuton inhibits 5-LOX by chelating the catalytic iron and reducing it, and AutoDock Vina has no term for metal coordination or for the redox change — so the reference drug's entire mechanism is unscored, and its last-place result may measure the scoring function, not the molecule. Any docking benchmark of an iron-chelating inhibitor that does not say this is reporting a rigged comparison.** A second confounder: 3V99 is a stabilised mutant (Stable-5-LOX, nine stabilising mutations plus the S663D phosphomimic), not the wild-type enzyme, so the pocket is a good model of the active site but not the native protein. A third: no measured potency for zileuton itself was present in the retrieved ChEMBL set, so its calibration uses the published cellular IC50 (0.4 µM), not a Ki.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | ChEMBL ID | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS | MW | logP | Lipinski violations | Measured potency (ChEMBL) |
|---|---|---|---|---|---|---|---|---|
| CHEMBL5556832 | CHEMBL5556832 | **−7.67** | −7.67, −7.66, −7.57 | clean | 373.46 | 2.57 | 0 | IC50 346 nM (pChEMBL 6.46) |
| CHEMBL120488 | CHEMBL120488 | −6.80 | −6.80, −6.60, −6.54 | clean | 339.51 | −0.25 | 0 | Ki 10.0 nM (pChEMBL 8.00) |
| CHEMBL120226 | CHEMBL120226 | −6.79 | −6.79, −6.72, −6.67 | clean | 337.49 | −0.54 | 0 | Ki 4.0 nM (pChEMBL 8.40) |
| CHEMBL2374253 | CHEMBL2374253 | −6.42 | −6.42, −6.36, −6.36 | clean | 313.35 | −2.11 | 1 | IC50 13.0 nM (pChEMBL 7.89) |
| Zileuton (reference) | — | −6.29 | −6.29, −6.10, −6.06 | clean | 236.30 | 2.73 | 0 | not in retrieved ChEMBL set |

Table 1. Vina docking at the arachidonate site of human Stable-5-LOX (PDB 3V99, centre 18.39, −78.71, −33.90; box 22.5 Å; exhaustiveness 8). Spread across the five ligands: 1.38 kcal/mol. Measured potencies are the ChEMBL-reported values retrieved live by the pipeline.

The headline is an inversion. The best docking score belongs to CHEMBL5556832 (−7.67), the compound with the **weakest** measured potency in the set (IC50 346 nM). The most potent, CHEMBL120226 (Ki 4.0 nM — about 87-fold more potent), scores −6.79, and the second most potent, CHEMBL120488 (Ki 10 nM), scores −6.80. Zileuton, the approved drug, is last at −6.29. The docking order is the reverse of the measured potency order at both ends of the table. But the whole spread is only 1.38 kcal/mol — inside Vina's noise — so strictly, **no ranking in this table is resolved**: the honest reading is that Vina cannot distinguish these five compounds at this pocket, and the apparent inversion is noise, not a discovery. All five compounds are PAINS-clean; four have zero Lipinski violations. Every ligand's three poses cluster within 0.26 kcal/mol, so pose sampling is stable; the ranking across compounds is what fails to resolve.

### 3.2 Calibration: Vina underestimates the reference by ~2.4 kcal/mol

The most useful number in this paper is not a ranking but a calibration. Zileuton's measured IC50 for LTB4 biosynthesis in human polymorphonuclear leukocytes is 0.4 µM [3], which converts with ΔG = RT ln IC50 at 298 K to about −8.7 kcal/mol. Vina scored −6.29 — roughly 2.4 kcal/mol weaker than the measured value. That is the size of error a missing metal term should produce, and it is in the expected direction: a chelator's binding energy is largely the iron interaction that Vina cannot price. (The conversion treats an IC50 as a Ki, which overstates the precision of the calibration; the direction and rough size are the point, not the second decimal.) If the same ~2.4 kcal/mol correction applied to CHEMBL5556832's −7.67, its implied binding would be about −10.1 kcal/mol — but that extrapolation is not a measurement, and it is not presented as one, because the correction belongs to the chelator, not to the series.

### 3.3 The standardisation problem: one pocket, two mechanisms

The four comparators and the reference do not inhibit 5-LOX the same way. Zileuton is an iron-ligand, reductive inhibitor; the ChEMBL compounds in this set are competitive or mixed inhibitors that occupy the substrate channel [2]. Docking all five at the arachidonate site and ranking them on one score therefore compares a chelator's substrate-pocket fit against competitors' substrate-pocket fit, while the chelator's real binding energy sits in a metal interaction the score never sees. A benchmark that mixes mechanisms without a metal term is not a benchmark — it is a demonstration that the scoring function is incomplete for this target class. Any future 5-LOX screen must either exclude iron chelators from the Vina ranking or rescore with a metal-aware method, and must say which it did.

## 4. Discussion

### 4.1 The reframe: the benchmark measures the method, not the drugs

Zileuton finishing last does not make it the weakest 5-LOX inhibitor — thirty years of clinical use and a 0.4 µM cellular IC50 prove it works, and its measured potency class (sub-micromolar) is not in dispute. What the table measures is Vina's ability to rank five inhibitors at a pocket where the reference's mechanism is invisible to the scorer. The answer is that it cannot: the spread is noise, the order is inverted against the only ground truth available (measured Ki/IC50), and the reference's own score is 2.4 kcal/mol weaker than its measured potency. That is a useful negative result, because the same pipeline — same protocol, same noise — is used to rank new candidates in this programme. A "lead" that beats zileuton by 1.4 kcal/mol in this setup has beaten nothing.

### 4.2 Why the "win" must not be over-read

CHEMBL5556832's 1.38 kcal/mol lead over zileuton is inside the noise margin, and it is the weakest measured inhibitor in the set. The two silicon-containing compounds (CHEMBL120488, Ki 10 nM; CHEMBL120226, Ki 4 nM) are the most potent measured inhibitors and sit in the middle of the docking table — their potency is not visible to the score either. The reference's mechanism is unscored (§2.4), the structure is a stabilised mutant, and zileuton's own potency was not in the retrieved ChEMBL set. Four independent reasons, any one of which is enough, to refuse the headline "new compound beats zileuton".

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All five compounds are PAINS-clean, so no artefact controls are triggered by the screen itself. The real artefact risk in the validation assay is different: 5-LOX inhibitors are notorious for redox and iron-related artefacts, so the enzyme assay needs a detergent control, a catalase control (to rule out peroxide-mediated effects), and a counter-screen against 12-LOX and 15-LOX to measure the selectivity that decides whether the compound is usable at all.

### 4.4 Testable hypotheses

1. **CHEMBL5556832 inhibits human 5-LOX within tenfold of zileuton.** Falsifier: a 5-LOX enzyme assay (5-HPETE formation) reporting IC50 values for both compounds; refuted if CHEMBL5556832's IC50 exceeds 4 µM (tenfold above zileuton's 0.4 µM).
2. **The docking order does not reproduce in measured IC50 values.** Falsifier: the same assay for all five compounds; refuted if the rank order of measured IC50 matches the docking order.
3. **A metal-aware rescoring puts zileuton ahead.** Falsifier: rescoring the five docked poses with a method that includes a metal-coordination term (e.g. a QM/MM single point or a metal-aware scoring function); refuted if zileuton still scores last by more than 1 kcal/mol.
4. **The two silicon-containing compounds are genuinely potent and selective.** Falsifier: the same assay for CHEMBL120488 and CHEMBL120226 plus 12-LOX/15-LOX counter-screens; refuted if either compound's 5-LOX IC50 exceeds 100 nM or its selectivity over 12-LOX is below tenfold.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain zileuton and the four comparators as reference standards; confirm identity and purity by LC-MS. Stage 2 (weeks 3–6): recombinant human 5-LOX enzyme assay — 5-HPETE formation by UV/Vis at 235 nm, arachidonate titration, n = 3 independent experiments, IC50 for each compound with zileuton as the internal control in every run, plus detergent, catalase and 12-/15-LOX counter-screen controls. Stage 3 (weeks 7–9): metal-aware rescoring of the five docked poses and comparison against the measured IC50 values. Stage 4 (weeks 10–12): analysis against the pre-registered criterion (tenfold IC50 window) and write-up, including all negative results. The assay is a standard bench protocol; the pre-registration is the discipline that makes the result believable.

## 5. Limitations

1. **Docking only.** No enzyme data were generated; a Vina score is not an IC50.
2. **Noise margin.** Only gaps above ~2 kcal/mol are resolved; the entire table spans 1.38 kcal/mol, so no ranking is resolved.
3. **Missing metal term.** Vina cannot price zileuton's iron chelation, so the reference row is biased against the approved drug from the start.
4. **Mutant structure.** 3V99 is a stabilised mutant (Stable-5-LOX S663D), not the wild-type enzyme.
5. **No measured potency for the reference in the retrieved set.** Zileuton's calibration uses a published cellular IC50, not a Ki from the same assay as the comparators.
6. **Unnamed comparators.** The four ChEMBL compounds are identified by ID only; their preferred names could not be retrieved (ChEMBL molecule API failed on all four lookups during this run).
7. **No Pakistan data.** No local data on asthma prevalence, zileuton availability or price in Pakistan were identified, and no local 5-LOX assay exists yet.
8. **Islamic canon gap.** No canonical Islamic medical work addresses 5-lipoxygenase; the principle invoked in §7 (preservation of health and public benefit) is a general one, and the sweep covered the available digitised canon, not every manuscript ever written.

## 6. Conclusion

At the arachidonate site of human 5-LOX, four ChEMBL inhibitors and zileuton span only 1.38 kcal/mol, the approved drug scores last, and the docking order is inverted against measured potency — the weakest measured inhibitor docks best. The honest conclusion is not that zileuton is weak, but that Vina cannot rank these compounds at this pocket, and that any "better than zileuton" claim from a single-structure docking run should be treated as noise until an enzyme assay and a metal-aware rescoring say otherwise. The next step is a bench assay, not a bigger docking run.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and the National Essential Medicines List committee.** Decision: whether to register and list zileuton for severe asthma. **Exact change: do not list on the basis of the trial literature alone — commission a Pakistan asthma-burden and inhaler-access assessment first, because the drug's value depends entirely on how many patients remain uncontrolled on inhaled therapy and what the drug costs locally, and neither number is known for Pakistan; until then, keep the focus on inhaled-corticosteroid access, which is the intervention with the largest proven mortality benefit, and require ALT monitoring capacity at any facility that does dispense zileuton.** Reversal condition: if a local study finds uncontrolled severe asthma above 5% of diagnosed patients and a negotiated price below the cost of one severe-exacerbation admission, fast-track the listing with the monitoring protocol attached. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: what to do with the docking result. **Exact change: run the 8–12-week enzyme assay in §4.5 and the metal-aware rescoring before any "better than zileuton" claim leaves the department, and teach the missing-metal-term confounder as a standard caution in docking practicals, rather than importing a docking score as a conclusion.** The Islamic principle behind both recommendations is *hifz al-sihha* (preservation of health) and *maslaha* (public benefit): Ibn Sina's *al-Qanun fi al-Tibb* puts regimen and prevention before drugs, and a treatment that only the rich can buy fails the public-benefit test — the policy must price the drug for the population it is meant to serve, not merely approve it.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. World Health Organization. Asthma (fact sheet). Geneva: WHO; 2023. https://www.who.int/news-room/fact-sheets/detail/asthma
2. Inhibitors of human 5-lipoxygenase potently interfere with prostaglandin transport. Front Pharmacol. 2021;12:782584. doi:10.3389/fphar.2021.782584.
3. Carter GW, Young PR, Albert DH, Bouska J, Dyer R, Bell RL, Summers JB, Brooks DW. 5-Lipoxygenase inhibitory activity of zileuton. J Pharmacol Exp Ther. 1991;256(3):929–937. PMID: 1848634.
4. Zileuton extended-release tablets: full prescribing information. DailyMed (National Library of Medicine), revised September 2022. https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=2d3d8cd1-e1a5-4a2e-a09d-9420b0168922
5. Gilbert NC, Bartlett SG, Waight MT, Neau DB, Boeglin WE, Brash AR, Newcomer ME. The structure of human 5-lipoxygenase. Science. 2011;331:217–219. PMID: 21233389.
6. Gallegos EM, et al. Helical remodeling augments 5-lipoxygenase activity in the synthesis of proinflammatory mediators. J Biol Chem. 2022. PMID: 35863431.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-141-2026-12-08.json`; no additional data were generated. Target: human 5-LOX, UniProt P09917, ChEMBL target CHEMBL2074. Structure: PDB 3V99 (2.25 Å, Stable-5-LOX S663D with arachidonic acid); the first human 5-LOX structure is PDB 3O8Y (2.39 Å). Compounds: zileuton (PubChem CID 60490); comparators CHEMBL5556832, CHEMBL120488, CHEMBL120226, CHEMBL2374253 (ChEMBL IDs only — preferred names not retrievable, see §2.2). Docking protocol: AutoDock Vina 1.2.7, centre (18.39, −78.71, −33.90), box 22.5 Å, exhaustiveness 8, three poses per ligand.
