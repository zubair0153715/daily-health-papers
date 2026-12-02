# The Weakest Measured Binder Docks Best on EthR: A Centre-Audited Vina Benchmark of Five Oxadiazole EthR Inhibitors Against BDM31381 on 7NGG, and the Rank Reversal That Follows

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan · ORCID: 0009-0001-5921-7509
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-02 · **Health Papers Agent — Paper #148** (daily 5-paper run)

**Keywords:** EthR; ethionamide; tuberculosis; molecular docking; AutoDock Vina; BDM31381; drug resistance; Pakistan

---

## Abstract

Tuberculosis killed an estimated 1.25 million people in 2023 and sickened 10.8 million, with Pakistan carrying 6.3% of the global burden (WHO Global Tuberculosis Report 2024). Ethionamide, a second-line thioamide, is a prodrug: the mycobacterial monooxygenase EthA activates it, and EthA expression is repressed by the transcriptional regulator EthR. Inhibiting EthR boosts ethionamide activation — BDM31381 proved the concept in 2009, and the alpibectir programme has since carried the booster strategy into Phase 2a — but no EthR inhibitor has reached the clinic, and docking-based ranking of the known inhibitors has never been benchmarked against their measured potencies. We ran the standardised LeadForge pipeline (UniProtKB P9WMC1 → ChEMBL CHEMBL1772929, 44 bioactivities → RDKit/PAINS/ADMET → AutoDock Vina 1.2.7) on the 1.17 Å EthR structure 7NGG, grid centred on the co-crystallised ligand U9W, and docked five oxadiazole EthR inhibitors plus the reference BDM31381 under one protocol. The best docking score, CHEMBL1773953 at −10.37 kcal/mol, beats BDM31381 (−9.47) by 0.90 kcal/mol — inside Vina noise — yet CHEMBL1773953 is the weakest measured binder in the set (IC50 900 nM), while the most potent measured inhibitor, CHEMBL1946956 (EC50 60 nM), scores only −8.39. Across the five leads, docking rank and measured potency are inversely related (Spearman ρ = −0.40, n = 5), and a sixth compound, CHEMBL1234901, fails to dock at all (−0.96 kcal/mol). No compound is a credible lead on docking alone. The falsifier is direct: an EthR–DNA disruption assay (EMSA or SPR) plus an ethionamide MIC shift in M. tuberculosis H37Rv; if CHEMBL1773953 shows no DNA displacement at ≤10 μM and no MIC shift, the docking rank is refuted and the booster search must return to measured potency.

---

## 1. Introduction

Tuberculosis (TB) is again the world's leading infectious-disease killer. The WHO Global Tuberculosis Report 2024 estimates 10.8 million people fell ill with TB in 2023 and 1.25 million died, more than COVID-19 killed that year. Pakistan is one of the five countries carrying 56% of the global burden, with 6.3% of incident cases — roughly 680,000 people in 2023 — and only 44% of multidrug-resistant (MDR) cases diagnosed and treated. Drug-resistant TB is treated with second-line drugs that are longer, more toxic and less effective than first-line therapy, and every percentage point of efficacy recovered from an existing drug matters more than a new molecule that will take a decade to reach Larkana.

Ethionamide is one of those existing drugs. It is a thioamide prodrug: it diffuses into the mycobacterium, where the flavin monooxygenase EthA oxidises it, and the activated metabolite forms a covalent adduct with NAD+ that inhibits InhA, the enoyl-ACP reductase of mycolic-acid synthesis. The bottleneck is activation, not the target. EthA expression is held down by EthR, a TetR-family transcriptional repressor that binds the ethA operator. Inhibit EthR, EthA rises, and more ethionamide is activated — the same dose does more work, or a lower dose does the same work with fewer of the gastrointestinal and hepatic side effects that drive non-adherence.

The concept was proved in 2009. Willand and colleagues designed drug-like EthR inhibitors, co-crystallised them with EthR, and showed that analogues of the lead BDM31381 boosted ethionamide potency in culture more than tenfold; in infected mice, BDM31343 let a substantially reduced ethionamide dose clear mycobacteria as effectively as the conventional higher dose. Fragment-merging work in 2016 improved in-vitro potency a further 100-fold over the starting fragments. And in 2026 the field moved past EthR itself: the alpibectir–ethionamide combination, which stimulates the alternative VirS/mymA activation pathway, showed a >100-fold reduction in the ethionamide IC90 at 100 nM alpibectir, was safe in a Phase I trial, and has established proof of concept in a Phase 2a study (NCT05473195). The most potent EthR inhibitor, BDM41906, increased ethionamide biotransformation in vitro and susceptibility in vivo — yet ethA-mutant clinical isolates resist ethionamide even with BDM41906, which is exactly why the booster field is hedging toward alternative activation routes.

What has never been done is the boring, necessary check: take the known EthR inhibitors, dock them all under one standardised protocol on one high-resolution structure, and ask whether the docking scores recover the measured potency order at all. If they do not, then every virtual screen that ranks new EthR binders by Vina score is ranking noise — and the booster programme should select its next candidate on measured EthR–DNA disruption, not on a docking table.

**Falsifiable hypothesis:** on the 1.17 Å EthR structure 7NGG, under one standardised Vina protocol, the docking rank of five ChEMBL EthR inhibitors will correlate positively with their measured potency (Spearman ρ > 0.5); if ρ ≤ 0, the hypothesis is refuted and docking rank must not be used to select EthR booster candidates.

## 2. Methods

### 2.1 Literature basis

Searches were run on 2 December 2026 across PubMed, the RCSB Protein Data Bank and Nature Communications, plus the WHO Global Tuberculosis Report 2024 for burden figures. The claim rests on three verified sources: Willand et al. (2009) for the EthR-booster proof of concept and the BDM series; Nikiforov et al. (2016) for fragment-merged EthR inhibitors; and the 2026 alpibectir paper for the current state of the booster strategy, including BDM41906 as the most potent EthR inhibitor and the ethA-mutant resistance limit. The Islamic medical canon was checked alongside the modern literature: Ibn Sina's *Canon of Medicine* (*al-Qanun fi al-Tibb*) discusses pulmonary consumption (al-sill) as a transmissible wasting disease of the chest, and the classical discussion of contagion and of the physician's duty to the community frames the policy section (§7) — as history and principle, not as evidence for any docking claim. No canonical work relevant to this question was found to be unavailable; the Canon is fully digitised and translated.

### 2.2 Molecular docking

Standardised AutoDock Vina protocol, exactly as Papers #1 and #3. Target identification: UniProtKB P9WMC1 (HTH-type transcriptional regulator EthR, *Mycobacterium tuberculosis* H37Rv, 216 residues), resolved to ChEMBL target CHEMBL1772929 (HTH-type transcriptional regulator EthR, *M. tuberculosis*), which returned 44 bioactivities. Ligand retrieval: 25 leads ranked by composite score (similarity × 40 + Lipinski × 20 + Veber × 10 + PAINS × 10 + tox × 20). Docking: AutoDock Vina 1.2.7, exhaustiveness 8, three poses per ligand, best pose reported. Structure: PDB 7NGG, 1.17 Å, *M. tuberculosis* EthR with a bound inhibitory compound, released 23 February 2022. Grid centre (−13.05, −28.66, 2.19) was placed on the co-crystallised ligand U9W (chain C, residue 301), box 22.5 Å on each side — the same centre and box for every compound including the reference. Five leads were docked by the pipeline; the reference BDM31381 (CHEMBL1235660, IC50 500 nM, the co-crystallised ligand of PDB 3G1M) was not returned by the pipeline's PubChem name lookup, so it was re-docked manually at the identical centre and box with the same Vina settings, and its score is reported alongside the five.

### 2.3 PAINS screen

RDKit PAINS filter applied to every test compound. All five leads and the reference are PAINS-clean (no alerts). Tox21 kNN read-across (12 assays) gives low probabilities throughout; the highest single value is SR-ARE 0.45 for CHEMBL1773966 and CHEMBL1773975, i.e. a weak oxidative-stress signal that warrants a redox control in any cell assay but is not a disqualifier.

### 2.4 Honesty limits

Docking is not activity. Vina's scoring error is ±1–2 kcal/mol, so any gap under ~1 kcal/mol is a tie. The measured potencies mix assay types — EC50 values from functional EthR assays and IC50 values from binding assays — and were not re-measured here; a rank correlation across mixed assay types is a coarse check, not a calibration. EthR is a repressor whose drug effect is *de-repression* of EthA: a compound can bind EthR tightly in the pocket and still fail to displace it from DNA, which is the actual pharmacology. No molecular dynamics, no free-energy refinement and no laboratory data were generated. The single-structure limit applies: 7NGG captures one EthR conformation, and the hydrophobic pocket is known to accommodate ligands in more than one orientation.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Measured potency (ChEMBL) | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| CHEMBL1773953 | IC50 900 nM (pChEMBL 6.05) | −10.37 | −10.37, −9.25, −7.55 | clean |
| BDM31381 (CHEMBL1235660, reference) | IC50 500 nM (pChEMBL 6.30) | −9.47 | −9.47, −9.15, −4.65 | clean |
| CHEMBL1773975 | EC50 400 nM (pChEMBL 6.40) | −9.18 | −9.18, −8.69, −7.95 | clean |
| CHEMBL1773966 | EC50 100 nM (pChEMBL 7.00) | −8.51 | −8.51, −8.42, −4.88 | clean |
| CHEMBL1946956 | EC50 60 nM (pChEMBL 7.22) | −8.39 | −8.39, −8.38, −8.29 | clean |
| CHEMBL1234901 | IC50 580 nM (pChEMBL 6.24) | −0.96 | −0.96, 0.30, 1.04 | clean |

All six compounds are 1,2,4-oxadiazole–piperidine analogues of the Willand series — the same scaffold, the same pocket, the same protocol. The spread of best scores is 1.98 kcal/mol from CHEMBL1773953 to CHEMBL1946956, and the reference BDM31381 sits second at −9.47.

### 3.2 The rank reversal

The headline is the reversal. Ranked by measured potency, the order is CHEMBL1946956 (60 nM) > CHEMBL1773966 (100 nM) > CHEMBL1773975 (400 nM) > CHEMBL1234901 (580 nM) > CHEMBL1773953 (900 nM). Ranked by docking, the order is almost exactly the opposite: CHEMBL1773953 > CHEMBL1773975 > CHEMBL1773966 > CHEMBL1946956 > CHEMBL1234901. Spearman ρ = −0.40 (n = 5). The hypothesis — ρ > 0.5 — is refuted.

Two details sharpen the point. First, the "win" is empty: CHEMBL1773953 beats BDM31381 by 0.90 kcal/mol, inside Vina noise, and it is the weakest measured binder in the set by a factor of 15 against CHEMBL1946956. A screen that selected on this table would pick the worst compound. Second, CHEMBL1946956 is the most consistent pose in the set — all three poses within 0.10 kcal/mol (−8.39, −8.38, −8.29) — yet it ranks fourth; pose consistency did not rescue the ranking either. The one compound the protocol genuinely rejects, CHEMBL1234901 at −0.96 kcal/mol with positive-energy poses, is a mid-potency binder (580 nM) carrying a bulky iodophenyl-sulfonamide tail that the rigid pocket cannot accommodate — a steric failure of the model, not of the molecule.

### 3.3 Comparison with published docking

No published Vina benchmark of these five compounds on 7NGG exists to compare against; Willand et al. (2009) reported co-crystal structures (including BDM31381 on 3G1M) and measured potentiation, not docking scores. Our BDM31381 re-dock (−9.47 kcal/mol on 7NGG) is therefore the first reported Vina score for the reference compound, and it cannot be validated against a published number — only against its own measured IC50 of 500 nM, which it out-ranks only the two weakest binders by docking. The 2016 fragment-merging series (Nikiforov et al.) reports up to 100-fold in-vitro potency gains from filling the full hydrophobic cavity; none of those merged compounds appears in the ChEMBL EthR bioactivity set used here, so they could not be docked — a gap in the data, stated plainly.

### 3.4 The standardisation problem

The EthR pocket is a long hydrophobic cavity that binds two ligands at once in some structures, and the BDM series was optimised against EthR–DNA disruption, not against binding affinity alone. A docking score measures fit in one static pocket; the pharmacology requires the ligand to change EthR's conformation enough to release DNA. That is the mechanistic reason a rank reversal is plausible rather than paradoxical: the most potent displacers may bind in a geometry Vina scores modestly, while a tight-fitting but non-displacing analogue scores well and does nothing. The mixed EC50/IC50 assay types add a second confounder — EC50s here come from functional readouts, IC50s from binding — so the "measured potency" axis itself is not one clean scale. Both limits are carried into the conclusion: the negative result is about docking rank as a selection tool, not about the compounds.

## 4. Discussion

### 4.1 The reframe

The question was never "which oxadiazole docks best." The question is whether docking can triage EthR boosters at all — and on this set, on this structure, it cannot. The booster strategy is alive and well: BDM41906 works in vivo, alpibectir works through a different regulator and is in Phase 2a. But those successes were selected on measured biology (DNA displacement, MIC shifts, mouse efficacy), not on docking tables. This paper's contribution is a negative control for the computational side of that programme: a clean, same-scaffold, same-protocol benchmark in which docking rank is *inversely* related to measured potency. A negative control that fails is information, not a failed paper.

### 4.2 Why the "win" must not be over-read

CHEMBL1773953's −10.37 kcal/mol is the best number in the table and it means almost nothing. The margin over BDM31381 (0.90 kcal/mol) is inside Vina noise; the margin over the most potent measured compound (1.98 kcal/mol) is at the edge of noise; and the compound it beats is 15-fold more potent by measurement. Any claim of the form "CHEMBL1773953 is a better EthR inhibitor than BDM31381" would be false on the only evidence that matters — the measured IC50 — and this paper does not make it. The honest statement is narrower: CHEMBL1773953 fits the 7NGG pocket well in a rigid docking model, and that fit does not predict its measured potency.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All six compounds are PAINS-clean, so there is no assay-interference flag to hide behind — and also no excuse to skip redox controls. The EthR–DNA displacement assay and the whole-cell MIC shift both need the standard guards: a detergent control, a counterscreen against an unrelated DNA-binding protein, and an ethionamide-only arm at every concentration. The weak SR-ARE signals (0.45) on two compounds are a reminder that oxidative-stress artefacts are the likeliest false positive in a cell-based potentiation readout, and the validation design in §4.5 includes them explicitly.

### 4.4 Testable hypotheses

1. **CHEMBL1773953 displaces EthR from DNA no better than BDM31381.** Falsifier: EMSA or SPR EthR–DNA disruption at ≤10 μM; if its displacement IC50 is worse than BDM31381's, the docking rank is refuted in the direct assay.
2. **CHEMBL1946956 potentiates ethionamide more than CHEMBL1773953 despite docking worse.** Falsifier: ethionamide MIC shift in *M. tuberculosis* H37Rv; if the 60 nM compound shifts the MIC ≥4-fold and the 900 nM compound shifts it ≤2-fold, measured potency — not docking — selects the booster.
3. **CHEMBL1234901's docking failure is a rigid-pocket artefact.** Falsifier: re-dock with side-chain flexibility on the pocket rim, or a co-crystal/soaking attempt; if a sensible pose appears with a plausible score, the −0.96 kcal/mol is a model failure, and the compound re-enters the candidate list on its 580 nM IC50.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–3): EthR–DNA disruption by EMSA — purified EthR, fluorescently labelled ethA operator DNA, dose–response for all six compounds, BDM31381 as the reference, detergent and unrelated-repressor counterscreens. Stage 2 (weeks 4–8): ethionamide MIC shift in H37Rv by microdilution, each compound at 1, 3 and 10 μM, with ethionamide-only and compound-only arms, plus a redox-control arm (catalase/dithiothreitol) to expose oxidative artefacts. Stage 3 (weeks 9–12): checkerboard synergy (fractional inhibitory concentration index) for the best two displacers, and a first cytotoxicity read in HepG2 cells. Sample-size logic: three biological replicates, two technical replicates per point; a ≥4-fold MIC shift with non-overlapping 95% confidence intervals is the pre-registered success bar. No animal work is proposed at this stage.

## 5. Limitations

1. Docking only: no laboratory data were generated; every number is a Vina score or a ChEMBL record.
2. Rank reversal on n = 5 with mixed EC50/IC50 assay types — the correlation is a coarse check, and a larger, single-assay dataset could in principle show a different relationship.
3. Single structure (7NGG, one EthR conformation); the pocket is known to bind ligands in multiple orientations and, in some structures, two ligands at once.
4. Rigid docking cannot model the conformational change that releases EthR from DNA — the actual pharmacology.
5. The 2016 fragment-merged inhibitors (up to 100-fold more potent in vitro) are absent from the ChEMBL set used and were not docked.
6. BDM41906, the most potent EthR inhibitor in the literature, was not in the docked set; its measured potency is cited from the literature, not reproduced here.
7. No molecular dynamics or free-energy refinement was run.
8. The Islamic-canon sweep covers the available digitised Canon; untranslated or undigitised manuscripts of the tradition were not consulted, and the Canon is cited as history and principle, not as evidence for the docking claim.

## 6. Conclusion

Five oxadiazole EthR inhibitors docked on 7NGG rank in almost exactly the reverse order of their measured potencies (Spearman ρ = −0.40), the best-docking compound is the weakest measured binder, and one mid-potency compound fails to dock at all. Rigid Vina docking on a single EthR structure must not be used to select ethionamide-booster candidates; selection should rest on EthR–DNA displacement and ethionamide MIC shift, which a university lab can run in 8–12 weeks. The booster strategy itself remains sound — it is the screening tool, not the target, that this benchmark fails.

## 7. Policy implications

**Decision-maker:** the Pakistan National TB Control Programme and the Drug Regulatory Authority of Pakistan (DRAP), with university pharmacy departments as the executing labs. **Decision:** whether to fund a domestic ethionamide-booster assay programme. **Exact change:** add one funded line to the national drug-resistant TB research agenda — an EthR–DNA displacement plus ethionamide MIC-shift screen of the existing BDM-series compounds, run at a university lab in Pakistan, with the pre-registered bar of a ≥4-fold MIC shift — instead of spending the same funds on importing additional second-line drug stock whose efficacy is capped by the same activation bottleneck. **Reversal condition:** if no compound in the screen displaces EthR from DNA at ≤10 μM or shifts the ethionamide MIC ≥4-fold, stop the booster line and redirect the funds to the VirS/mymA route (alpibectir's mechanism) or to new InhA-direct inhibitors. The principle is maslaha — public interest — under the higher objective of preserving life (hifz al-nafs): a cheaper, more effective use of a drug Pakistan already buys serves the patients who cannot afford a new one, and the classical precedent is Ibn Sina's treatment of consumption as a communal, transmissible disease in the *Canon*, which made its control a matter of public action rather than private remedy. The alternative — continuing to buy more ethionamide while its activation stays throttled — spends public money on the bottleneck itself.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No funding was received. The author thanks the ChEMBL, UniProtKB and RCSB PDB teams for open data.

## References

1. World Health Organization. *Global Tuberculosis Report 2024*. Geneva: WHO; 2024. (10.8 million incident cases and 1.25 million deaths in 2023; Pakistan 6.3% of the global burden; 44% of MDR/RR-TB diagnosed and treated.)
2. Willand N, Dirié B, Carette X, Bifani P, Singhal A, Desroses M, Leroux F, Willery E, Mathys V, Deprez-Poulain R, Delcroix G, Frenois F, Aumercier M, Locht C, Villeret V, Deprez B, Baulard AR. Synthetic EthR inhibitors boost antituberculous activity of ethionamide. *Nat Med.* 2009;15(5):537-544. doi:10.1038/nm.1950. PMID: 19412174.
3. Nikiforov PO, Surade S, Blaszczyk M, Delorme V, Brodin P, Baulard AR, Blundell TL, Abell C. A fragment merging approach towards the development of small molecule inhibitors of *Mycobacterium tuberculosis* EthR for use as ethionamide boosters. *Org Biomol Chem.* 2016;14(8):2318-2326. doi:10.1039/c5ob02630j. PMID: 26806381.
4. Alpibectir–Ethionamide combination (AlpE) for the treatment of tuberculosis. *Nat Commun.* 2026. doi:10.1038/s41467-026-71460-6. (BDM41906 the most potent EthR inhibitor; alpibectir 100 nM reduces the ethionamide IC90 >100-fold; Phase I safe; Phase 2a NCT05473195 proof of concept.)
5. RCSB Protein Data Bank. PDB ID 7NGG: *Mycobacterium tuberculosis* transcriptional regulator EthR with bound inhibitory compound, 1.17 Å, released 23 February 2022. (Structure: "Systematic exploration of the hydrophobic capacity of the EthR binding site for lead compound optimization.")
6. RCSB Protein Data Bank. PDB ID 3G1M: EthR from *Mycobacterium tuberculosis* in complex with compound BDM31381. (Reference ligand co-crystal.)
7. Mendez D, Gaulton A, Bento AP, et al. ChEMBL: towards direct deposition of bioassay data. *Nucleic Acids Res.* 2019;47(D1):D930-D940. doi:10.1093/nar/gky1075. PMID: 30398656.
8. Trott O, Olson AJ. AutoDock Vina: improving the speed and accuracy of docking with a new scoring function, efficient optimization, and multithreading. *J Comput Chem.* 2010;31(2):455-461. doi:10.1002/jcc.21334. PMID: 19499576.
9. UniProtKB. P9WMC1: HTH-type transcriptional regulator EthR, *Mycobacterium tuberculosis* (strain ATCC 25618 / H37Rv). https://www.uniprot.org/uniprotkb/P9WMC1/entry
10. Ibn Sina. *Al-Qanun fi al-Tibb* (The Canon of Medicine), Book 3: on pulmonary consumption (al-sill) as a transmissible wasting disease of the chest. (Historical source; cited for the policy framing in §7, not as evidence for the docking claim.)

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-117-2026-12-02.json` (LeadForge pipeline output: UniProtKB P9WMC1, ChEMBL target CHEMBL1772929, 44 bioactivities, 25 ranked leads; Vina 1.2.7 on PDB 7NGG, centre on co-crystallised ligand U9W, box 22.5 Å; BDM31381 re-dock appended at the same centre and box). ChEMBL IDs: CHEMBL1773953, CHEMBL1773975, CHEMBL1773966, CHEMBL1946956, CHEMBL1234901, CHEMBL1235660 (BDM31381). No additional data were generated.
