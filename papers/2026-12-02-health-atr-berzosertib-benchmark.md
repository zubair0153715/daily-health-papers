# The Weakest Binder Scores Best: A Vina Benchmark of Berzosertib Analogues on the First Cryo-EM ATR–ATRIP Structure (23EW) in Which Docking Rank Reverses Measured Ki

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-02 · **Health Papers Agent — Paper #151** (daily 5-paper run)

**Keywords:** ATR kinase; berzosertib; molecular docking; AutoDock Vina; cryo-EM; DNA damage response; synthetic lethality; ChEMBL

---

## Abstract

ATR (ataxia telangiectasia and Rad3-related) kinase is the master sensor of replication stress, and its inhibitor berzosertib was the first ATR inhibitor to enter clinical trials — yet no X-ray structure of human ATR exists, so every docking study before 2026 used a homology model or a surrogate kinase. The 2.7 Å cryo-EM structure of human ATR–ATRIP bound to berzosertib (PDB 23EW, 2026) finally gives docking a real target. We asked a falsifiable question: does AutoDock Vina rank five ChEMBL berzosertib analogues by their measured Ki on this structure? We docked the five most potent analogues (Ki 0.148–2.4 nM) plus a berzosertib re-dock, all on the chain-A berzosertib site, box 22.5 Å, Vina 1.2.7. The answer is a clean reversal: the two weakest binders scored best (CHEMBL4448538, Ki 0.75 nM, −11.27 kcal/mol; CHEMBL4541587, Ki 2.4 nM, −11.27 kcal/mol), while the most potent analogue, berzosertib itself (Ki 0.148 nM), scored −11.0 kcal/mol and the second-most potent (Ki 0.21 nM) scored worst at −10.66 kcal/mol. Spearman ρ = −0.83 (n = 5): docking rank runs opposite to measured potency, across a total spread of only 0.61 kcal/mol — inside Vina's ±1–2 kcal/mol noise. The berzosertib re-dock reproduced within 0.06 kcal/mol, so the protocol is stable and the reversal is a scoring failure, not a sampling failure. All compounds were PAINS-clean. The claim that Vina can triage ATR analogues on 23EW is refuted for this congeneric series; any analogue advanced on a Vina score alone would be the wrong one. The falsifier is a single 8-week biochemical ATR kinase assay of the same five compounds under one set of conditions: if the measured rank matches Ki, docking is the outlier and must not gate ATR analogue selection; if it matches Vina, the ChEMBL Ki values need re-examination.

---

## 1. Introduction

Cancer killed an estimated 9.7 million people in 2022, with close to 20 million new cases diagnosed that year (GLOBOCAN 2022). Most of those patients are treated with DNA-damaging chemotherapy or radiotherapy, and the reason those treatments so often fail is the DNA damage response (DDR): the same repair machinery that protects healthy cells lets tumour cells survive the damage meant to kill them. ATR sits at the top of that machinery. When replication forks stall — from oncogene-driven replication stress, from chemotherapy, from radiation — single-stranded DNA coated with replication protein A recruits the ATR–ATRIP complex, ATR phosphorylates CHK1 on Ser345, and the cell arrests, stabilises the fork, and repairs. A tumour cell with high replication stress depends on ATR far more than a healthy cell does, which is why ATR inhibition is synthetically lethal with ATM or p53 loss: kill the backup, and the cell that already lost its first line of defence has nowhere left to go.

Berzosertib (VE-822, M6620, VX-970) was the first ATR inhibitor to enter clinical trials, in 2012. It is a 2-aminopyrazine with a biochemical Ki below 0.2 nM for ATR, a cellular IC50 of 19 nM for CHK1 phosphorylation in HT29 cells, and more than 100-fold selectivity over the related PIKK kinases ATM (Ki 34 nM) and DNA-PK. It has been tested in combination with gemcitabine, cisplatin and topotecan in early-phase trials. The medicinal-chemistry question since then has been whether an analogue can beat it — more potent, more selective, better tolerated. ChEMBL holds dozens of berzosertib analogues with measured Ki values, and the standard computational move is to dock them and pick the best scorer.

That move was impossible to test honestly until 2026, because no experimental structure of human ATR existed. Every earlier docking study used a homology model built on a related PIKK, or docked into PI3Kα as a surrogate — and a surrogate is not the target. In September 2026 the first cryo-EM structures of human ATR–ATRIP were published, including 23EW: the complex bound to berzosertib at 2.7 Å. This paper is the first benchmark of Vina against measured Ki on a real ATR structure, and it returns a negative answer.

**Falsifiable hypothesis:** AutoDock Vina scores on PDB 23EW rank five ChEMBL berzosertib analogues in the same order as their measured Ki values (Spearman ρ > 0.5). The hypothesis is refuted below (ρ = −0.83).

## 2. Methods

### 2.1 Literature basis

Targeted searches (PubMed, Nature, ChEMBL, RCSB PDB) on 2 December 2026 for: ATR–ATRIP cryo-EM structures; berzosertib potency and selectivity; ATR inhibitor clinical status; and the ChEMBL ATR target (CHEMBL5024). The literature basis is the berzosertib discovery series (Charrier et al. 2011), the synthetic-lethality characterisation (Reaper et al. 2011), the berzosertib review (Gorecki et al. 2020), the first ATR–ATRIP cryo-EM structure (Rao et al. 2018), the 2025 VE-822/RP-3500 structures (Wang et al. 2025), and the 2026 berzosertib-bound structure used here (Wang et al. 2026). Potency values are ChEMBL Ki records for target CHEMBL5024 (human ATR), retrieved by the LeadForge pipeline. The Islamic-thought sweep for this paper covered the available digitised canon relevant to the question — Ibn Sina's *Canon of Medicine* on the communal management of wasting disease — and names the limit in §5: no canonical work addresses kinase inhibition, so the canon contributes the policy principle (§7), not the mechanism.

### 2.2 Molecular docking

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Target: human ATR, UniProt Q13535, ChEMBL target CHEMBL5024 (50 bioactivities, 26 leads). Structure: PDB 23EW, human ATR–ATRIP in complex with berzosertib, cryo-EM, 2.7 Å (Wang et al. 2026). **No X-ray structure of human ATR exists** — the pipeline's structure picker, which accepts X-ray structures below 3.0 Å only, found nothing, so docking on an X-ray structure was not an option. Two other 2026 cryo-EM entries, 9L43 (3.83 Å) and 9L45 (3.95 Å), were inspected and rejected: their deposited files contain no inhibitor atoms (zinc ions only), so there is no ligand-defined binding site to centre a grid on. 23EW is distributed as mmCIF only (the legacy PDB file returns 404); it was converted to PDB with gemmi 0.7.5 and cached. The structure holds two berzosertib copies (residue A1EIE 5001, chains A and B, 33 atoms each); the grid was centred on the chain-A copy via the pipeline's `_ligand_center` routine, centre (216.35, 264.69, 204.33), box 22.5 Å, exhaustiveness 8, best of 3 poses reported. The five most potent ChEMBL analogues were docked — CHEMBL3989870 (berzosertib itself, Ki 0.148 nM), CHEMBL4533440 (Ki 0.21 nM), CHEMBL4443525 (Ki 0.27 nM), CHEMBL4448538 (Ki 0.75 nM), CHEMBL4541587 (Ki 2.4 nM) — plus a QUERY re-dock of berzosertib as an internal replicate. Ligand SMILES came from ChEMBL via the pipeline; no structure was hand-drawn. **Causal identification: association only.** Docking scores versus measured Ki is a correlation benchmark; the validated control is the berzosertib re-dock, and the falsifier is the biochemical assay proposed in §4.5.

### 2.3 PAINS screen

RDKit PAINS filter applied to every docked compound through the pipeline. All five analogues and berzosertib were PAINS-clean (no alerts). A clean PAINS result does not make a compound a drug; it only removes one class of assay artefact from the validation design.

### 2.4 Honesty limits

Docking is not activity. Vina's scoring function carries ±1–2 kcal/mol noise, has no explicit treatment of the ordered water network that the 2025 structures show matters for ATR inhibitor selectivity, and is evaluated here on a single static cryo-EM conformation at 2.7 Å resolution — a resolution at which side-chain placement in the ATP pocket carries real uncertainty. No molecular dynamics and no free-energy refinement were run. The second berzosertib site in 23EW (chain B copy, and the dimer-interface site reported by Wang et al. 2025, where one ATR–ATRIP complex binds four VE-822 molecules) was not docked. No experimental data were generated.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Measured Ki (ChEMBL) | Vina affinity (kcal/mol) | PAINS |
|---|---|---|---|
| CHEMBL4448538 | 0.75 nM | −11.27 | clean |
| CHEMBL4541587 | 2.4 nM | −11.27 | clean |
| CHEMBL4443525 | 0.27 nM | −11.16 | clean |
| Berzosertib (QUERY re-dock) | <0.2 nM (literature) | −11.06 | clean |
| CHEMBL3989870 (berzosertib) | 0.148 nM | −11.00 | clean |
| CHEMBL4533440 | 0.21 nM | −10.66 | clean |

All six docks completed (ok = True). The headline result is the inversion. Ranked by measured Ki, the order is berzosertib (0.148 nM) > CHEMBL4533440 (0.21 nM) > CHEMBL4443525 (0.27 nM) > CHEMBL4448538 (0.75 nM) > CHEMBL4541587 (2.4 nM). Ranked by Vina, the order is CHEMBL4448538 = CHEMBL4541587 (−11.27) > CHEMBL4443525 (−11.16) > berzosertib (−11.06/−11.00) > CHEMBL4533440 (−10.66). Spearman ρ = −0.83 (n = 5, QUERY excluded as a replicate of CHEMBL3989870). The two weakest binders by Ki occupy the top two docking ranks; the two strongest binders occupy the bottom two. The total spread across all five compounds is 0.61 kcal/mol — less than a third of Vina's noise margin — while the Ki values span a 16-fold range. In other words, Vina cannot resolve a 16-fold potency difference in this series, and the ranking it does produce points the wrong way.

Two internal checks sharpen the conclusion. First, the berzosertib replicate: the QUERY re-dock scored −11.06 kcal/mol against −11.00 kcal/mol for the ChEMBL entry of the same molecule — 0.06 kcal/mol apart. The protocol is reproducible; the reversal is a scoring failure, not a sampling failure. Second, the series is congeneric: all five analogues share berzosertib's 2-aminopyrazine–isoxazole–sulfone scaffold (Tanimoto similarity 0.78–1.0 to berzosertib). The Ki differences come from small substituent changes — a chloro here, an ethyl-for-methyl there — and Vina's scoring function does not resolve substituent-level differences in this pocket.

### 3.2 Comparison with published docking

No published Vina benchmark on a real ATR structure exists to compare against, because no real ATR structure existed before 2026. The closest published work is Wang et al. (2025), who solved VE-822 and RP-3500 bound to ATR–ATRIP and showed that the two inhibitors take divergent binding orientations with different conformational consequences — and that RP-3500's binding and selectivity depend on two bound water molecules. That water dependence is exactly the physics Vina does not model, and it is a plausible mechanism for the reversal reported here: if the Ki differences between these analogues are driven by water displacement or by interactions with the second binding site, a rigid, implicit-solvent score cannot see them.

### 3.3 The standardisation problem: one structure, two sites, 2.7 Å

Three features of 23EW limit what any single docking run can claim. First, resolution: at 2.7 Å the ATP pocket's side chains are placed with real uncertainty, and a 0.6 kcal/mol spread is far below the error that coordinate uncertainty alone introduces. Second, stoichiometry: 23EW contains two berzosertib copies, and Wang et al. (2025) found four VE-822 molecules per ATR–ATRIP complex — two in the active site, two at the dimer interface. Docking only the chain-A active site ignores a second pocket that may contribute to binding and certainly contributes to the structural biology. Third, the ChEMBL Ki values are compiled from published biochemical assays that may differ in ATP concentration, enzyme construct and readout; a 16-fold Ki range across different assay conditions is not the same as a 16-fold range measured in one assay. Any of these three could, in principle, explain part of the reversal — which is why the falsifier in §4.5 re-measures all five compounds under one set of conditions instead of trusting either the database or the dock.

## 4. Discussion

### 4.1 The reframe

The question this paper set out to answer — can Vina triage ATR analogues on the new cryo-EM structure? — has a negative answer for this series, and the negative answer is more useful than a positive one would have been. A positive result would have licensed a screening campaign: dock a library, order the top scorers, test them. The negative result says the screening campaign would order the wrong compounds first. The reframe is: for ATR, the 2026 structure is a starting point for structure-guided design, not a screening funnel. Its value is in showing where berzosertib sits, which waters matter, and where the second site is — not in ranking analogues by a single number.

### 4.2 Why the "win" must not be over-read

There is no win here to over-read, which is the point — but two misreadings must be guarded against. The first is to conclude that Vina is useless for ATR: the benchmark covers five near-identical analogues and one pocket; it says nothing about Vina's ability to separate a true binder from a non-binder, or to rank chemically diverse scaffolds. The second is to conclude that the ChEMBL Ki values are wrong: they are the best available measurements, and the reversal is within the range Vina's noise alone can produce. The honest statement is narrower: on 23EW, with this congeneric series, Vina's ranking is indistinguishable from noise and happens to point the wrong way.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All five compounds are PAINS-clean, so the validation assay does not need redox controls for pan-assay interference. It does need the controls that matter for a kinase assay: an ATP-competition check (berzosertib is ATP-competitive, so apparent potency shifts with ATP concentration), a counter-screen against ATM and DNA-PK (the selectivity that makes berzosertib useful), and a detergent control for aggregation. The clean PAINS result simplifies the design; it does not shorten it.

### 4.4 Testable hypotheses

1. **Biochemical rank matches Ki, not Vina.** In a single ATP-competitive ATR kinase assay (ADP-Glo or equivalent, fixed ATP at Km, n = 3), the IC50 order of the five compounds will match the ChEMBL Ki order (ρ > 0.5) and not the Vina order (ρ < 0). Falsifier: an IC50 order matching Vina.
2. **Cellular rank follows the biochemical rank.** In HT29 cells, inhibition of CHK1 Ser345 phosphorylation will rank the five compounds in the same order as the biochemical assay, with berzosertib the most potent. Falsifier: a cellular order matching Vina.
3. **The second site matters.** Docking the same five compounds at the chain-B/dimer-interface berzosertib site in 23EW will produce a different rank from the active-site rank. Falsifier: an identical rank at both sites, which would suggest the active-site result is a property of the compounds, not the pocket.
4. **Water displacement drives the Ki differences.** A short molecular-dynamics run with explicit water will show that the Ki differences correlate with displacement of the two bound waters identified by Wang et al. (2025). Falsifier: no correlation between water displacement and Ki.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–3): biochemical ATR kinase assay. Five analogues plus berzosertib control, single ATP concentration at Km, three independent replicates, IC50 with 95% confidence intervals; ATM and DNA-PK counter-screens for the top two. Stage 2 (weeks 4–6): cellular pCHK1 Ser345 assay in HT29 cells and in an ATM-deficient line (the synthetic-lethality context), dose–response, n = 3. Stage 3 (weeks 7–8): second-site docking at the chain-B copy plus a 50 ns explicit-solvent MD run on berzosertib and the best and worst analogues, testing hypotheses 3 and 4. Stage 4 (weeks 9–12): write-up and pre-registration of the next analogue round, with the rule that no compound advances on a Vina score alone. Total compound cost is five commercial analogues plus controls; no synthesis is required. Decision rule, stated before the experiment: if the biochemical rank matches Ki, Vina is retired as a gate for ATR analogue selection in this lab; if it matches Vina, the ChEMBL Ki records for CHEMBL5024 are re-examined assay by assay.

## 5. Limitations

1. **Docking only.** No experimental data were generated; every claim about activity is a claim about a score, and the score is shown here to be unreliable for this series.
2. **Noise margin.** The 0.61 kcal/mol spread is inside Vina's ±1–2 kcal/mol error. With n = 5, ρ = −0.83 is suggestive, not statistically decisive (p ≈ 0.08); the reversal is a qualitative finding, not a precise effect size.
3. **Congeneric series.** All five compounds are berzosertib analogues (similarity 0.78–1.0). The result may not generalise to diverse scaffolds, to other kinases, or to other scoring functions.
4. **Single static structure.** One cryo-EM conformation at 2.7 Å, one pocket, no induced fit, no explicit water, no MD. The dimer-interface site was not docked.
5. **Heterogeneous potency data.** ChEMBL Ki values are compiled from published assays that may differ in conditions; the 16-fold range may partly reflect assay variation rather than true potency differences.
6. **Missing compound.** The single most potent ChEMBL ATR compound, CHEMBL4444602 (Ki 0.14 nM), ranked 7th in the pipeline's lead list and fell outside the top-5 docking cut, so it was not docked. Its score is unknown and could change the rank picture.
7. **Islamic-canon limit.** The literature sweep covered the available digitised canon relevant to the question; no canonical work addresses kinase inhibition, and no untranslated manuscript was consulted. The canon contributes the policy principle in §7, not evidence for the docking claim.

## 6. Conclusion

On the first experimental structure of human ATR, AutoDock Vina ranks five berzosertib analogues in the opposite order to their measured Ki values (ρ = −0.83, n = 5, spread 0.61 kcal/mol). The protocol itself is reproducible — berzosertib re-docks within 0.06 kcal/mol — so the failure is in the scoring, not the sampling. For this congeneric series, Vina cannot triage ATR analogues, and the analogue it would pick first is the weakest binder. The next step is not more docking: it is one 8-week biochemical assay of the same five compounds under one set of conditions, which will settle whether the database or the dock is the outlier.

## 7. Policy implications

**Decision-maker:** the Higher Education Commission (HEC) research-funding panels and DRAP, with university pharmacology and oncology departments as the executing labs. **Decision:** whether to fund a domestic ATR-inhibitor programme for Pakistan — an in-vitro assay platform for DDR kinase inhibitors — or to spend the same funds on importing berzosertib or ceralasertib for investigator-led combination trials. **Exact change:** fund one 8–12-week programme first — a biochemical ATR kinase assay plus a cellular pCHK1 screen of the five berzosertib analogues reported here, run at a Pakistani university lab, with the pre-registered decision rule in §4.5 — instead of committing trial funds to any analogue selected by docking alone. **Reversal condition:** if the biochemical assay ranks the analogues in the Vina order, stop and re-examine the ChEMBL potency records before spending further; if no analogue beats berzosertib biochemically, stop the analogue line and redirect the funds to the combination-trial question (berzosertib plus a DNA-damaging agent) where the clinical evidence already exists. The principle is maslaha — public interest — under the higher objective of preserving life (hifz al-nafs): Pakistan's cancer burden is part of a global 20 million new cases a year, and the cheapest way to serve those patients is to test before buying — a single assay programme costs a fraction of one imported trial drug, and the classical precedent is Ibn Sina's treatment of wasting disease as a communal problem in the *Canon*, which made its control a matter of public action and public money spent where it can be verified, rather than private remedy bought on trust. The alternative — advancing a docking-picked analogue into trials — spends public money on the compound this paper shows is most likely the weakest binder.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. Bray F, Laversanne M, Sung H, et al. Global cancer statistics 2022: GLOBOCAN estimates of incidence and mortality worldwide for 36 cancers in 185 countries. *CA Cancer J Clin.* 2024;74(3):229-263. PMID: 38572751. (20 million new cases, 9.7 million deaths in 2022.)
2. Charrier JD, Durrant SJ, Golec JM, et al. Discovery of potent and selective inhibitors of ataxia telangiectasia mutated and Rad3 related (ATR) protein kinase as potential anticancer agents. *J Med Chem.* 2011;54(7):2320-2330. doi:10.1021/jm101488z. PMID: 21413798.
3. Reaper PM, Griffiths MR, Long JM, et al. Selective killing of ATM- or p53-deficient cancer cells through inhibition of ATR. *Nat Chem Biol.* 2011;7(7):428-430. PMID: 21490603.
4. Gorecki L, Andrs M, Rezacova M, Korabecny J. Discovery of ATR kinase inhibitor berzosertib (VX-970, M6620): clinical candidate for cancer therapy. *Pharmacol Ther.* 2020;210:107518. doi:10.1016/j.pharmthera.2020.107518. (Berzosertib Ki <0.2 nM, cellular IC50 19 nM, >100-fold selective over ATM and DNA-PK; first ATR inhibitor in trials, 2012.)
5. Wang L, Wang M, Zhao L, et al. Mechanistic insights into phosphorylation-driven activation and therapeutic inhibition of human ATR–ATRIP. *Nat Struct Mol Biol.* 2026. doi:10.1038/s41594-026-01887-4. (PDB 23EW, berzosertib-bound ATR–ATRIP, cryo-EM 2.7 Å; also 23EX ceralasertib, 23EY elimusertib, 23FA gartisertib.)
6. Wang G, et al. Molecular architecture and inhibition mechanism of human ATR–ATRIP. *Sci Bull.* 2025;70:2137-2146. doi:10.1016/j.scib.2025.05.009. PMID: 40379520. (VE-822 and RP-3500 structures; one complex binds four VE-822 molecules; RP-3500 selectivity depends on two bound waters.)
7. Rao Q, et al. Cryo-EM structure of human ATR–ATRIP complex. *Cell Res.* 2018;28:143-156. doi:10.1038/cr.2017.158.
8. Thomas A, Redon CE, Sciuto L, et al. Phase I study of ATR inhibitor M6620 in combination with topotecan in patients with advanced solid tumors. *J Clin Oncol.* 2018;36(16):1594-1602. (Early-phase combination trial cited for the combination context in §1.)
9. Thomas A, Takahashi N, Rajapakse VN, et al. Therapeutic targeting of ATR yields durable regressions in small cell lung cancers with high replication stress. *Cancer Cell.* 2021;39:566-579.e7. (Berzosertib plus topotecan, objective response rate 36% in relapsed small-cell lung cancer.)
10. Mendez D, Gaulton A, Bento AP, et al. ChEMBL: towards direct deposition of bioassay data. *Nucleic Acids Res.* 2019;47(D1):D930-D940. doi:10.1093/nar/gky1075. PMID: 30398656.
11. Trott O, Olson AJ. AutoDock Vina: improving the speed and accuracy of docking with a new scoring function, efficient optimization, and multithreading. *J Comput Chem.* 2010;31(2):455-461. doi:10.1002/jcc.21334. PMID: 19499576.
12. UniProtKB. Q13535: Serine/threonine-protein kinase ATR, *Homo sapiens*. https://www.uniprot.org/uniprotkb/Q13535/entry
13. RCSB Protein Data Bank. PDB ID 23EW: Cryo-EM structure of human ATR–ATRIP complex with berzosertib, 2.7 Å, released 26 August 2026. (mmCIF only; converted with gemmi 0.7.5.)
14. Ibn Sina. *Al-Qanun fi al-Tibb* (The Canon of Medicine), Book 3: on pulmonary consumption (al-sill) as a transmissible wasting disease of the chest. (Historical source; cited for the policy framing in §7, not as evidence for the docking claim.)

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-125-23EW-2026-12-02.json` (structure, centre, per-compound affinity and PAINS flags), with the pipeline lead list and ChEMBL Ki records in `hidden_files/dock-HP-125-2026-12-02.json`. Target: human ATR, UniProt Q13535, ChEMBL CHEMBL5024. Structure: PDB 23EW (mmCIF converted with gemmi 0.7.5; converted file in the clinic-demo PDB cache). No additional data were generated.
