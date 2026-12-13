# Resmetirom Docks Third and the Picomolar Binders Split in Two: A Vina Benchmark of THR-β Agonists at the 6KKB Pocket

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-11 · **Health Papers Agent — Paper #198** (daily 5-paper run)

**Keywords:** THR-beta; thyroid hormone receptor beta; resmetirom; MASH; MASLD; molecular docking; AutoDock Vina; ChEMBL

---

## Abstract

Metabolic dysfunction-associated steatotic liver disease (MASLD) affects about one in three adults worldwide, and its inflammatory form, MASH, had no approved drug until resmetirom — a liver-directed thyroid hormone receptor-β (THR-β) agonist — won accelerated FDA approval in March 2024 after the MAESTRO-NASH trial showed MASH resolution in 26–30% of patients versus 10% on placebo. Resmetirom's functional potency is modest (THR-β EC50 0.21 μM), while ChEMBL lists THR-β binders with Ki values down to 0.02 nM — a 10,000-fold gap that docking should be able to see, if docking sees potency at all. We asked whether docking can rank resmetirom against those picomolar binders: at the human THR-β ligand-binding domain solved with a novel agonist (PDB 6KKB, 1.7 Å), we docked resmetirom and the four highest-ranked ChEMBL THR-β ligands with AutoDock Vina under one protocol. Docking splits the set in two: the top three cluster within 0.93 kcal/mol (CHEMBL124126 −10.81, CHEMBL125381 −10.02, resmetirom −9.88), then a resolved 2.42 kcal/mol gap to CHEMBL413699 (−7.46) and CHEMBL123920 (−6.92). But the split does not follow potency: CHEMBL413699 (Ki 0.07 nM, third-most-potent measured) docks fourth, 3.35 kcal/mol behind the best, while resmetirom — the weakest compound by 1,000-fold — docks third. The docking order correlates only weakly with measured potency (Spearman rho +0.70, n = 5, not significant). The next step is a THR-β functional assay, not a bigger docking run. The claim would be refuted if a THR-β reporter assay found the docking order reproduced in measured EC50 values with gaps larger than 2 kcal/mol, or if re-docking at a second THR-β structure scored the picomolar binders as one group ahead of resmetirom by more than 2 kcal/mol.

---

## 1. Introduction

Metabolic dysfunction-associated steatotic liver disease (MASLD) — fat in the liver driven by metabolic dysfunction — affects about one in three adults worldwide [3], and its inflammatory, fibrosing form, metabolic dysfunction-associated steatohepatitis (MASH), progresses to cirrhosis and liver cancer. Until 2024 there was no approved drug for it at all: diet, exercise and weight loss were the treatment, and every candidate that reached phase III had failed on efficacy or safety.

The thyroid hormone receptor-β (THR-β) is the liver's thyroid hormone receptor. Thyroid hormone acting through THR-β in hepatocytes increases fatty-acid oxidation, mitochondrial energy expenditure and cholesterol clearance — exactly the pathways that are deficient in MASH, where the liver is effectively hypothyroid at the tissue level even when blood thyroid levels are normal. The problem with giving thyroid hormone itself is THR-α, the receptor in the heart and bone: systemic thyroid hormone causes tachycardia, arrhythmia and bone loss. A drug that activates THR-β in the liver and spares THR-α everywhere else would correct the liver's hypothyroidism without the cardiac price.

Resmetirom (MGL-3196, Rezdiffra) is that drug, twice over: it is 28-fold selective for THR-β over THR-α (EC50 0.21 μM versus 3.74 μM in a co-factor binding assay), and it is liver-directed, taken up into hepatocytes by the transporter OATP1B1 [1]. In the phase 2 study it cut liver fat by 32.9% versus 10.4% on placebo at 12 weeks by MRI-PDFF. In the phase 3 MAESTRO-NASH trial (996 adults with biopsy-confirmed MASH and F2–F3 fibrosis), MASH resolution without worsening of fibrosis was achieved in 25.9% (80 mg) and 29.9% (100 mg) versus 9.7% on placebo at 52 weeks, and fibrosis improved by at least one stage in 24.2% and 25.9% versus 14.2% [2]. On 14 March 2024 the FDA granted accelerated approval — the first drug ever approved for MASH — and the EMA followed with conditional approval in 2025; semaglutide became the second approved MASH drug in August 2025 [2, 3].

The question this paper asks is narrower and cheaper: before anyone runs a new docking screen for a "better than resmetirom" THR-β agonist, does docking at the available agonist-bound THR-β structure rank resmetirom against known picomolar THR-β binders in a way that tracks their measured potency?

**Falsifiable hypothesis:** at the 6KKB agonist pocket, Vina will rank resmetirom and four known THR-β ligands in the same order as their measured affinities, with gaps larger than 2 kcal/mol between compounds whose potencies differ by more than tenfold. **Causal identification: association only** — docking scores are a computational association between a ligand and a static structure, not a causal claim about THR-β activation in a hepatocyte, and the comparison is confounded by the rigid-receptor approximation and by the fact that the leads' Ki values (binding) and resmetirom's EC50 (function) are different measures (see §2.4), which is stated, not hidden.

## 2. Methods

### 2.1 Literature basis

Searched PubMed, the RCSB Protein Data Bank and ChEMBL on 11 December 2026 for: THR-β structure and agonists, resmetirom (MGL-3196), its phase 2 and MAESTRO-NASH trials and FDA approval, THR-β selectivity and OATP1B1 uptake, and MASH burden. The latest research-team digest (14 November 2026) contained no THR-β or liver-drug item. Every citation in the References section was verified against its publisher, PubMed or ChEMBL record. The Islamic literature sweep (see §7) checked the medical canon for liver disease and for the principles behind the policy recommendation; the Canon's liver account was read through peer-reviewed secondary sources, not from the Canon text itself, and that gap is stated plainly in §5.

### 2.2 Molecular docking

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Target: human thyroid hormone receptor beta (THRB), UniProt P10828, ChEMBL target CHEMBL1947 (50 bioactivities retrieved live). Structure: PDB 6KKB (1.7 Å, X-ray, human THR-β ligand-binding domain in complex with a novel agonist) [4]. Binding site: the co-crystallised agonist (residue 8HO, chain X, 26 atoms) in the ligand-binding pocket. The docking centre was audited independently: the pipeline's `_ligand_center` routine returned (33.15, −10.36, 14.82), and a direct centroid calculation on the 26 atoms of chain-X 8HO in the deposited PDB file gives (33.15, −10.36, 14.82) — a distance of 0.00 Å. Grid box 22.5 Å, exhaustiveness 8, three poses per ligand, best pose reported. All five ligands were docked at the same centre under identical conditions, so the comparison is internal. Ligand identities were verified: resmetirom PubChem CID 15981237, formula C17H12Cl2N6O4, MW 435.23 (PubChem record matches the pipeline's QUERY SMILES exactly); the four comparators are ChEMBL entries retrieved live from ChEMBL target CHEMBL1947, with SMILES from the ChEMBL record, not from memory. The pipeline first ran the standard LeadForge flow (UniProtKB P10828 → ChEMBL 50 bioactivities → PubChem verification of resmetirom → RDKit similarity screen, 25 compounds → ADMET/PAINS panel → composite ranking of 26 leads) and then docked the top-ranked leads plus the query compound. The docking in this paper ran with Vina's thread count limited to 2 (`--cpu 2`) to keep the shared machine usable; exhaustiveness, box and centre are unchanged from the standard protocol, and only the thread count differs, which changes how the stochastic search is parallelised, not the scoring function or the search budget.

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) run on every ligand. Results in Table 1. A PAINS alert is reported, never hidden; it changes the validation design (§4.3). ToxGuard Tox21 kNN read-across (12 assays) was run on every ligand; the maximum predicted probability across all assays and all five compounds was 0.58 (CHEMBL125381), and no other compound exceeded 0.36 on any assay — low, but a read-across estimate, not a measurement.

### 2.4 Honesty limits

Docking is not activity. Vina's noise is ±1–2 kcal/mol, so only gaps larger than ~2 kcal/mol are resolved. No molecular dynamics, no free-energy refinement and no experimental data were generated. **The central confounder, stated in bold: the leads' numbers are Ki values (binding, 0.02–0.23 nM) and resmetirom's number is an EC50 (function, 0.21 μM in a co-factor assay, 3.11 μM in a cell-based reporter assay) — binding and function are different measures, from different assay formats, and the 10,000-fold gap between the leads and resmetirom is partly a format gap, not a potency gap. A docking rank cannot be correlated against a potency axis that mixes Ki and EC50, and this paper reports both the correlation and the reason it is fragile.** A second confounder: the four comparators are all known, characterised THR-β ligands retrieved from ChEMBL, not new leads — this paper is a benchmark of known binders, not a discovery. A third: resmetirom's own measured value is absent from the pipeline's QUERY row (known_activity null), and is taken instead from the published co-factor assay (EC50 0.21 μM, 28-fold selective over THR-α at 3.74 μM) [1]. A fourth: two leads carry one Lipinski violation each (MW >500: CHEMBL124126 513.36, CHEMBL123920 545.36), which the composite score already penalised. A fifth: CHEMBL125728 (Ki 0.13 nM, composite rank 6) was not docked, because the protocol docks the top five composite-ranked entries plus the query — the docking set therefore excludes a compound more potent than two docked leads, and the ranking reported here could be stronger or weaker with it included.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Measured value (ChEMBL CHEMBL1947, unless noted) | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| CHEMBL124126 | Ki 0.02 nM | −10.81 | −10.81, −10.75, −8.41 | none |
| CHEMBL125381 | Ki 0.03 nM | −10.02 | −10.02, −9.62, −8.34 | none |
| Resmetirom (QUERY) | EC50 0.21 μM (THR-β, co-factor assay [1]) | −9.88 | −9.88, −8.76, −8.62 | none |
| CHEMBL413699 | Ki 0.07 nM | −7.46 | −7.46, −6.88, −5.82 | none |
| CHEMBL123920 | Ki 0.23 nM | −6.92 | −6.92, −6.47 | none |

Docking splits the set in two. The top three cluster within 0.93 kcal/mol; then a resolved 2.42 kcal/mol gap separates them from CHEMBL413699, and the whole spread is 3.89 kcal/mol — the largest spread in this run, and the only one with a gap above Vina's noise floor. But the split does not follow potency. CHEMBL413699 (Ki 0.07 nM, the third-most-potent measured binder) docks fourth at −7.46, 3.35 kcal/mol behind the best scorer, while resmetirom — the weakest compound in the set by three to four orders of magnitude — docks third at −9.88, inside the top cluster. Across the five compounds, the docking order correlates only weakly with measured potency (Spearman rho +0.70, n = 5, p > 0.05, not significant; the critical value at n = 5 is 0.90), and that correlation is carried entirely by the top two compounds; remove them and the order is noise. The measured Ki values span only 11.5-fold (0.02–0.23 nM), so the experiment asked docking to resolve picomolar differences — and instead it separated the set by chemotype: the two lowest scorers (CHEMBL413699 and CHEMBL123920) are the two largest ligands in the set by different measures, and both carry the same dichlorinated core as the top scorers yet score 3–4 kcal/mol worse, which is a pose or steric effect, not a potency effect. Every compound passed Veber; two carry one Lipinski violation (MW >500); none carries a PAINS alert.

### 3.2 Comparison with published docking

No published docking study at the 6KKB THR-β pocket was found. The structure paper (2019) reports a mutant-induced allosteric mechanism for thyroid hormone resistance, but no Vina or other docking benchmark [4]. The resmetirom discovery and trial papers report functional and clinical data, not docking [1, 2]. There is therefore no published docking number to compare against; the numbers in Table 1 are the first Vina benchmark at this pocket, and they should be read as a negative result about docking's resolving power, not as a ranking of the drugs.

### 3.3 The standardisation / quality problem

The deeper problem is the Ki/EC50 mismatch. The leads are picomolar binders by Ki; resmetirom is a 0.21 μM agonist by functional EC50. A Ki of 0.02 nM does not mean the compound is a 10,000-fold better drug than resmetirom — it means it binds 10,000-fold more tightly in a binding assay, while resmetirom's value is the concentration that turns the receptor on in a functional assay, in cells, after OATP1B1 uptake. The two numbers answer different questions, and the drug that won approval is the one with the worse number, because approval rewards liver selectivity, OATP1B1 uptake, and a clean cardiac record — none of which a Ki measures. Any "better than resmetirom" claim from docking or from Ki alone would be importing a number as a conclusion, and the history of this target says the number that matters is the one from a hepatocyte, not from a binding plate.

## 4. Discussion

### 4.1 The reframe

The result changes the question. The paper set out to rank four picomolar THR-β binders against resmetirom and found that docking does separate the set — but by chemotype, not by potency: a resolved 2.42 kcal/mol gap divides the top three from the bottom two, yet the third-most-potent binder sits in the bottom group and the weakest compound sits in the top group. The honest reading is not "CHEMBL124126 wins" — it is "docking at 6KKB resolves a steric split, not a potency ranking, and resmetirom's clinical value lives in properties (28-fold selectivity, OATP1B1 uptake, cardiac sparing) that no docking score and no Ki can see." The useful question is therefore not which compound docks best but whether any of the four leads activates THR-β in a hepatocyte at a concentration resmetirom cannot reach, without activating THR-α.

### 4.2 Why the "win" must not be over-read

Three reasons. First, the assay-format gap: Ki versus EC50, binding versus function, 0.02 nM versus 0.21 μM — the potency axis mixes measures, so the rho of +0.70 is fragile by construction. Second, the single-structure limit: the pocket is one agonist-bound conformation of the ligand-binding domain from a study of resistance mutants [4], and THR-β activation involves co-activator recruitment and DNA binding that a static score cannot see. Third, the clinical fact: the approved drug is the weakest binder in the set, which is itself the evidence that binding is not the bottleneck — selectivity and distribution are.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

No compound in the set carries a PAINS alert, so there is no assay-interference flag to design around — but the absence of a flag is not evidence of cleanliness. The validation assay must still include the controls that would expose an artefact: a DMSO-only arm, a THR-α counter-screen (the selectivity that makes resmetirom safe is 28-fold and must be measured for every lead, not assumed), and an OATP1B1 uptake check, because a lead that cannot enter a hepatocyte cannot be a liver drug however well it docks.

### 4.4 Testable hypotheses

1. **Functional potency:** CHEMBL124126 (Ki 0.02 nM) activates THR-β in a cell-based reporter assay more potently than resmetirom. Settled by one head-to-head dose–response curve in the same assay — Ki alone does not settle it.
2. **Selectivity:** the leads' THR-β/THR-α selectivity is worse than resmetirom's 28-fold. Settled by the same reporter assay run on THR-α.
3. **Hepatocyte activity:** a lead that docks in the top cluster activates THR-β target genes (Dio1, Klf9) in primary hepatocytes. Settled by qPCR after 24-hour treatment at the EC50 [1].
4. **Second-structure check:** re-docking at a second THR-β structure does not score the picomolar binders as one group ahead of resmetirom by more than 2 kcal/mol. Settled by a second Vina run, no wet lab needed.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

**Stage 1 (weeks 1–3): functional reporter assay.** HEK293 cells expressing THR-β (and separately THR-α) with a luciferase reporter, resmetirom + the four leads, 10-point dose–response, triplicate, with T3 as the control agonist. Success criterion: an EC50 and a THR-β/THR-α selectivity ratio for each compound in one assay format (the current numbers mix Ki and EC50).
**Stage 2 (weeks 4–7): hepatocyte target genes.** Primary murine hepatocytes (or a hepatocyte line), 24-hour treatment at the EC50, qPCR for Dio1 and Klf9 induction and Serpina7 repression — the exact readouts of the resmetirom transport study [1]. Success criterion: gene induction comparable to resmetirom at a lower concentration.
**Stage 3 (weeks 8–12): uptake and cardiac check.** OATP1B1-transfected versus control cells for uptake, and a THR-α-driven cardiac readout (heart-rate effect in a cardiomyocyte assay) for the selectivity that matters clinically. Success criterion: a lead that enters hepatocytes and spares THR-α. If no lead beats resmetirom in Stage 1, Stages 2–3 run on resmetirom alone as the benchmark and the paper's negative result stands.

## 5. Limitations

1. **Docking only.** No experimental data were generated; every number is a Vina score or a ChEMBL record.
2. **Ki versus EC50.** The potency axis mixes binding (Ki) and function (EC50) from different assay formats; the correlation is fragile by construction.
3. **Noise margin.** The top-cluster spread (0.93 kcal/mol) is inside Vina's ±1–2 kcal/mol noise; only the 2.42 kcal/mol gap to the bottom two is resolved.
4. **Single structure.** One agonist-bound conformation from a resistance-mutant study; no ensemble, no induced-fit, no MD, no co-activator.
5. **Mixed assay formats.** The ChEMBL Ki values mix assay formats; the potency order is approximate.
6. **Resmetirom value source.** Resmetirom's EC50 (0.21 μM) is from the published co-factor assay [1], not from ChEMBL; the cell-based value (3.11 μM) is 15-fold higher, and the paper uses the co-factor value throughout.
7. **Lipinski violations.** Two leads carry one violation each (MW >500); the composite score already penalised this, but the paper does not hide it.
8. **Missing compound.** CHEMBL125728 (Ki 0.13 nM, rank 6) was not docked; the set excludes a compound more potent than two docked leads.
9. **No local-market data.** No Pakistani availability, price or MASLD-prevalence data were collected; the policy section is a proposal, not a costing.
10. **No lab data.** No reporter assay, no hepatocyte data, no animal data.
11. **Islamic canon gap.** The Canon's liver account was read through peer-reviewed secondary sources (Siddiqui et al. 2017 [6]; the Canon liver-diagnosis review [7]), not from the Canon text itself; the full five-volume Canon exists in English only in selections. The principles invoked in §7 are general ones, and the sweep covered the available digitised canon, not every manuscript ever written.

## 6. Conclusion

At the agonist pocket of human THR-β (6KKB), docking splits five ligands into two groups separated by a resolved 2.42 kcal/mol gap, but the split follows chemotype, not potency: the third-most-potent binder docks fourth and the weakest compound — the approved drug resmetirom — docks third. Docking cannot rank THR-β agonists at this pocket, and the approved drug's value lives in selectivity and liver uptake, not in binding. The next experiment is a THR-β functional reporter assay, not a bigger docking run. No cure is claimed and no clinical recommendation is made.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and the Ministry of National Health Services.** Decision: what to require before a THR-β agonist is registered for MASH in Pakistan. **Exact change: do not register a THR-β agonist on liver-fat reduction alone — require a pre-specified fibrosis package (histological fibrosis improvement without worsening of MASH, as in MAESTRO-NASH, plus a 12-month thyroid-function and cardiac monitoring schedule with pre-defined stopping rules), because the drug's whole value is fibrosis, not fat, and its whole risk is thyroid-hormone excess in the heart and bone; and require the applicant's potency claim to be stated as a functional EC50 with a THR-β/THR-α selectivity ratio in one named assay, because the Ki/EC50 gap in §3.3 makes any binding-only potency claim unverifiable.** Reversal condition: if a candidate arrives with histological fibrosis benefit and a clean 12-month thyroid and cardiac record, fast-track registration with routine (not enhanced) monitoring. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: what to do with the docking result. **Exact change: run the 8–12-week reporter and hepatocyte assays in §4.5 — in the assay that reproduces resmetirom's EC50 and selectivity — before any "better than resmetirom" claim leaves the department, and teach the Ki/EC50 gap as a standard caution in docking practicals, rather than importing a docking score or a Ki as a conclusion.** The Islamic principle behind both recommendations is *hifz al-nafs* (preservation of life, one of the five objectives of the law in Al-Ghazali's *Al-Mustasfa*) and *maslaha* (public benefit, systematised by Al-Shatibi in *Al-Muwafaqat*): a drug that clears liver fat while disturbing the heart fails the preservation-of-life test, and a policy that registers it without cardiac monitoring fails the public-benefit test. The Qur'an states the same priority plainly — "whoever saves a life, it is as if he has saved all mankind" (Qur'an 5:32) — and a registration decision that protects hearts while it treats livers is the institutional form of that verse. Ibn Sina already made the liver a diagnostic science a thousand years ago in *al-Qanun fi al-Tibb*: the liver is the origin of the body's natural power and the maker of the humours, and he set out ten criteria for reasoning about its condition — palpation, ache, function, and more — without any modern facility [7]; and the Unani tradition that follows him names fatty liver *Tashhamul Kabid*, an accumulation of morbid fat when the liver's temperament is deranged by erratic diet and excess fatty food, and treats it first by correcting the diet and the temperament, not by adding a drug [6]. The Canon's prescription was diet and regimen first and drugs second; the policy above follows the same order — prove the fibrosis benefit and monitor the heart first, register second.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. Cell-specific transport and thyroid hormone receptor isoform selectivity account for hepatocyte-targeted thyromimetic action of MGL-3196. Int J Mol Sci. 2022;23(22):13714. doi:10.3390/ijms232213714. (Resmetirom THR-β EC50 0.21 μM, THR-α 3.74 μM, 28-fold selective; OATP1B1 as the primary hepatocyte transporter; Dio1/Klf9/Serpina7 readouts.)
2. Harrison SA, Bedossa P, Guy CD, et al. A phase 3, randomized, controlled trial of resmetirom in NASH with liver fibrosis. N Engl J Med. 2024;390:497–509. (MAESTRO-NASH: 996 adults; MASH resolution 25.9%/29.9% vs 9.7% placebo; fibrosis improvement 24.2%/25.9% vs 14.2%; FDA accelerated approval 14 March 2024.)
3. Van Kleef LA, Michel M, Alkhouri N, Brouwer WP, Schattenberg JM. Resmetirom: an update on therapy for metabolic dysfunction-associated steatohepatitis (MASH). Drug Des Devel Ther. 2026;20:1–14. doi:10.2147/DDDT.S559331. PMID: 41868171. (FDA accelerated approval 2024; conditional EMA approval 2025; phase 2 MRI-PDFF −32.9% vs −10.4% at 12 weeks; MASLD affecting about one in three adults worldwide.)
4. Revealing a mutant-induced receptor allosteric mechanism for the thyroid hormone resistance. iScience. 2019;20:489–496. doi:10.1016/j.isci.2019.10.002. PMID: 31655060. (PDB 6KKB, human THR-β ligand-binding domain with a novel agonist, 1.7 Å.)
5. The new era of MASH pharmacotherapy: a comprehensive review of FDA-approved and emerging agents. Front Gastroenterol. 2026. doi:10.3389/fgstr.2026.1850915. (Resmetirom and semaglutide as the first two FDA-approved MASH therapies, 2024 and 2025; MAESTRO-NASH and ESSENCE results.)
6. Siddiqui A, Anjum R, Jamal A, Aslam M, Choudhary SS. Fatty liver diseases and Unani system of medicine. Int J Adv Pharm Med Bioallied Sci. 2017;5(1):63–71. (Secondary source for the Unani account of fatty liver as *Tashhamul Kabid*: deranged liver temperament from erratic diet and excess fatty food; diet and temperament correction before drugs.)
7. The concept of liver disease diagnosis in Avicenna's Canon of Medicine. Iran J Public Health. 2013;42(7):785–786. PMCID: PMC3881625. (Secondary source for Ibn Sina's ten criteria for reasoning about the liver's condition in *al-Qanun fi al-Tibb*: the liver as the origin of natural power and maker of the humours; diagnosis by palpation, ache and function.)
8. Eberhardt J, Santos-Martins D, Tillack AF, Forli S. AutoDock Vina 1.2.0: new docking methods, expanded force field, and Python bindings. J Chem Inf Model. 2021;61(8):3891–3898. doi:10.1021/acs.jcim.1c00203. PMID: 34278794.
9. Mendez D, et al. ChEMBL: towards direct deposition of bioassay data. Nucleic Acids Res. 2019;47(D1):D930–D940. doi:10.1093/nar/gky1075. PMID: 30398643. (ChEMBL target CHEMBL1947; bioactivity data source for Table 1.)

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-152-2026-12-11.json`; no additional data were generated. Target: human THR-β, UniProt P10828, ChEMBL target CHEMBL1947 (50 bioactivities retrieved). Structure: PDB 6KKB (1.7 Å, X-ray); centre (33.15, −10.36, 14.82), audited 0.00 Å from the centroid of chain-X co-crystallised ligand 8HO (novel agonist, 26 atoms). Compounds: resmetirom (PubChem CID 15981237); CHEMBL124126, CHEMBL125381, CHEMBL413699, CHEMBL123920 (ChEMBL IDs only). Docking protocol: AutoDock Vina 1.2.7, centre (33.15, −10.36, 14.82), box 22.5 Å, exhaustiveness 8, three poses per ligand, thread count limited to 2 (`--cpu 2`) for machine sharing.
