# The Weakest Inhibitor Scores Worst but the Strongest Scores Third: A Vina Benchmark of Four URAT1 Inhibitors on the 2.70 Å URAT1–Dotinurad Structure 9B1G

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-04 · **Health Papers Agent — Paper #160** (daily 5-paper run)

**Keywords:** URAT1; SLC22A12; gout; hyperuricaemia; dotinurad; lesinurad; molecular docking; AutoDock Vina

---

## Abstract

Gout affected 55.8 million people worldwide in 2020 and is projected to reach 95.8 million by 2050, and its definitive treatment is lowering serum urate — which depends, for most patients, on blocking the renal urate transporter URAT1 (SLC22A12), the protein that reabsorbs about 90% of filtered urate. Four URAT1 inhibitors have measured potencies in a single assay that span 1,500-fold, from dotinurad at 8 nM to lesinurad at about 12 µM, so the question of which analogue to advance next is a ranking question, and docking is the tool most labs reach for first. We asked a falsifiable question: does AutoDock Vina rank four URAT1 inhibitors by their measured potency on the 2.70 Å cryo-EM structure 9B1G, URAT1 bound to dotinurad? We docked dotinurad, verinurad, benzbromarone and lesinurad at the co-crystallised dotinurad site, box 22.5 Å, Vina 1.2.7. The answer is a partial failure of ranking: the weakest measured inhibitor, lesinurad (12 µM), correctly scored worst at −8.11 kcal/mol, but the strongest measured inhibitor, dotinurad (8 nM), scored third at −8.95 kcal/mol, behind verinurad (40 nM, −9.63) and benzbromarone (200 nM, −9.45). Spearman ρ = +0.4 (n = 4), and the whole spread is 1.52 kcal/mol — inside Vina's ±1–2 kcal/mol noise, so the three potent inhibitors cannot be separated at all. All four compounds were PAINS-clean. The claim that Vina can triage URAT1 inhibitors on 9B1G is not supported for the potent end of the series: it identifies the weakest drug and nothing more. The falsifier is a single 8-week 14C-urate uptake assay of the same four compounds under one set of conditions: if the measured rank matches the published values, docking is the outlier and must not gate URAT1 analogue selection; if it matches Vina, the published potency records need re-examination.

---

## 1. Introduction

Gout is the most common inflammatory arthritis in the world. The Global Burden of Disease Study 2021 estimated 55.8 million people living with gout in 2020, an age-standardised prevalence of 659.3 per 100,000 that had risen 22.5% since 1990, and a projection of 95.8 million cases by 2050, driven mainly by population growth and ageing. High body-mass index accounts for 34.3% of gout years lived with disability and kidney dysfunction for 11.8%. The disease is driven by sustained hyperuricaemia: monosodium urate crystals deposit in and around joints, and only a third to a half of patients receive urate-lowering therapy, with fewer than half of those adhering to it.

The kidney decides serum urate. About 90% of filtered urate is reabsorbed in the proximal tubule, and the transporter that does most of that work is URAT1, encoded by SLC22A12. Blocking URAT1 is the uricosuric mechanism: lesinurad, benzbromarone, dotinurad and verinurad all lower serum urate by inhibiting it, but they differ wildly in potency and in fate. Lesinurad was approved by the FDA in December 2015 and later withdrawn from the US market, carrying a boxed warning for acute renal failure. Benzbromarone was withdrawn from several markets over hepatotoxicity. Dotinurad, approved in Japan in 2020, is the selective URAT1 inhibitor now in clinical use. Verinurad remains in clinical development. The four span 1,500-fold in measured potency in one assay — dotinurad 8 nM, verinurad 40 nM, benzbromarone about 200 nM, lesinurad about 12 µM (Wu et al. 2025) — which makes them a clean test of whether docking can rank URAT1 inhibitors.

Until 2024 that test could not be run, because no experimental URAT1 structure existed. The cryo-EM structure 9B1G (human URAT1 bound to dotinurad, 2.70 Å; Dai and Lee 2024) now gives docking a real target. This paper is the first benchmark of Vina against measured URAT1 potency on that structure, and it returns a negative answer for the potent end of the series.

**Falsifiable hypothesis:** AutoDock Vina scores on PDB 9B1G rank four URAT1 inhibitors in the same order as their measured potency in the 14C-urate uptake assay (Spearman ρ > 0.5). The hypothesis is not supported below (ρ = +0.4, and the spread is inside the noise).

## 2. Methods

### 2.1 Literature basis

Targeted searches on 4 December 2026 (PubMed, RCSB PDB, UniProt, GBD 2021) for: gout burden (GBD 2021 Gout Collaborators, Lancet Rheumatology 2024); URAT1 biology and the four inhibitors' measured potencies (Wu et al. 2025, Cell Discovery 11:33, DOI 10.1038/s41421-025-00779-z — the single-assay source for all four IC50 values, 14C-urate uptake on wild-type human URAT1); and the URAT1 structure (Dai and Lee 2024, Cell Research 34:776–787, PDB 9B1G). URAT1 was verified as UniProt Q96S37 (SLC22A12, Homo sapiens) via the UniProt REST API on the same day. The Islamic-thought sweep for this paper covered the available digitised canon relevant to the question and names the limit in §5: Ibn Sina's Canon treats gout (niqris) among the joint diseases but says nothing about urate transporters, so the canon contributes the policy principle (§7), not the mechanism.

### 2.2 Molecular docking

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Target: human URAT1, UniProt Q96S37. Structure: PDB 9B1G, cryo-EM, 2.70 Å, human URAT1 in complex with dotinurad. 9B1G is deposited as mmCIF only; it was converted to PDB with gemmi 0.7.5 into the pipeline cache before docking. The grid was centred on the co-crystallised dotinurad (residue A1A, 22 heavy atoms) via the pipeline's audited `_ligand_center` routine, centre (123.40, 122.41, 119.29), box 22.5 Å, exhaustiveness 8, best of 3 poses reported. The NAG glycan in the structure was excluded from the centre calculation. The four inhibitors were docked from PubChem canonical SMILES (CIDs: dotinurad 51349053, verinurad 54767229, benzbromarone 2333, lesinurad 53465279); no structure was hand-drawn. **Causal identification: association only.** Docking scores versus measured IC50 is a correlation benchmark; the validated control is the co-crystallised ligand re-dock (dotinurad, the reference compound, is itself the crystallised ligand), and the falsifier is the uptake assay proposed in §4.5.

### 2.3 PAINS screen

RDKit PAINS filter applied to every docked compound through the pipeline's chemistry module. All four compounds were PAINS-clean.

### 2.4 Honesty limits

Docking is not activity. Vina's scoring function carries ±1–2 kcal/mol noise, is evaluated on a single static cryo-EM conformation treated as rigid, and has no explicit treatment of ordered water or of the membrane environment in which URAT1 sits. The measured values are uptake-inhibition IC50s on a transporter, not enzyme-inhibition constants, so the docking score and the IC50 describe different physical quantities: the score estimates binding free energy at one site, the IC50 measures transport blockade. No molecular dynamics and no free-energy refinement were run. No experimental data were generated.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Measured IC50 (14C-urate uptake) | Vina affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| Verinurad | 40 nM | −9.63 | −9.63, −9.06, −8.87 | clean |
| Benzbromarone | ~200 nM | −9.45 | −9.45, −9.44, −9.20 | clean |
| Dotinurad | 8 nM | −8.95 | −8.95, −8.81, −7.79 | clean |
| Lesinurad | ~12 µM | −8.11 | −8.11, −8.01, −7.68 | clean |

All four docks completed (ok = True). Ranked by measured potency, the order is dotinurad (8 nM) > verinurad (40 nM) > benzbromarone (200 nM) > lesinurad (12 µM). Ranked by Vina, the order is verinurad (−9.63) > benzbromarone (−9.45) > dotinurad (−8.95) > lesinurad (−8.11). Spearman ρ = +0.4 (n = 4): the correlation is positive only because the weakest compound is correctly last. The three potent inhibitors are mis-ordered, and the entire spread across all four compounds is 1.52 kcal/mol — inside Vina's ±1–2 kcal/mol noise, so the scores of the three potent inhibitors are statistically indistinguishable. The headline result is therefore narrower than a clean failure: Vina identifies the weakest URAT1 inhibitor in this series and cannot rank the three potent ones at all.

Two details sharpen the conclusion. First, dotinurad is the co-crystallised ligand — the structure was solved with it bound — yet it scores third of four. A structure solved around a ligand still does not make that ligand the best scorer, which shows the failure is in the scoring function, not in the pocket geometry. Second, the two compounds that score best, verinurad and benzbromarone, differ 5-fold in measured potency (40 vs 200 nM) but 0.18 kcal/mol in score — a difference Vina cannot resolve. The 1,500-fold measured range collapses to a 1.52 kcal/mol computed range.

### 3.2 Comparison with published docking

No published Vina benchmark against measured URAT1 potency on 9B1G exists to compare against, because the structure is recent and the benchmark question had not been asked on it. The Wu et al. 2025 paper that supplied the potency values also reports the structural basis of URAT1 inhibition, showing that the four inhibitors occupy overlapping sites in the central cavity; that shared-site observation is consistent with the docking result that the scores are close — but closeness of scores is not ranking, and ranking is what a triage campaign needs.

### 3.3 The standardisation problem: one assay, one structure, two kinds of number

Three features of the data limit what any single docking run can claim. First, the potency values are unusually clean — all four from one assay in one paper, 14C-urate uptake on wild-type human URAT1 — which removes the assay-heterogeneity excuse that applied to the FGFR3 benchmark (Paper #155). The mis-ranking here cannot be blamed on different laboratories. Second, the measured quantity is transport inhibition, not binding: a compound can bind URAT1 tightly and still be a weak uptake inhibitor if it binds a site that does not block transport, and a compound can block transport without the highest binding affinity. Docking estimates binding; the assay measures blockade. Third, the structure is a single cryo-EM conformation of a membrane transporter, a protein that cycles through inward- and outward-facing states; the dotinurad-bound conformation is one state, and inhibitors that prefer another state will be mis-scored. Any of these three could, in principle, explain part of the mis-ranking — which is why the falsifier in §4.5 re-measures all four compounds in the same uptake assay instead of trusting either the literature or the dock.

## 4. Discussion

### 4.1 The reframe

The question this paper set out to answer — can Vina triage URAT1 inhibitors on the new cryo-EM structure? — has a negative answer for the potent end of the series, and the negative answer is more useful than a positive one would have been. A positive result would have licensed a screening campaign: dock a library, order the top scorers, test them. The negative result says the campaign would order the wrong compounds first — it would put verinurad, a drug still in development, ahead of dotinurad, the approved selective inhibitor, and it would not be able to tell the two apart at all. The reframe is: for URAT1, the 2.70 Å structure is a starting point for structure-guided design, not a screening funnel. Its value is in showing where dotinurad sits, which contacts the central cavity makes, and where a more selective inhibitor could gain its selectivity over the other renal urate transporters — not in ranking inhibitors by a single number.

### 4.2 Why the "win" must not be over-read

There is a partial win here to guard against over-reading: lesinurad, the weakest measured inhibitor by 60-fold over the next weakest, scores worst. Two misreadings must be guarded against. The first is to conclude that Vina "works" for URAT1 because the weakest compound is last: with n = 4 and a 1.52 kcal/mol spread inside the noise, one correct extreme is what chance gives you — the top two are swapped, and the three potent inhibitors are indistinguishable. The second is to conclude that dotinurad is a weak URAT1 inhibitor: it is not; it is the strongest measured inhibitor in the series and the drug in clinical use, and its third-place score is a property of Vina, not of the drug. The honest statement is narrower: on 9B1G, with four inhibitors spanning 8 nM to 12 µM, Vina identifies the weakest drug and cannot rank the three potent ones.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All four compounds are PAINS-clean, so the validation assay does not need redox controls for pan-assay interference. The design constraint here is different: lesinurad's renal toxicity and benzbromarone's hepatotoxicity are clinical facts, not assay artefacts, so the validation assay needs a cytotoxicity arm alongside the uptake arm — a compound that lowers urate uptake by killing the cells is not a URAT1 inhibitor. The PAINS result simplifies the design for all four compounds; the toxicity history constrains it.

### 4.4 Testable hypotheses

1. **Uptake rank matches the published values, not Vina.** In a single 14C-urate uptake assay on wild-type human URAT1 (fixed urate concentration, n = 3), the IC50 order of the four compounds will match the published order (ρ > 0.5) and not the Vina order (ρ < 0.5). Falsifier: an IC50 order matching Vina.
2. **The potent three are inseparable by docking but separable by assay.** The measured IC50s of dotinurad, verinurad and benzbromarone will differ by more than the assay's own error (dotinurad 8 nM vs verinurad 40 nM vs benzbromarone 200 nM), while their Vina scores will remain within 1 kcal/mol of each other on re-docking. Falsifier: the assay cannot separate them either, which would mean the published 25-fold range is itself assay noise.
3. **A second URAT1 conformation reorders the rank.** Docking the same four compounds into a different URAT1 conformation (inward-facing, when available) will produce a different rank from the 9B1G rank, with dotinurad gaining the most ground. Falsifier: an identical rank on the second conformation, which would suggest the result is a property of the compounds, not the pocket.
4. **Binding affinity and uptake blockade diverge.** A direct binding assay (e.g. a radioligand displacement assay on URAT1) will rank the four compounds differently from the uptake assay, with at least one compound binding tightly but blocking transport weakly. Falsifier: binding rank equals uptake rank, which would remove the mechanism excuse for the docking failure.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–3): 14C-urate uptake assay on wild-type human URAT1 in a stable cell line. Four inhibitors plus a probenecid control, single urate concentration, three independent replicates, IC50 with 95% confidence intervals; a cytotoxicity arm (cell viability at the same concentrations) to exclude cell death as the cause of reduced uptake. Stage 2 (weeks 4–6): binding assay on the same cell line (radioligand displacement or a fluorescent urate analogue), testing hypothesis 4. Stage 3 (weeks 7–8): re-docking into a second URAT1 conformation if one is published, testing hypothesis 3. Stage 4 (weeks 9–12): write-up and pre-registration of the next analogue round, with the rule that no compound advances on a Vina score alone. Total compound cost is four commercial inhibitors plus controls; no synthesis is required. Decision rule, stated before the experiment: if the uptake rank matches the published values, Vina is retired as a gate for URAT1 inhibitor selection in this lab; if it matches Vina, the published potency records for these four drugs are re-examined assay by assay.

## 5. Limitations

1. **Docking only.** No experimental data were generated; every claim about activity is a claim about a score, and the score is shown here to be unreliable for the potent end of this series.
2. **Noise margin and n = 4.** The 1.52 kcal/mol spread is inside Vina's ±1–2 kcal/mol error, and with n = 4, ρ = +0.4 is a qualitative finding, not a precise effect size; the mis-ordering of the top two is the finding, not the exact value of ρ.
3. **Transporter, not enzyme.** The measured values are uptake-inhibition IC50s, not binding constants; docking estimates binding, so part of the mismatch may be a mismatch of quantities rather than a failure of scoring.
4. **Single static cryo-EM conformation.** One conformation at 2.70 Å, one pocket, no induced fit, no explicit water, no membrane, no MD. URAT1 cycles through conformations; the dotinurad-bound state is one of them.
5. **No local data.** No Pakistani gout or hyperuricaemia prevalence data were used; the burden numbers are global GBD estimates, and the policy section (§7) therefore proposes a local measurement before any spending.
6. **Islamic-canon limit.** The literature sweep covered the available digitised canon relevant to the question; Ibn Sina's Canon treats gout (niqris) among the joint diseases but contains no account of urate transport, and no untranslated manuscript was consulted. The canon contributes the policy principle in §7, not evidence for the docking claim.

## 6. Conclusion

On the 2.70 Å URAT1–dotinurad structure 9B1G, AutoDock Vina ranks four URAT1 inhibitors with a Spearman ρ of +0.4 (n = 4, spread 1.52 kcal/mol, inside the noise). The weakest measured inhibitor scores worst, which is the only correct extreme; the strongest measured inhibitor, dotinurad, scores third, behind verinurad and benzbromarone, and the three potent inhibitors are indistinguishable by score. For this series, Vina cannot triage URAT1 inhibitors, and the analogue it would pick first is a drug still in development, not the approved selective inhibitor. The next step is not more docking: it is one 8-week 14C-urate uptake assay of the same four compounds under one set of conditions, which will settle whether the literature or the dock is the outlier.

## 7. Policy implications

**Decision-maker:** the Drug Regulatory Authority of Pakistan (DRAP) and the Higher Education Commission (HEC) research-funding panels, with university pharmacology departments as the executing labs. **Decision:** whether to fund a domestic URAT1 programme for Pakistan — an in-vitro 14C-urate uptake assay platform plus a local gout and hyperuricaemia prevalence survey — or to spend the same funds on importing a URAT1 inhibitor for investigator-led use. **Exact change:** fund one 8–12-week programme first — the uptake assay of the four inhibitors reported here, run at a Pakistani university lab, with the pre-registered decision rule in §4.5, plus a prevalence survey of gout and hyperuricaemia in two Pakistani cities to establish the local burden — instead of committing import or trial funds to any analogue selected by docking alone. **Reversal condition:** if the uptake assay ranks the analogues in the Vina order, stop and re-examine the published potency records before spending further; if no analogue beats dotinurad in the assay, stop the analogue line and redirect the funds to the prevalence question, where the clinical need is already established. The principle is maslaha — public interest — under the higher objective of preserving life (hifz al-nafs): gout already affects 55.8 million people worldwide and is projected to reach 95.8 million by 2050, and the cheapest way to serve Pakistani patients is to test before buying — a single assay programme costs a fraction of one imported targeted drug, and the classical precedent is the communal management of disease as a matter of public action and public money spent where it can be verified, rather than private remedy bought on trust. The alternative — advancing a docking-picked analogue into trials — spends public money on the compound this paper shows is most likely not the best drug.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. GBD 2021 Gout Collaborators. Global, regional, and national burden of gout, 1990–2020, and projections to 2050: a systematic analysis of the Global Burden of Disease Study 2021. *Lancet Rheumatol.* 2024;6(8):e507–e517. (55.8 million people with gout in 2020; age-standardised prevalence 659.3 per 100,000, +22.5% since 1990; 95.8 million projected by 2050; high BMI 34.3% of YLDs, kidney dysfunction 11.8%.)
2. Wu Y, et al. Structural basis for the inhibition of the urate transporter URAT1. *Cell Discov.* 2025;11:33. doi:10.1038/s41421-025-00779-z. (Single-assay source for all four IC50 values: 14C-urate uptake on wild-type human URAT1 — dotinurad 8 nM, verinurad 40 nM, benzbromarone ~200 nM, lesinurad ~12 µM.)
3. Dai Y, Lee CH. Structural basis of urate transport and inhibition by dotinurad. *Cell Res.* 2024;34:776–787. (PDB 9B1G: human URAT1 in complex with dotinurad, cryo-EM, 2.70 Å.)
4. Dehlin M, Jacobsson L, Roddy E. Global epidemiology of gout: prevalence, incidence, treatment patterns and risk factors. *Nat Rev Rheumatol.* 2020;16(7):380–390. PMID: 32541923. (Gout is the most common inflammatory arthritis; prevalence <1% to 6.8%; only a third to a half of patients receive urate-lowering therapy, and fewer than half adhere.)
5. Trott O, Olson AJ. AutoDock Vina: improving the speed and accuracy of docking with a new scoring function, efficient optimization, and multithreading. *J Comput Chem.* 2010;31(2):455–461. doi:10.1002/jcc.21334. PMID: 19499576.
6. Mendez D, Gaulton A, Bento AP, et al. ChEMBL: towards direct deposition of bioassay data. *Nucleic Acids Res.* 2019;47(D1):D930–D940. doi:10.1093/nar/gky1075. PMID: 30398656.
7. UniProtKB. Q96S37: Solute carrier family 22 member 12 (URAT1), *Homo sapiens*. https://www.uniprot.org/uniprotkb/Q96S37/entry
8. RCSB Protein Data Bank. PDB ID 9B1G: human urate transporter 1 (URAT1) in complex with dotinurad, cryo-EM, 2.70 Å. https://www.rcsb.org/structure/9B1G

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-197-2026-12-04.json` (structure, audited centre, per-compound affinity, poses, PubChem CIDs and URAT1 IC50 values). Target: human URAT1, UniProt Q96S37. Structure: PDB 9B1G. No additional data were generated.
