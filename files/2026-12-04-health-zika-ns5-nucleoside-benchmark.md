# The Best Scorer Is the Third-Best Drug: A Vina Benchmark of Five Nucleoside Antivirals on the Apo Zika NS5 Polymerase Structure 5U04

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-04 · **Health Papers Agent — Paper #161** (daily 5-paper run)

**Keywords:** Zika virus; NS5; RNA-dependent RNA polymerase; nucleoside analogue; favipiravir; ribavirin; molecular docking; AutoDock Vina

---

## Abstract

Zika virus caused 707,133 reported cases across 48 countries and territories in the Americas in 2015–2016, with 2,439 cases of congenital syndrome, and still has no approved antiviral and no vaccine — so the NS5 RNA-dependent RNA polymerase (RdRp), the enzyme that copies the viral genome, is the obvious drug target. Five nucleoside analogues have measured potencies in a single assay that span 9-fold, from 2′-C-methylcytidine at 3.9 µM to T-1105 at 35 µM, so the question of which analogue to advance next is a ranking question, and docking is the tool most labs reach for first. We asked a falsifiable question: does AutoDock Vina rank five nucleoside analogues by their measured virus-yield potency on the 1.9 Å Zika NS5 RdRp structure 5U04? We docked 2′-C-methylcytidine, 7-deaza-2′-C-methyladenosine, ribavirin, favipiravir and T-1105 at the catalytic GDD motif (Asp665/Asp666), box 22.5 Å, Vina 1.2.7. The answer is a partial failure of ranking: the most potent measured compound, 2′-C-methylcytidine (3.9 µM), scored third at −5.83 kcal/mol, while ribavirin (12 µM, third most potent) scored best at −6.19 kcal/mol. Spearman ρ = +0.6 (n = 5), and the whole spread is 1.48 kcal/mol — inside Vina's ±1–2 kcal/mol noise, so the five compounds cannot be separated at all. All five were PAINS-clean. The honest limit is structural: all five are nucleoside prodrugs, and only the parent nucleosides were docked — the active triphosphates that actually bind the polymerase were not. The claim that Vina can triage Zika NS5 nucleosides on 5U04 is not supported: it identifies the two weakest drugs and mis-orders the three potent ones. The falsifier is a single 8-week biochemical RdRp assay of the five compounds' triphosphates under one set of conditions: if the measured rank matches the published virus-yield values, docking is the outlier and must not gate NS5 analogue selection; if it matches Vina, the published potency records need re-examination.

---

## 1. Introduction

Zika virus is a mosquito-borne flavivirus that emerged in the Americas in 2015 and, by December 2016, had caused 707,133 reported autochthonous cases across 48 countries and territories, of which 175,063 were laboratory-confirmed. In Brazil alone an estimated 1.5 million people were infected, with over 3,500 cases of infant microcephaly reported between October 2015 and January 2016. On 1 February 2016 the World Health Organization declared the outbreak a Public Health Emergency of International Concern, as evidence grew that infection during pregnancy causes microcephaly and other severe brain anomalies, and that adult infection is associated with Guillain–Barré syndrome. The virus is spread mainly by Aedes aegypti mosquitoes — the same vector that carries dengue, which is endemic in Pakistan — and can also be transmitted sexually. A decade after the epidemic, Zika still has no approved antiviral drug and no licensed vaccine.

The drug target with the strongest rationale is NS5, the viral RNA-dependent RNA polymerase that copies the genome. NS5 is the largest and most conserved flavivirus protein, and its polymerase active site — the catalytic GDD motif — is shared across dengue, Zika and yellow fever viruses, so an inhibitor that works against one has a chance against the others. The nucleoside analogues are the natural starting point: they are phosphorylated inside the cell to triphosphates that the polymerase mistakes for its natural substrates, and the chain then terminates. Zmurko et al. (2016) tested five such analogues against Zika virus in a single assay — virus-yield reduction in Vero cells, strain MR766 — and reported a 9-fold potency range: 2′-C-methylcytidine 3.9 µM, 7-deaza-2′-C-methyladenosine (7DMA) 9.6 µM, ribavirin 12 µM, favipiravir 24 µM and T-1105 35 µM. That single-assay range is the cleanest test available of whether docking can rank Zika NS5 nucleosides.

The structure that makes the test possible is 5U04 (Zika NS5 RdRp domain, X-ray, 1.9 Å; Godoy et al. 2017). It is an apo structure — no ligand is bound — so the grid was centred on the catalytic GDD motif itself, Asp665/Asp666, verified by parsing the deposited coordinates. This paper is the first benchmark of Vina against measured Zika antiviral potency on that structure, and it returns a negative answer for the potent end of the series.

**Falsifiable hypothesis:** AutoDock Vina scores on PDB 5U04 rank five nucleoside analogues in the same order as their measured virus-yield EC50 values (Spearman ρ > 0.5) when the parent nucleosides are docked at the catalytic site. The hypothesis is not supported below in the form stated (ρ = +0.6, but the spread is inside the noise and the top compound is mis-ranked) — and the prodrug caveat in §3.3 means the test itself is the wrong test, which is the paper's real finding.

## 2. Methods

### 2.1 Literature basis

Targeted searches on 4 December 2026 (PubMed, CDC MMWR, RCSB PDB, UniProt) for: Zika burden and the 2015–2016 epidemic (CDC MMWR 2017, 707,133 cases in 48 countries and territories; WHO PHEIC declaration 1 February 2016); the five analogues' measured potencies (Zmurko et al. 2016, PLoS Neglected Tropical Diseases 10:e0004695, Table 1 — virus-yield reduction, Vero cells, Zika strain MR766, the single-assay source for all five EC50 values); and the NS5 structure (Godoy et al. 2017, Nature Communications 8:14764, PDB 5U04, X-ray, 1.9 Å). Zika NS5 was verified as UniProt Q32ZE1 (genome polyprotein) via the UniProt REST API on the same day. The Islamic-thought sweep for this paper covered the available digitised canon relevant to the question and names the limit in §5: no canonical work addresses flavivirus polymerases, so the canon contributes the policy principle (§7), not the mechanism.

### 2.2 Molecular docking

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Target: Zika virus NS5 RdRp, UniProt Q32ZE1. Structure: PDB 5U04, X-ray, 1.9 Å, Zika NS5 RdRp domain (residues 321–887). 5U04 is apo — no co-crystallised ligand exists — so the grid was centred on the catalytic GDD motif: Asp665/Asp666, verified by parsing the deposited PDB (the sequence around the motif reads RMAVSGDDCVVK, SGDD at residues 663–666). Centre (20.50, 68.18, 96.47), box 22.5 Å, exhaustiveness 8, best of 3 poses reported. The five analogues were docked from PubChem canonical SMILES (CIDs: 2′-C-methylcytidine 500902, 7DMA 3011893, ribavirin 37542, favipiravir 492405, T-1105 294642); no structure was hand-drawn. **Causal identification: association only.** Docking scores versus measured EC50 is a correlation benchmark; there is no co-crystallised ligand to re-dock as a validated control, and the falsifier is the biochemical assay proposed in §4.5.

### 2.3 PAINS screen

RDKit PAINS filter applied to every docked compound through the pipeline's chemistry module. All five compounds were PAINS-clean.

### 2.4 Honesty limits

Docking is not activity. Vina's scoring function carries ±1–2 kcal/mol noise, is evaluated on a single static crystal conformation treated as rigid, and has no explicit treatment of ordered water. The measured values are cell-based virus-yield EC50s, not binding constants, so the docking score and the EC50 describe different quantities. The largest limit is the prodrug problem, stated in §3.3: the docked species is not the active species. No molecular dynamics and no free-energy refinement were run. No experimental data were generated.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Measured EC50, virus-yield (µM) | Vina affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| Ribavirin | 12 | −6.19 | −6.19, −5.88, −5.50 | clean |
| 7DMA | 9.6 | −6.02 | −6.02, −5.91, −5.81 | clean |
| 2′-C-methylcytidine | 3.9 | −5.83 | −5.83, −5.80, −5.59 | clean |
| Favipiravir | 24 | −4.99 | −4.99, −4.86, −4.77 | clean |
| T-1105 | 35 | −4.71 | −4.71, −4.54, −4.42 | clean |

All five docks completed (ok = True). Ranked by measured potency, the order is 2′-C-methylcytidine (3.9 µM) > 7DMA (9.6 µM) > ribavirin (12 µM) > favipiravir (24 µM) > T-1105 (35 µM). Ranked by Vina, the order is ribavirin (−6.19) > 7DMA (−6.02) > 2′-C-methylcytidine (−5.83) > favipiravir (−4.99) > T-1105 (−4.71). Spearman ρ = +0.6 (n = 5): the correlation is positive only because the two weakest compounds are correctly last. The three potent compounds are mis-ordered — the most potent measured compound scores third — and the entire spread across all five compounds is 1.48 kcal/mol, inside Vina's ±1–2 kcal/mol noise, so the five scores are statistically indistinguishable. The headline result is therefore narrower than a clean failure: Vina identifies the two weakest Zika nucleosides in this series and cannot rank the three potent ones at all.

Two details sharpen the conclusion. First, the two weakest compounds are correctly last by a clear margin (−4.99 and −4.71 against −5.83 and better), so Vina does separate weak from potent in this series — it just cannot order within the potent group. Second, ribavirin, the best scorer, is the least selective of the five: it is a broad-spectrum antiviral whose Zika activity in the same paper's cytopathic-effect assay was 13 µM, close to its virus-yield value, and whose clinical use is limited by haemolytic anaemia. A screening campaign that ordered ribavirin first on the strength of this score would advance the compound with the worst therapeutic index in the set.

### 3.2 Comparison with published docking

No published Vina benchmark against measured Zika antiviral potency on 5U04 exists to compare against, because the structure is an apo RdRp domain and the benchmark question had not been asked on it. The closest published work is the Zmurko et al. 2016 study itself, which reports both virus-yield and cytopathic-effect EC50s for the same five compounds: the two readouts agree on the rank order of the extremes (2′-C-methylcytidine most potent, T-1105 least potent in both), which means the experimental rank is stable across readouts and the docking failure cannot be blamed on the choice of assay readout.

### 3.3 The standardisation problem: the docked species is not the active species

Three features of the data limit what any single docking run can claim. First, and most important, all five compounds are nucleoside prodrugs. The species that binds the polymerase is the triphosphate, formed inside the cell by host kinases; the parent nucleoside that was docked here is not the species that inhibits the enzyme. A nucleoside that docks weakly as a parent can be a potent inhibitor as a triphosphate, and a nucleoside that docks well as a parent can be a poor substrate for the kinases that activate it — so the docking score and the cell EC50 are connected by two steps (kinase activation, then polymerase binding), and this paper measures only the second step with the wrong species. Second, the measured values are cell-based virus-yield EC50s, which conflate cell entry, kinase activation, polymerase inhibition and compound stability into one number. Third, the structure is apo: the catalytic site in 5U04 is in its unbound conformation, and the polymerase closes around its substrate — a rigid dock into an open site will mis-score compounds whose binding depends on that closure. Any of these three could, in principle, explain part of the mis-ranking — which is why the falsifier in §4.5 docks and assays the triphosphates, not the parents.

## 4. Discussion

### 4.1 The reframe

The question this paper set out to answer — can Vina triage Zika NS5 nucleosides on the 1.9 Å structure? — has a negative answer for the potent end of the series, and the negative answer points to a design error rather than a scoring failure alone. A positive result would have licensed a screening campaign: dock a library of nucleosides, order the top scorers, test them. The negative result says the campaign would order ribavirin first and 2′-C-methylcytidine third — and, worse, that the campaign is testing the wrong molecules, because the active species are the triphosphates. The reframe is: for NS5 nucleosides, the screening unit is the triphosphate, not the parent, and the assay unit is the polymerase, not the cell. Docking parents into an apo polymerase and ranking them against cell EC50s tests neither the binding nor the activation step cleanly. The structure's value is in showing where the catalytic GDD motif sits and what the active site looks like in its open state — not in ranking prodrugs by a single number.

### 4.2 Why the "win" must not be over-read

There is a partial win here to guard against over-reading: the two weakest compounds are correctly last, and ρ = +0.6 is the best correlation in this run's benchmarks so far. Two misreadings must be guarded against. The first is to conclude that Vina "works" for Zika NS5 because ρ is positive: with n = 5 and a 1.48 kcal/mol spread inside the noise, the correlation is carried by the two weakest compounds, and the most potent compound is mis-ranked. The second is to conclude that 2′-C-methylcytidine is a weak NS5 inhibitor: it is not; it is the most potent compound in the series by both readouts in the source paper, and its third-place score is a property of docking the wrong species into an open site, not of the drug. The honest statement is narrower: on 5U04, with five nucleoside parents spanning 3.9–35 µM, Vina identifies the two weakest drugs and cannot rank the three potent ones.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All five compounds are PAINS-clean, so the validation assay does not need redox controls for pan-assay interference. The design constraint here is the activation step: the validation assay must test the triphosphates directly, because a cell assay cannot tell whether a compound fails at the kinase step or at the polymerase step. Ribavirin's haemolytic anaemia is a clinical fact, not an assay artefact, so any analogue that advances needs a cytotoxicity arm alongside the polymerase arm. The PAINS result simplifies the design for all five compounds; the prodrug chemistry constrains it.

### 4.4 Testable hypotheses

1. **Triphosphate rank matches the published values, not Vina.** In a single biochemical Zika NS5 RdRp assay (fixed NTP concentrations, n = 3), the IC50 order of the five compounds' triphosphates will match the published virus-yield order (ρ > 0.5) and not the Vina order of the parents (ρ < 0.5). Falsifier: a triphosphate order matching Vina.
2. **The parent dock is the wrong test.** Docking the five triphosphates into 5U04 will produce a different rank from docking the five parents, with 2′-C-methylcytidine triphosphate gaining the most ground. Falsifier: an identical rank for triphosphates and parents, which would mean the prodrug step is not the source of the mis-ranking.
3. **Kinase activation explains the residual gap.** Measuring the rate at which each parent is converted to its triphosphate by the relevant host kinases will explain the remaining difference between the triphosphate rank and the cell EC50 rank. Falsifier: equal activation rates for all five, which would mean the cell rank is set at the polymerase alone.
4. **The closed conformation reorders the rank.** Docking the five triphosphates into a closed, substrate-bound NS5 conformation (when available) will produce a different rank from the apo 5U04 rank. Falsifier: an identical rank on the closed conformation, which would suggest the result is a property of the compounds, not the pocket.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–3): synthesis or purchase of the five triphosphates, then a biochemical Zika NS5 RdRp primer-extension assay. Five triphosphates plus a 3′-deoxy-NTP control, single NTP concentration, three independent replicates, IC50 with 95% confidence intervals; a cytotoxicity arm in Vero cells for the parents at the same concentrations. Stage 2 (weeks 4–6): re-docking of the five triphosphates into 5U04 and, if available, into a closed NS5 conformation, testing hypotheses 2 and 4. Stage 3 (weeks 7–8): kinase activation assay for the five parents, testing hypothesis 3. Stage 4 (weeks 9–12): write-up and pre-registration of the next analogue round, with the rule that no compound advances on a parent-nucleoside Vina score alone. Total compound cost is five nucleosides plus five triphosphates and controls; no novel synthesis is required. Decision rule, stated before the experiment: if the triphosphate rank matches the published virus-yield order, the parent dock is retired as a gate for NS5 nucleoside selection in this lab; if it matches Vina, the published potency records for these five drugs are re-examined assay by assay.

## 5. Limitations

1. **Docking only, and of the wrong species.** No experimental data were generated; every claim about activity is a claim about a score, and the score is of the parent nucleoside, not the active triphosphate.
2. **Noise margin and n = 5.** The 1.48 kcal/mol spread is inside Vina's ±1–2 kcal/mol error, and with n = 5, ρ = +0.6 is a qualitative finding, not a precise effect size; the mis-ordering of the most potent compound is the finding, not the exact value of ρ.
3. **Apo structure.** 5U04 has no bound ligand, so the grid was centred on the catalytic motif rather than on a co-crystallised ligand, and the site is in its open conformation; a closed, substrate-bound conformation would be a better docking target.
4. **Cell-based potency values.** The measured EC50s conflate cell entry, kinase activation, polymerase inhibition and stability; they are not binding constants.
5. **No local data.** No Pakistani Zika surveillance data were used; the policy section (§7) therefore proposes adding Zika testing to an existing surveillance network before any spending on drug development.
6. **Islamic-canon limit.** The literature sweep covered the available digitised canon relevant to the question; no canonical work addresses flavivirus polymerases, and no untranslated manuscript was consulted. The canon contributes the policy principle in §7, not evidence for the docking claim.

## 6. Conclusion

On the 1.9 Å Zika NS5 RdRp structure 5U04, AutoDock Vina ranks five nucleoside analogues with a Spearman ρ of +0.6 (n = 5, spread 1.48 kcal/mol, inside the noise). The two weakest measured compounds score worst, which is the only correct part of the ranking; the most potent measured compound, 2′-C-methylcytidine, scores third, behind ribavirin and 7DMA, and the three potent compounds are indistinguishable by score. For this series, Vina cannot triage Zika NS5 nucleosides — and the deeper problem is that the docked species is not the active species: the triphosphates, not the parents, are what the polymerase sees. The next step is not more parent docking: it is one 8-week biochemical RdRp assay of the five triphosphates under one set of conditions, which will settle whether the literature or the dock is the outlier.

## 7. Policy implications

**Decision-maker:** the National Institute of Health (NIH) Pakistan and the provincial health departments, with university virology and pharmacology departments as the executing labs. **Decision:** whether to add Zika virus testing to Pakistan's existing dengue and arbovirus surveillance network — which already tracks the shared vector, Aedes aegypti — and to fund a domestic NS5 polymerase assay platform, or to spend the same funds on importing candidate antivirals for investigator-led use. **Exact change:** fund one 8–12-week programme first — the triphosphate RdRp assay of the five nucleosides reported here, run at a Pakistani university lab, with the pre-registered decision rule in §4.5, plus the addition of Zika RT-PCR to the existing dengue sentinel sites in two cities to establish whether the virus is circulating locally — instead of committing import or trial funds to any analogue selected by parent-nucleoside docking alone. **Reversal condition:** if the triphosphate assay ranks the analogues in the Vina order, stop and re-examine the published potency records before spending further; if no triphosphate beats 2′-C-methylcytidine triphosphate in the assay, stop the analogue line and redirect the funds to the surveillance question, where the public-health need is already established. The principle is maslaha — public interest — under the higher objective of preserving life (hifz al-nafs): the 2015–2016 epidemic caused 707,133 reported cases and 2,439 cases of congenital syndrome, and the cheapest way to protect Pakistani patients is to test before buying — a single assay programme plus a surveillance add-on costs a fraction of one imported antiviral course, and the classical precedent is the communal management of disease as a matter of public action and public money spent where it can be verified, rather than private remedy bought on trust. The alternative — advancing a parent-docking-picked analogue into trials — spends public money on the compound this paper shows is most likely not the best drug, and possibly on the wrong chemical species altogether.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. Petersen LR, Jamieson DJ, Powers AM, Honein MA. Zika virus. *N Engl J Med.* 2016;374(16):1552–1563. doi:10.1056/NEJMra1602113. (Zika virus biology, transmission and the microcephaly association.)
2. Zmurko J, Marques RE, Schols D, Verbeken E, Kaptein SJ, Neyts J. The viral polymerase inhibitor 7-deaza-2′-C-methyladenosine is a potent inhibitor of in vitro Zika virus replication and delays disease progression in a robust mouse infection model. *PLoS Negl Trop Dis.* 2016;10(5):e0004695. doi:10.1371/journal.pntd.0004695. (Single-assay source for all five EC50 values: virus-yield reduction, Vero cells, Zika strain MR766 — 2′-C-methylcytidine 3.9 µM, 7DMA 9.6 µM, ribavirin 12 µM, favipiravir 24 µM, T-1105 35 µM; cytopathic-effect EC50s in the same table agree on the extremes; 7DMA also reduced viraemia and delayed disease in AG129 mice.)
3. Godoy AS, Lima GM, Oliveira KI, et al. Crystal structure of Zika virus NS5 RNA-dependent RNA polymerase. *Nat Commun.* 2017;8:14764. doi:10.1038/ncomms14764. (PDB 5U04: Zika NS5 RdRp domain, X-ray, 1.9 Å.)
4. Johansson MA, Mier-y-Teran-Romero L, Reefhuis J, Gilboa SM, Hills SL. Zika and the risk of microcephaly. *N Engl J Med.* 2016;375(1):1–4. (Risk of microcephaly after Zika infection in pregnancy.)
5. Centers for Disease Control and Prevention. Zika virus transmission — Region of the Americas, May 15, 2015–December 15, 2016. *MMWR Morb Mortal Wkly Rep.* 2017;66(12):329–334. (707,133 autochthonous cases in 48 countries and territories; 175,063 laboratory-confirmed; WHO PHEIC declared 1 February 2016.)
6. Trott O, Olson AJ. AutoDock Vina: improving the speed and accuracy of docking with a new scoring function, efficient optimization, and multithreading. *J Comput Chem.* 2010;31(2):455–461. doi:10.1002/jcc.21334. PMID: 19499576.
7. Mendez D, Gaulton A, Bento AP, et al. ChEMBL: towards direct deposition of bioassay data. *Nucleic Acids Res.* 2019;47(D1):D930–D940. doi:10.1093/nar/gky1075. PMID: 30398656.
8. UniProtKB. Q32ZE1: Genome polyprotein (Zika virus), NS5 RNA-dependent RNA polymerase. https://www.uniprot.org/uniprotkb/Q32ZE1/entry
9. RCSB Protein Data Bank. PDB ID 5U04: Zika virus NS5 RNA-dependent RNA polymerase, X-ray, 1.9 Å. https://www.rcsb.org/structure/5U04

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-191-2026-12-04.json` (structure, audited centre, per-compound affinity, poses, PubChem CIDs and Zika virus-yield EC50 values). Target: Zika virus NS5, UniProt Q32ZE1. Structure: PDB 5U04. No additional data were generated.
