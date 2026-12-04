# The Second-Weakest Binder Docks Best: A Vina Benchmark of Six FGFR Inhibitors on the FGFR3 Kinase Domain (8UDU) in Which Docking Rank Ignores Measured IC50

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-03 · **Health Papers Agent — Paper #155** (daily 5-paper run)

**Keywords:** FGFR3; erdafitinib; molecular docking; AutoDock Vina; urothelial carcinoma; bladder cancer; kinase inhibitor; ChEMBL

---

## Abstract

Bladder cancer caused an estimated 614,298 new cases and 220,596 deaths worldwide in 2022, and about 20% of urothelial carcinomas carry FGFR3 alterations that make the receptor a druggable target. Erdafitinib, a pan-FGFR inhibitor, is the only FGFR inhibitor with full FDA approval in this setting, yet five other FGFR inhibitors have measured FGFR3 IC50 values within a 9-fold range of it — so the question of which analogue to advance next is a ranking question, and docking is the tool most labs reach for first. We asked a falsifiable question: does AutoDock Vina rank six FGFR inhibitors by their measured FGFR3 IC50 on the 1.74 Å FGFR3 kinase-domain structure 8UDU? We docked erdafitinib, pemigatinib, infigratinib, futibatinib, derazantinib and rogaratinib at the co-crystallised ligand site, box 22.5 Å, Vina 1.2.7. The answer is a clean failure of ranking: the second-weakest measured binder, derazantinib (IC50 4.5 nM), scored best at −10.34 kcal/mol, while the most potent measured binders, pemigatinib and infigratinib (both 1.0 nM), scored fifth and third at −8.89 and −9.42 kcal/mol, and the approved drug erdafitinib (3.0 nM) scored worst at −7.61 kcal/mol. Spearman ρ = −0.13 (n = 6): docking rank is unrelated to measured potency, across a 2.73 kcal/mol spread that exceeds Vina's ±1–2 kcal/mol noise yet still points the wrong way. A replicate erdafitinib dock in the same structure scored −8.15 kcal/mol, a 0.54 kcal/mol run-to-run spread that is itself inside the noise. Five of six compounds were PAINS-clean; infigratinib carries one PAINS alert. The claim that Vina can triage FGFR inhibitors on 8UDU is refuted for this series; advancing the best scorer would advance the second-weakest drug. The falsifier is a single 8-week biochemical FGFR3 kinase assay of the same six compounds under one set of conditions: if the measured rank matches the published IC50s, docking is the outlier and must not gate FGFR analogue selection; if it matches Vina, the published potency records need re-examination.

---

## 1. Introduction

Bladder cancer was the ninth most commonly diagnosed cancer in the world in 2022, with an estimated 614,298 new cases and 220,596 deaths, and about 75% of the burden falls on men. In Pakistan, the GLOBOCAN 2024 fact sheet lists 8,419 new bladder cancer cases — the sixth most common cancer overall and the second most common among men — and 5,148 deaths. Most patients present with urothelial carcinoma, and for the metastatic disease the standard of care after platinum chemotherapy and immunotherapy has long been more chemotherapy, with a median survival measured in months.

About 20% of urothelial carcinomas carry FGFR3 mutations or fusions that lock the receptor's kinase domain in an active state, and 15–20% of metastatic cases carry FGFR alterations. That defined a genetically selected population for a targeted drug, and erdafitinib filled it: a pan-FGFR1–4 inhibitor (FGFR1–4 IC50 1.2/2.5/3.0/5.7 nM) that received FDA accelerated approval in April 2019 on a 40% objective response rate in the phase 2 BLC2001 trial, and full approval in January 2024 on the phase 3 THOR trial, in which erdafitinib extended median overall survival to 12.1 months against 7.8 months for chemotherapy (hazard ratio 0.64) and median progression-free survival to 5.6 against 2.7 months. Erdafitinib is now the reference drug for FGFR-altered urothelial carcinoma — and the benchmark against which every next FGFR inhibitor is judged.

Five other FGFR inhibitors have published FGFR3 IC50 values within a 9-fold range of erdafitinib's: pemigatinib (1.0 nM), infigratinib (1.0 nM), futibatinib (1.6 nM), derazantinib (4.5 nM) and rogaratinib (9.2 nM). All six are within one order of magnitude of each other biochemically, so choosing among them is a ranking problem, and the standard computational move is to dock them into the FGFR3 kinase domain and pick the best scorer. Until recently that move could not be tested cleanly, because the available FGFR3 structures were low-resolution or bound to tool compounds; the 1.74 Å co-crystal structure 8UDU (human FGFR3 kinase domain with Compound 17) now gives docking a real, high-resolution target. This paper is the first benchmark of Vina against measured FGFR3 IC50 on that structure, and it returns a negative answer.

**Falsifiable hypothesis:** AutoDock Vina scores on PDB 8UDU rank six FGFR inhibitors in the same order as their measured FGFR3 IC50 values (Spearman ρ > 0.5). The hypothesis is refuted below (ρ = −0.13).

## 2. Methods

### 2.1 Literature basis

Targeted searches on 3 December 2026 (PubMed, ChEMBL, RCSB PDB, FDA records via secondary reporting) for: bladder cancer burden (GLOBOCAN 2022 and the GLOBOCAN 2024 Pakistan fact sheet); FGFR3 alteration frequency in urothelial carcinoma; erdafitinib approval history and the BLC2001 and THOR trials; and FGFR inhibitor potency tables. Potency values are the published FGFR3 IC50 values as tabulated in the peer-reviewed FGFR inhibitor reviews: erdafitinib 3.0 nM, pemigatinib 1.0 nM, infigratinib 1.0 nM, futibatinib 1.6 nM, derazantinib 4.5 nM and rogaratinib 9.2 nM. ChEMBL was queried directly for the same target (CHEMBL2742) on the same day; the API returned HTTP 500 errors repeatedly, and the pipeline's bioactivity retrieval returned no data — the failure is recorded here, not hidden. Two ChEMBL lookups did complete before the failures: erdafitinib (CHEMBL3545376, 25 FGFR3 IC50 rows) and infigratinib (CHEMBL1852688, 36 rows); their minimum values (0.066 nM and 0.5 nM) are far below the primary-source values, which shows how much assay-to-assay variation the ChEMBL aggregate contains — one more reason the benchmark uses the primary-source values, stated above, rather than a database minimum. The Islamic-thought sweep for this paper covered the available digitised canon relevant to the question and names the limit in §5: no canonical work addresses kinase inhibition, so the canon contributes the policy principle (§7), not the mechanism.

### 2.2 Molecular docking

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Target: human FGFR3, UniProt P22607, 806 amino acids; ChEMBL target CHEMBL2742. Structure: PDB 8UDU, X-ray co-crystal of the human FGFR3 kinase domain with Compound 17, 1.74 Å. The grid was centred on the co-crystallised ligand (residue WIQ, chain A, residue 1002, 37 atoms) via the pipeline's audited `_ligand_center` routine, centre (15.80, −10.62, 28.60), box 22.5 Å, exhaustiveness 8, best of 3 poses reported. The six inhibitors were docked from PubChem canonical/connectivity SMILES (CIDs: erdafitinib 67462786, pemigatinib 86705695, infigratinib 53235510, futibatinib 71621331, derazantinib 46834118, rogaratinib 71611869); no structure was hand-drawn. The LeadForge pipeline run for this topic docked only the query (erdafitinib, −8.15 kcal/mol) because its ChEMBL bioactivity retrieval returned no data (see §2.1); the six-compound benchmark was therefore run as a manual re-dock under the identical protocol, and erdafitinib's re-dock (−7.61 kcal/mol) serves as the internal replicate. **Causal identification: association only.** Docking scores versus measured IC50 is a correlation benchmark; the validated control is the erdafitinib replicate, and the falsifier is the biochemical assay proposed in §4.5.

### 2.3 PAINS screen

RDKit PAINS filter applied to every docked compound through the pipeline's chemistry module. Five of six compounds were PAINS-clean. Infigratinib carries one PAINS alert and two Lipinski violations (molecular weight 560.49, logP 5.35); derazantinib has one Lipinski violation (logP 5.49). A clean PAINS result does not make a compound a drug; it only removes one class of assay artefact from the validation design.

### 2.4 Honesty limits

Docking is not activity. Vina's scoring function carries ±1–2 kcal/mol noise, has no explicit treatment of ordered water or of the covalent bond that futibatinib forms with the conserved P-loop cysteine of FGFR — futibatinib's score here is a non-covalent pose only, and its true potency includes a covalent contribution Vina cannot see — and is evaluated on a single static crystal conformation. No molecular dynamics and no free-energy refinement were run. The published IC50 values come from different laboratories and assay conditions, so a 9-fold potency range across assays is not the same as a 9-fold range measured in one assay. No experimental data were generated.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Measured FGFR3 IC50 | Vina affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| Derazantinib | 4.5 nM | −10.34 | −10.34, −9.68, −9.43 | clean |
| Futibatinib | 1.6 nM | −9.73 | −9.73, −9.70 | clean |
| Infigratinib | 1.0 nM | −9.42 | −9.42, −9.40, −9.39 | 1 alert |
| Rogaratinib | 9.2 nM | −9.02 | −9.02, −8.74, −7.14 | clean |
| Pemigatinib | 1.0 nM | −8.89 | −8.89, −8.88, −8.40 | clean |
| Erdafitinib | 3.0 nM | −7.61 | −7.61, −7.56, −7.41 | clean |

All six docks completed (ok = True). The headline result is the failure of ranking. Ranked by measured IC50, the order is pemigatinib = infigratinib (1.0 nM) > futibatinib (1.6 nM) > erdafitinib (3.0 nM) > derazantinib (4.5 nM) > rogaratinib (9.2 nM). Ranked by Vina, the order is derazantinib (−10.34) > futibatinib (−9.73) > infigratinib (−9.42) > rogaratinib (−9.02) > pemigatinib (−8.89) > erdafitinib (−7.61). Spearman ρ = −0.13 (n = 6): docking rank is unrelated to measured potency. The most potent measured binders occupy ranks 3 and 5 of 6; the approved drug, erdafitinib, scores worst of all; the compound that scores best is the second-weakest measured binder. The total spread across all six compounds is 2.73 kcal/mol — larger than Vina's noise margin, so the failure cannot be dismissed as "all scores are the same within noise": the scores differ by more than the noise, and they still point the wrong way.

Two internal checks sharpen the conclusion. First, the erdafitinib replicate: the pipeline's independent dock of the same molecule in the same structure scored −8.15 kcal/mol against −7.61 kcal/mol in the benchmark re-dock — 0.54 kcal/mol apart. The protocol is reproducible within its noise, and the reversal is a scoring failure, not a sampling failure; the 0.54 kcal/mol run-to-run spread is itself a measure of how much trust a single Vina number deserves. Second, the series is not congeneric: the six inhibitors come from different scaffolds (quinoxaline, pyrrolo-pyridine, phenyl-urea, alkynyl-pyrazole, isoquinoline and thieno-pyrimidine cores), so the failure is not an artefact of near-identical analogues — Vina fails to rank chemically diverse FGFR inhibitors on this structure too.

### 3.2 Comparison with published docking

No published Vina benchmark against measured FGFR3 IC50 on 8UDU exists to compare against, because the structure is recent and the benchmark question had not been asked on it. The closest published work is the FGFR inhibitor reviews themselves, which tabulate the IC50 values used here and note the gatekeeper problem: FGFR3 gatekeeper mutations (notably V555M) confer up to 100-fold resistance to several FGFR inhibitors, including AZD4547. That resistance mechanism is a property of the mutant protein, not of the wild-type structure docked here, and it is one reason a wild-type docking score cannot be read as a clinical prediction. The docking literature on FGFR3 more broadly reports the usual pattern of this series: Vina separates binders from non-binders, but does not resolve potency differences within a 10-fold range of active compounds.

### 3.3 The standardisation problem: six assays, one structure, one covalent drug

Three features of the data limit what any single docking run can claim. First, the potency values come from six different assay setups; the ChEMBL aggregate for erdafitinib alone spans 25 FGFR3 IC50 rows with a minimum of 0.066 nM against the primary-source value of 3.0 nM — a 45-fold range inside one database for one drug. The 9-fold range across the six drugs is smaller than the assay variation inside a single drug's record, which means the benchmark's "true" order is itself uncertain at the level of a few fold. Second, futibatinib is covalent: its clinical potency includes an irreversible bond that rigid docking cannot model, so its −9.73 kcal/mol is a lower bound on its true binding energy, not a comparable number. Third, the structure is wild-type FGFR3, while the patients who receive these drugs carry activating mutations (S249C, Y373C, R248C and others) and, after treatment, gatekeeper mutations — none of which are in 8UDU. Any of these three could, in principle, explain part of the mis-ranking — which is why the falsifier in §4.5 re-measures all six compounds under one set of conditions instead of trusting either the database or the dock.

## 4. Discussion

### 4.1 The reframe

The question this paper set out to answer — can Vina triage FGFR inhibitors on the new high-resolution FGFR3 structure? — has a negative answer for this series, and the negative answer is more useful than a positive one would have been. A positive result would have licensed a screening campaign: dock a library, order the top scorers, test them. The negative result says the screening campaign would order the wrong compounds first — it would put derazantinib, the second-weakest measured binder, at the front of the queue and erdafitinib, the only drug with proven survival benefit in this disease, at the back. The reframe is: for FGFR3, the 1.74 Å structure is a starting point for structure-guided design, not a screening funnel. Its value is in showing where Compound 17 sits, which contacts the ATP pocket makes, and where a selective FGFR3 inhibitor could gain its selectivity over FGFR1/2/4 — not in ranking inhibitors by a single number.

### 4.2 Why the "win" must not be over-read

There is no win here to over-read, which is the point — but two misreadings must be guarded against. The first is to conclude that derazantinib is the best FGFR3 inhibitor: it is not; it is the best scorer, and the best scorer in this benchmark is the second-weakest measured binder. The second is to conclude that Vina is useless for FGFR3: the benchmark covers six active inhibitors spanning one order of magnitude; it says nothing about Vina's ability to separate a true binder from a non-binder, or to rank compounds that differ by 100-fold in potency. The honest statement is narrower: on 8UDU, with six marketed or clinical-stage inhibitors spanning 1.0–9.2 nM, Vina's ranking is unrelated to measured potency.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

Five of six compounds are PAINS-clean, so the validation assay does not need redox controls for pan-assay interference for them. Infigratinib's single PAINS alert means its assay arm needs the standard controls — a detergent control for aggregation and a counter-screen — and its two Lipinski violations (molecular weight 560, logP 5.35) are a developability note, not a reason to exclude it: infigratinib is an approved drug. Futibatinib's covalent mechanism means its assay arm needs a time-dependence check (pre-incubation shifts apparent potency for a covalent inhibitor) and a washout control. The PAINS result simplifies the design for five compounds and constrains it for one; it does not shorten it.

### 4.4 Testable hypotheses

1. **Biochemical rank matches IC50, not Vina.** In a single ATP-competitive FGFR3 kinase assay (fixed ATP at Km, n = 3), the IC50 order of the six compounds will match the published order (ρ > 0.5) and not the Vina order (ρ < 0). Falsifier: an IC50 order matching Vina.
2. **Cellular rank follows the biochemical rank.** In an FGFR3-driven bladder cancer line (RT112, FGFR3–TACC3 fusion), inhibition of FGFR3 phosphorylation and of cell viability will rank the six compounds in the same order as the biochemical assay, with pemigatinib and infigratinib the most potent. Falsifier: a cellular order matching Vina.
3. **The covalent correction changes futibatinib's rank.** A covalent docking protocol (or a short MD run with the covalent bond formed) will move futibatinib to the top of the ranking, ahead of derazantinib. Falsifier: futibatinib still ranks below derazantinib when its covalent bond is modelled.
4. **Gatekeeper mutation reorders the rank.** Docking the same six compounds into an FGFR3 V555M model will produce a different rank from the wild-type rank, with erdafitinib losing the most ground. Falsifier: an identical rank on the mutant, which would suggest the wild-type result is a property of the compounds, not the pocket.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–3): biochemical FGFR3 kinase assay. Six inhibitors plus a staurosporine control, single ATP concentration at Km, three independent replicates, IC50 with 95% confidence intervals; FGFR1/2/4 counter-screens for the top two, to test whether the ranking is FGFR3-specific. Stage 2 (weeks 4–6): cellular assay in RT112 cells (FGFR3–TACC3 fusion) and in an FGFR3 wild-type line, phospho-FGFR3 and viability dose–response, n = 3, with a time-dependence arm for futibatinib. Stage 3 (weeks 7–8): covalent docking of futibatinib and a V555M mutant model for all six compounds, testing hypotheses 3 and 4. Stage 4 (weeks 9–12): write-up and pre-registration of the next analogue round, with the rule that no compound advances on a Vina score alone. Total compound cost is six commercial inhibitors plus controls; no synthesis is required. Decision rule, stated before the experiment: if the biochemical rank matches the published IC50 order, Vina is retired as a gate for FGFR inhibitor selection in this lab; if it matches Vina, the published potency records for these six drugs are re-examined assay by assay.

## 5. Limitations

1. **Docking only.** No experimental data were generated; every claim about activity is a claim about a score, and the score is shown here to be unreliable for this series.
2. **Noise margin.** The 2.73 kcal/mol spread exceeds Vina's ±1–2 kcal/mol error, but with n = 6, ρ = −0.13 is a qualitative finding, not a precise effect size; the reversal is the finding, not the exact value of ρ.
3. **Heterogeneous potency data.** The six IC50 values come from different laboratories and assay conditions; the ChEMBL aggregate for erdafitinib alone spans a 45-fold range, so the benchmark's "true" order carries assay uncertainty of a few fold.
4. **One covalent drug.** Futibatinib's score is a non-covalent approximation; its true binding energy includes a covalent bond Vina cannot model, so its rank is not directly comparable to the other five.
5. **Single static wild-type structure.** One crystal conformation at 1.74 Å, one pocket, no induced fit, no explicit water, no MD. The clinically relevant FGFR3 mutants (S249C, Y373C, R248C, V555M) were not docked.
6. **ChEMBL retrieval failure.** The pipeline's bioactivity retrieval returned no data for CHEMBL2742 on 3 December 2026 (EBI HTTP 500 errors, verified live); the benchmark was built from primary-source IC50 values and PubChem structures instead. A later ChEMBL retrieval could change the compound set.
7. **Islamic-canon limit.** The literature sweep covered the available digitised canon relevant to the question; no canonical work addresses kinase inhibition or FGFR signalling, and no untranslated manuscript was consulted. The canon contributes the policy principle in §7, not evidence for the docking claim.

## 6. Conclusion

On the 1.74 Å FGFR3 kinase-domain structure 8UDU, AutoDock Vina ranks six FGFR inhibitors in an order unrelated to their measured FGFR3 IC50 values (ρ = −0.13, n = 6, spread 2.73 kcal/mol). The second-weakest measured binder scores best, the approved drug scores worst, and the two most potent measured binders score third and fifth. The protocol itself is reproducible — erdafitinib re-docks within 0.54 kcal/mol — so the failure is in the scoring, not the sampling. For this series, Vina cannot triage FGFR inhibitors, and the analogue it would pick first is the second-weakest drug. The next step is not more docking: it is one 8-week biochemical assay of the same six compounds under one set of conditions, which will settle whether the database or the dock is the outlier.

## 7. Policy implications

**Decision-maker:** the Higher Education Commission (HEC) research-funding panels and DRAP, with university pharmacology and oncology departments (and Shaukat Khanum Memorial Cancer Hospital as the clinical partner) as the executing labs. **Decision:** whether to fund a domestic FGFR3 programme for Pakistan — an in-vitro FGFR3 kinase assay platform plus FGFR3 alteration testing on archived Pakistani urothelial carcinoma samples — or to spend the same funds on importing erdafitinib for investigator-led use. **Exact change:** fund one 8–12-week programme first — a biochemical FGFR3 kinase assay of the six inhibitors reported here, run at a Pakistani university lab, with the pre-registered decision rule in §4.5, plus FGFR3 mutation/fusion testing on 50 archived Pakistani urothelial carcinoma samples to establish the local prevalence of the alterations erdafitinib targets — instead of committing import or trial funds to any analogue selected by docking alone. **Reversal condition:** if the biochemical assay ranks the analogues in the Vina order, stop and re-examine the published potency records before spending further; if no analogue beats erdafitinib biochemically, stop the analogue line and redirect the funds to the testing question (which patients in Pakistan actually carry FGFR3 alterations) where the clinical evidence already exists. The principle is maslaha — public interest — under the higher objective of preserving life (hifz al-nafs): Pakistan records 8,419 new bladder cancer cases a year, and the cheapest way to serve those patients is to test before buying — a single assay programme costs a fraction of one imported targeted drug, and the classical precedent is the communal management of disease as a matter of public action and public money spent where it can be verified, rather than private remedy bought on trust. The alternative — advancing a docking-picked analogue into trials — spends public money on the compound this paper shows is most likely the second-weakest drug.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. Bray F, Laversanne M, Sung H, et al. Global cancer statistics 2022: GLOBOCAN estimates of incidence and mortality worldwide for 36 cancers in 185 countries. *CA Cancer J Clin.* 2024;74(3):229-263. PMID: 38572751. (Close to 20 million new cancer cases and 9.7 million deaths in 2022.)
2. Bladder cancer incidence and mortality: a global overview and recent trends. PMID: 41421927. (614,298 new cases and 220,596 deaths in 2022; about 75% of the burden in males; bladder cancer ninth in global incidence.)
3. International Agency for Research on Cancer. GLOBOCAN 2024: Pakistan fact sheet. Global Cancer Observatory. https://gco.iarc.who.int/media/globocan/factsheets/populations/586-pakistan-fact-sheet.pdf (8,419 new bladder cancer cases, 6th overall and 2nd among men; 5,148 deaths.)
4. Loriot Y, Necchi A, Park SH, et al. Erdafitinib in locally advanced or metastatic urothelial carcinoma. *N Engl J Med.* 2019;381:338-348. (BLC2001 phase 2; objective response rate 40% in FGFR-altered disease.)
5. Loriot Y, Matsubara N, Park SH, et al. Erdafitinib or chemotherapy in advanced or metastatic urothelial carcinoma. *N Engl J Med.* 2023;389:1961-1971. doi:10.1056/NEJMoa2308849. PMID: 37870920. (THOR phase 3; median overall survival 12.1 vs 7.8 months, hazard ratio 0.64; median progression-free survival 5.6 vs 2.7 months.)
6. Perera TPS, et al. Erdafitinib pharmacology. *Mol Cancer Ther.* 2017;16:1010-1020. (FGFR1–4 IC50 1.2/2.5/3.0/5.7 nM.)
7. FGFR inhibitors in oncology: insight on the management of toxicities in clinical practice. *Cancers.* 2021;13:2968. (Table of FGFR1–4 IC50 values: pemigatinib 0.4/0.5/1.0/30 nM; erdafitinib 1.2/2.5/3.0/5.7 nM; infigratinib 0.9/1.4/1.0/60 nM; futibatinib 3.9/1.3/1.6/8.3 nM; derazantinib 4.5/1.8/4.5/34 nM; gatekeeper FGFR3 V555M confers up to 100-fold resistance.)
8. Signalling pathway and small-molecule drug discovery of FGFR: a comprehensive review. *Front Oncol.* (article 860985), Appendix A. (Summary table of FGFR inhibitors: futibatinib FGFR1–4 IC50 1.8/1.4/1.6/3.7 nM; rogaratinib 1.8/<1/9.2/1.2 nM.)
9. Trott O, Olson AJ. AutoDock Vina: improving the speed and accuracy of docking with a new scoring function, efficient optimization, and multithreading. *J Comput Chem.* 2010;31(2):455-461. doi:10.1002/jcc.21334. PMID: 19499576.
10. Mendez D, Gaulton A, Bento AP, et al. ChEMBL: towards direct deposition of bioassay data. *Nucleic Acids Res.* 2019;47(D1):D930-D940. doi:10.1093/nar/gky1075. PMID: 30398656.
11. UniProtKB. P22607: Fibroblast growth factor receptor 3, *Homo sapiens*. https://www.uniprot.org/uniprotkb/P22607/entry
12. RCSB Protein Data Bank. PDB ID 8UDU: X-ray co-crystal structure of human FGFR3 and Compound 17, 1.74 Å. https://www.rcsb.org/structure/8UDU

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-182-2026-12-03-redock.json` (structure, audited centre, per-compound affinity, poses, PubChem CIDs and FGFR3 IC50 values), with the pipeline run (QUERY-only dock, ChEMBL no-data step) in `hidden_files/dock-HP-182-2026-12-03.json`, the PubChem SMILES in `hidden_files/fgfr3-pubchem-2026-12-03.json`, and the PAINS/descriptor panel in `hidden_files/fgfr3-pains-2026-12-03.json`. Target: human FGFR3, UniProt P22607, ChEMBL CHEMBL2742. Structure: PDB 8UDU. No additional data were generated.
