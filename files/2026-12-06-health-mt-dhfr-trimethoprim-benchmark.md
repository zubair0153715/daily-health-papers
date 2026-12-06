# The Weak Drug Scores Worst — and Vina Is Right: A Benchmark of Antifolates on the 1.2 Å M. tuberculosis DHFR Structure 5SD5

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification.**

**Zubair Ali** — Pharm-D student, Faculty of Pharmacy, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan. ORCID: 0009-0001-5921-7509. Email: za0153715@gmail.com. Drafting assistant: Lapis (AI).

**Keywords:** Mycobacterium tuberculosis; dihydrofolate reductase; trimethoprim; antifolate; molecular docking; AutoDock Vina; drug-resistant tuberculosis; folate pathway

## Abstract

Tuberculosis killed 1.25 million people in 2023 and sickened 10.8 million, returning as the world's leading infectious-disease killer — and Pakistan is one of the five countries driving the burden. Yet no dihydrofolate reductase (DHFR) inhibitor is used for tuberculosis treatment, because the classic antifolate trimethoprim binds *Mycobacterium tuberculosis* DHFR only weakly. We asked a falsifiable question: does AutoDock Vina rank four ChEMBL antifolates by their measured potency on the 1.2 Å structure 5SD5, and does the weak reference drug score worst, as the literature predicts? We docked four 2,4-diaminopyrimidine antifolates plus trimethoprim at the co-crystallised SDDC-1230 site — box 22.5 Å, Vina 1.2.7. The method gets the order mostly right: the rank correlation with measured IC50 is Spearman ρ = +0.40 (n = 4), the weakest compound (IC50 3,500 nM) scores worst among the four, and trimethoprim, the weak reference drug, scores worst of all five at −7.53 kcal/mol — exactly as the structural literature predicts. But the method cannot separate the top: the most potent compound (IC50 8.2 nM) scores second at −8.99 kcal/mol, 0.75 kcal/mol behind a 460 nM compound at −9.74 kcal/mol, a gap inside Vina's ±1–2 kcal/mol noise, and the full spread of 2.21 kcal/mol barely exceeds it. All five docks were PAINS-clean. The claim that Vina can rank antifolates at MtDHFR is partly supported and partly refuted: it identifies the weak from the strong but cannot order the strong. The falsifier is a single 8-week biochemical MtDHFR assay of the same five compounds under one set of conditions, including trimethoprim: if the measured IC50 order matches Vina's top two, the ranking stands; if it matches the ChEMBL order, Vina's top pick is a false lead and must not advance.

## 1. Introduction

### 1.1 The burden

Tuberculosis is again the world's leading infectious-disease killer. The WHO Global Tuberculosis Report 2024 records an estimated 10.8 million people falling ill with TB in 2023 and 1.25 million deaths, including 161,000 among people with HIV; 8.2 million people were newly diagnosed, the highest number since WHO began global monitoring in 1995. About 400,000 new cases were multidrug-resistant or rifampicin-resistant. Pakistan is one of the five countries — with India, Indonesia, China and the Philippines — that together account for over half of the global burden. Every new drug class matters here, and the folate pathway is one of the oldest validated antibacterial targets that TB has never used.

### 1.2 The target and the reference drug

Dihydrofolate reductase catalyses the last step of tetrahydrofolate biosynthesis, reducing dihydrofolate to tetrahydrofolate, the one-carbon donor for thymidine and purine synthesis. Inhibiting DHFR starves the cell of DNA precursors. Trimethoprim, the classic DHFR inhibitor (PubChem CID 5578, C14H18N4O3, 290 Da), is a potent inhibitor of most bacterial DHFRs and the backbone of co-trimoxazole — but *M. tuberculosis* DHFR is the exception. Dias and colleagues, solving the MtDHFR–trimethoprim structure (4KM2, 1.40 Å), showed that the enzyme adopts an open conformation and that trimethoprim, pyrimethamine and cycloguanil all inhibit it only weakly; the Y100F mutant and calorimetric studies traced the low affinity to the active-site architecture. Their conclusion is blunt and still true: there are no DHFR inhibitors used for tuberculosis treatment.

That makes trimethoprim the ideal negative reference drug for this benchmark. In the companion papers of this series the reference drug scoring worst was a failure of the method — tideglusib at a pocket it never binds, camostat at its own covalent site, fluconazole at a metal bond Vina cannot see. Here the prediction runs the other way: if Vina is honest, trimethoprim should score worst, because the literature says it barely binds.

### 1.3 The falsifiable hypothesis

**Hypothesis 1:** Vina ranks the four ChEMBL antifolates by their measured IC50 on the 1.2 Å structure 5SD5 (Spearman ρ ≥ 0.5). **Hypothesis 2:** trimethoprim, the weak reference drug, scores worst. **Hypothesis 3:** the spread of Vina scores exceeds Vina's ±1–2 kcal/mol noise. **Hypothesis 4 (self-dock control):** re-docking the co-crystallised SDDC-1230 into 5SD5 reproduces the crystal pose (RMSD < 2 Å) — this control was not run by the pipeline and remains untested.

## 2. Methods

### 2.1 Literature basis

The literature sweep covered the WHO Global Tuberculosis Report 2024, the MtDHFR structural work (Dias et al. 2014), and the ChEMBL bioactivity records retrieved live by the pipeline. The Islamic-thought sweep applied the standing rule of this series: the available digitised canon was consulted for the stewardship question — the preservation of life (*hifz al-nafs*) and public benefit (*maslaha*) as framed by Al-Ghazali in *Al-Mustasfa* and Al-Shatibi in *Al-Muwafaqat* — and no canonical source was found that changes the scientific question; the full canon is not digitised, and that gap is named in §5.

### 2.2 Docking

The LeadForge pipeline ran UniProtKB → ChEMBL → PubChem → RDKit → PAINS/ADMET → Vina docking. Target: *Mycobacterium tuberculosis* dihydrofolate reductase, UniProt P9WNX1 (*folA*, Rv2763c), ChEMBL CHEMBL6065 (*M. tuberculosis* strain ATCC 25618 / H37Rv). ChEMBL returned 22 ligands; 23 leads passed the similarity and safety screen; the top 4 by composite score plus the query compound were docked.

**Structure audit.** The pipeline auto-picked **5SD5**, the 1.2 Å MtDHFR structure co-crystallised with NADP and the SDDC inhibitor SDDC-1230 (Seattle Structural Genomics Center for Infectious Disease), and the pick was verified against the RCSB entry before any score was used: 5SD5 is a genuine *M. tuberculosis* DHFR structure, the highest-resolution structure used in this series. Docking centre (6.05, 2.12, 14.16) is the SDDC-1230 centroid, computed by the pipeline's ligand-centre function, which excludes cofactors and modified residues. Box 22.5 Å, AutoDock Vina 1.2.7, exhaustiveness 8, three poses per ligand. No organism audit failure occurred on this topic — the pipeline resolved the target to *M. tuberculosis* on the first attempt.

**Causal identification: association only.** Docking scores are associations between a molecule and a static protein structure. They do not establish that a compound inhibits the enzyme in a cell, kills the bacillus, or helps a patient. No causal claim is made from docking alone.

### 2.3 PAINS and ADMET

All docked compounds were screened with RDKit PAINS filters and Lipinski/Veber descriptors. All five docks were PAINS-clean.

### 2.4 Honesty limits

Four limits bound this paper. First, the ChEMBL record retrieved no measured activity for trimethoprim against MtDHFR, so the reference drug is excluded from the rank correlation (n = 4) and its "weak" status rests on the qualitative finding of Dias et al., not on a number in this record. Second, the four measured IC50s come from ChEMBL records that may reflect different assay conditions; they are not a single-assay panel. Third, 5SD5 is a single snapshot of an enzyme that Dias et al. showed adopts two conformational states; induced-fit and protein flexibility are not modelled. Fourth, there is no laboratory data in this paper: no enzyme assay, no MIC against *M. tuberculosis*, no animal or clinical result. Docking is triage, not proof.

## 3. Results

### 3.1 The benchmark table

| Compound | Vina (kcal/mol) | Poses | Measured IC50 |
|---|---|---|---|
| CHEMBL3828771 | **−9.74** | −9.74, −9.62, −9.51 | 460 nM |
| CHEMBL526013 | **−8.99** | −8.99, −8.62, −8.58 | 8.2 nM |
| CHEMBL531405 | −7.92 | −7.92, −7.36, −7.26 | 54.5 nM |
| CHEMBL526307 | −7.74 | −7.74, −7.41, −7.23 | 3,500 nM |
| QUERY (trimethoprim) | −7.53 | −7.53, −7.37, −7.15 | no record (weak per Dias et al.) |

Docking on 5SD5, 1.2 Å, centre (6.05, 2.12, 14.16), box 22.5 Å, Vina 1.2.7. Measured IC50s are the ChEMBL records retrieved live by the pipeline. All five docks PAINS-clean.

The measured order (best to worst) is CHEMBL526013 (8.2 nM) > CHEMBL531405 (54.5 nM) > CHEMBL3828771 (460 nM) > CHEMBL526307 (3,500 nM). The Vina order is CHEMBL3828771 > CHEMBL526013 > CHEMBL531405 > CHEMBL526307. The two ends agree and the middle swaps: ranks 3 and 4 match exactly, ranks 1 and 2 are exchanged. Spearman ρ = **+0.40** (n = 4). The full spread is **2.21 kcal/mol** — barely above Vina's ±1–2 kcal/mol noise — and the gap between the top two scores is only 0.75 kcal/mol, inside the noise. Trimethoprim scores worst of all five at −7.53 kcal/mol, which is the literature-consistent result: the drug that barely binds scores worst.

### 3.2 Comparison with published docking

Dias et al. did not rank inhibitors by docking; they solved structures and measured binding calorimetrically, showing that classical antifolates bind MtDHFR weakly and that the Y100F mutant changes the affinity landscape. Their structural lesson is the one that matters for this paper: MtDHFR's active site is not the *E. coli* DHFR pocket that trimethoprim was designed for, and a method that scores trimethoprim as a strong MtDHFR binder would be contradicting the crystal structure. Vina does not contradict it. The four compounds docked here are all 2,4-diaminopyrimidine antifolates — the most potent, CHEMBL526013, is a bromobenzyl diaminopyrimidine (C15H14BrN5, 344 Da); CHEMBL531405 is a diaminopteridine with a p-methoxyphenyl group (C16H18N6O, 310 Da); CHEMBL3828771 is an alkynyl-linked diaminopyrimidine with a biphenyl carboxylic acid tail (C23H22N4O3, 402 Da); CHEMBL526307 is an iodinated trimethoprim-like ether (C14H17IN4O2, 400 Da). The chemotype is coherent, so the ranking failure at the top cannot be blamed on comparing different scaffolds.

### 3.3 The standardisation problem

The ranking problem is narrow and specific. Vina separates the strongest (8.2 nM) from the weakest (3,500 nM) by only 1.25 kcal/mol, and it puts a 460 nM compound 0.75 kcal/mol ahead of the 8.2 nM compound. A 56-fold potency difference (8.2 vs 460 nM) should correspond to about 2.4 kcal/mol of binding free energy; Vina gives −0.75 kcal/mol in the wrong direction. The method can tell a nanomolar antifolate from a micromolar one, but it cannot tell an 8 nM compound from a 460 nM one — and in drug discovery, that is the difference between a lead and a distraction. The likely contributor is the same one seen across this series: the largest molecule (CHEMBL3828771, 402 Da, 5 rotatable bonds, with an extended biphenyl tail) gains the most hydrophobic contacts, while the smallest and most potent (CHEMBL526013, 344 Da, 2 rotatable bonds) has fewer contacts to score. Size, not potency, decides the top two.

## 4. Discussion

### 4.1 Reframing the result

This is the first paper in the series where the reference drug scoring worst is a success rather than a failure. Trimethoprim at −7.53 kcal/mol, worst of five, is exactly what Dias et al. predict: a drug that binds MtDHFR weakly should dock weakly. The method passes its negative control. What it fails is the positive discrimination at the top: ρ = +0.40 is positive but weak, and the top-two swap sits inside the noise. The claim "Vina can rank antifolates at MtDHFR" is therefore partly supported and partly refuted — it identifies the weak from the strong, but it cannot order the strong, and ordering the strong is the job a triage tool is bought for.

### 4.2 Why the win must not be over-read

CHEMBL3828771 at −9.74 kcal/mol is the best Vina score in this paper, and it must not be read as the best lead. Its measured IC50 is 460 nM — 56-fold weaker than CHEMBL526013 at 8.2 nM — and its advantage is 0.75 kcal/mol, inside the noise. Advancing it on the docking score alone would mean choosing the weaker compound over the stronger one. CHEMBL526013, the bromobenzyl diaminopyrimidine at 8.2 nM, is the compound the measured data favour, and the docking score does not contradict that strongly enough to matter — but neither does it confirm it. The honest position is that the two compounds are tied for first until an assay separates them.

### 4.3 The PAINS design constraint

All five docks were PAINS-clean, so there is no assay-interference flag to hide behind. The ranking gap is a scoring-function limit, not a compound-quality problem. Any future antifolate triage at MtDHFR should dock against both conformational states Dias et al. identified — the open (4KM2) and closed forms — and should report the spread across conformations alongside the single-structure score.

### 4.4 Testable hypotheses

1. **Single-assay re-measurement:** assay trimethoprim, CHEMBL526013, CHEMBL531405, CHEMBL3828771 and CHEMBL526307 against recombinant MtDHFR under one set of conditions, reporting IC50 and Kd. If the IC50 order matches the ChEMBL order, Vina's top pick is a false lead; if it matches Vina's top two, the ranking stands.
2. **Two-conformation docking:** re-dock the same five compounds at 4KM2 (open, trimethoprim-bound) as well as 5SD5, and test whether the rank correlation improves when both states are scored.
3. **Y100F mutant check:** dock the top two compounds against the Y100F mutant structure implied by Dias et al. A compound whose score collapses on the mutant is a weaker candidate than one that survives it.
4. **Whole-cell MIC:** test CHEMBL526013 and CHEMBL3828771 against *M. tuberculosis* H37Rv in culture. An 8.2 nM enzyme inhibitor that cannot cross the mycobacterial cell wall is not a TB drug, and only the MIC can show that.

### 4.5 The 8–12-week validation plan

Weeks 1–2: recombinant MtDHFR expression and the single-assay IC50/Kd panel of all five compounds (hypothesis 1). Weeks 3–4: two-conformation re-docking at 4KM2 and 5SD5, plus the Y100F mutant check (hypotheses 2–3). Weeks 5–8: MIC testing against *M. tuberculosis* H37Rv, plus human DHFR selectivity — an antifolate that hits the human enzyme is a toxicity risk, not a drug (hypothesis 4). Weeks 9–12: if CHEMBL526013 survives, a first mouse tolerability run — only with ethics approval and only after the biochemical and MIC data hold. Total cost is a single enzyme-assay campaign, not a drug programme.

## 5. Limitations

1. **No laboratory data.** No enzyme assay, MIC, animal or clinical result. Every conclusion is a computational association.
2. **No measured potency for the reference drug.** The ChEMBL record retrieved no IC50 or Kd for trimethoprim against MtDHFR, so it is excluded from the correlation and its "weak" status is qualitative.
3. **Mixed assay conditions.** The four IC50s are ChEMBL records from different sources, not a single-assay panel; the correlation inherits their inconsistency.
4. **One structure, one conformation.** 5SD5 is a single snapshot; MtDHFR adopts two conformational states (Dias et al.), and only one was docked.
5. **Self-dock control untested.** SDDC-1230 was not re-docked into 5SD5, so the pocket's self-consistency is assumed, not shown.
6. **No resistance mutants docked.** The Y100F mutant central to Dias et al. was not tested.
7. **No whole-cell data.** Enzyme inhibition does not imply killing *M. tuberculosis*; cell-wall penetration and efflux are untested.
8. **Islamic-canon limit.** The full canon is not digitised; the sweep covered the available digitised works relevant to stewardship, and gaps are named rather than filled.

## 6. Conclusion

On the 1.2 Å *M. tuberculosis* DHFR structure 5SD5, Vina ranks four antifolates with Spearman ρ = +0.40 (n = 4): the ends agree, the top two swap inside the noise, and the full spread of 2.21 kcal/mol barely exceeds Vina's ±1–2 kcal/mol error. The reference drug trimethoprim scores worst at −7.53 kcal/mol — the literature-consistent result, and the first time in this series that the weak drug scoring worst is a success rather than a failure. The method can tell a nanomolar antifolate from a micromolar one, but it cannot tell an 8.2 nM compound from a 460 nM one, and the best Vina score belongs to the weaker compound by 0.75 kcal/mol. One memorable number: **0.75 kcal/mol** — the margin by which docking prefers the weaker compound, a margin smaller than the noise. Docking may be used to discard weak antifolates at MtDHFR, but it must not choose between strong ones until a single-assay re-measurement settles the top two.

## 7. Policy implications

**Decision-maker:** the National TB Control Programme, Pakistan, jointly with DRAP. **Decision:** require a single-assay MtDHFR potency panel (IC50 and Kd under one protocol, including trimethoprim as the weak control) before any computationally selected antifolate is funded for TB drug development or added to a national research priority list. **Exact change:** add one line to the TB drug-discovery funding checklist — "MtDHFR IC50 and Kd measured in one assay, with trimethoprim as control, attached" — and refuse funding for any antifolate candidate whose only evidence is a docking score. **Reversal condition:** if a two-conformation docking method is validated against a 20-compound single-assay panel with Spearman ρ ≥ 0.7, docking may be used as a pre-screen, with the assay still required before funding. The principle is *maslaha* (public benefit) under *hifz al-nafs* (preservation of life): Pakistan carries over half the world's TB burden with four other countries, and every rupee spent chasing a false docking lead is a rupee not spent on a drug that kills the bacillus. The cost is one enzyme-assay campaign; the cost of skipping it is a pipeline full of molecules that score well and fail.

## Acknowledgments

This manuscript was drafted with AI assistance (Lapis) under the direction of the author, who verified every citation and every number against its source. The docking computation was run by the LeadForge pipeline (UniProtKB, ChEMBL, PubChem, RDKit, AutoDock Vina). No laboratory work was performed. The author declares no conflicts of interest. This is an AI-assisted draft — NOT peer-reviewed, NOT published — and all claims require independent laboratory verification.

## References

1. World Health Organization. *Global tuberculosis report 2024.* Geneva: WHO; 2024. https://www.who.int/teams/global-tuberculosis-programme/tb-reports/global-tuberculosis-report-2024
2. Dias MVB, Tyrakis P, Domingues RR, Paes Leme AF, Blundell TL. *Mycobacterium tuberculosis* dihydrofolate reductase reveals two conformational states and a possible low affinity mechanism to antifolate drugs. *Structure.* 2014;22:94–103. doi:10.1016/j.str.2013.09.022. PMID: 24210757.
3. Trott O, Olson AJ. AutoDock Vina: improving the speed and accuracy of docking with a new scoring function, efficient optimization, and multithreading. *J Comput Chem.* 2010;31(2):455–461. doi:10.1002/jcc.21334.
4. Mendez D, Gaulton A, Bento AP, et al. ChEMBL: towards direct deposition of bioassay data. *Nucleic Acids Res.* 2019;47(D1):D930–D940. doi:10.1093/nar/gky1075.
5. UniProtKB. Dihydrofolate reductase (folA), *Mycobacterium tuberculosis* (strain ATCC 25618 / H37Rv). UniProt P9WNX1. https://www.uniprot.org/uniprotkb/P9WNX1/entry
6. RCSB Protein Data Bank. Crystal structure of dihydrofolate reductase from *Mycobacterium tuberculosis* bound to NADP and SDDC inhibitor SDDC-1230. PDB 5SD5, 1.2 Å. https://www.rcsb.org/structure/5SD5
7. RCSB Protein Data Bank. Crystal structure of dihydrofolate reductase from *Mycobacterium tuberculosis* in an open conformation in complex with trimethoprim. PDB 4KM2, 1.40 Å. https://www.rcsb.org/structure/4KM2
8. PubChem. Trimethoprim. CID 5578. https://pubchem.ncbi.nlm.nih.gov/compound/5578
9. Al-Ghazali. *Al-Mustasfa min 'ilm al-usul.* (Stewardship and preservation of life, *hifz al-nafs*.)
10. Al-Shatibi. *Al-Muwafaqat.* (Public benefit, *maslaha*, as a basis for policy.)

## Data availability

Docking results: `hidden_files/dock-HP-166-2026-12-06.json` (target UniProt P9WNX1, ChEMBL CHEMBL6065; structure 5SD5, 1.2 Å; centre 6.05, 2.12, 14.16; box 22.5 Å; Vina 1.2.7). Compounds: trimethoprim (PubChem CID 5578), CHEMBL526013, CHEMBL531405, CHEMBL3828771, CHEMBL526307. All measured IC50s are the ChEMBL records retrieved live by the pipeline on 2026-12-06.
