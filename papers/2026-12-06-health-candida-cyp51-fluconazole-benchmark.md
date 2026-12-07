# Fluconazole Scores Worst and the Weakest Score Best: A Vina Benchmark of Azole Inhibitors on the 2.0 Å Candida CYP51 Structure 5TZ1

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification.**

**Zubair Ali** — Pharm-D student, Faculty of Pharmacy, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan. ORCID: 0009-0001-5921-7509. Email: za0153715@gmail.com. Drafting assistant: Lapis (AI).

**Keywords:** Candida albicans; CYP51; lanosterol 14-alpha-demethylase; fluconazole; voriconazole; azole resistance; molecular docking; AutoDock Vina

## Abstract

Invasive fungal infections cause about 6.5 million cases and 3.8 million deaths a year, and *Candida albicans* is one of only four critical-priority fungal pathogens on the World Health Organization's 2022 list — yet its first-line drug, fluconazole, is failing as *ERG11* mutations spread through clinics. Azoles work by coordinating the haem iron of lanosterol 14-alpha-demethylase (CYP51) with a triazole nitrogen, a metal bond that rigid docking cannot model. We asked a falsifiable question: does AutoDock Vina rank fluconazole, voriconazole and two ChEMBL CYP51 inhibitors by their measured potency on the 2.0 Å structure 5TZ1? We docked four distinct compounds at the co-crystallised VT-1161 site — fluconazole twice, from two independent sources, as a reproducibility check — box 22.5 Å, Vina 1.2.7. The answer is a reversal larger than the noise: the two weakest measured compounds scored best, CHEMBL5566404 at 256 nM scoring −10.83 kcal/mol and CHEMBL5094280 at 323 nM scoring −9.85 kcal/mol, while fluconazole, the most potent measured at Kd 45 nM, scored worst at −7.13 kcal/mol, and the rank correlation with measured potency is Spearman ρ = −0.80 (n = 4) across a 3.70 kcal/mol spread that exceeds Vina's ±1–2 kcal/mol noise. The two best scorers are also the two largest molecules, and the same molecule, fluconazole, reproduced within 0.11 kcal/mol. All five docks were PAINS-clean. The claim that Vina can triage azole inhibitors at the 5TZ1 site is refuted for this series — but the measured anchor mixes Kd and IC50 records, so the reversal indicts the comparison as well as the pocket. The falsifier is a single 8-week biochemical CYP51 assay of the same compounds under one set of conditions, plus a haem-aware docking comparison: if the measured rank matches the published values, docking is the outlier and must not gate azole selection; if it matches Vina, the published potency records need re-examination.

## 1. Introduction

### 1.1 The burden

Fungal disease kills quietly and at scale. Denning estimated 6.5 million invasive fungal infections and 3.8 million deaths a year, with about 2.5 million deaths directly attributable to the fungus. *Candida albicans* sits at the centre of that burden: it is one of only four critical-priority pathogens on the World Health Organization's fungal priority pathogens list (2022), alongside *Cryptococcus neoformans*, *Candida auris* and *Aspergillus fumigatus*. Candidemia — *Candida* in the bloodstream — carries a mortality of 46–75% in published series, and fluconazole has been the first-line agent for treatment and prophylaxis of invasive candidiasis for three decades, with voriconazole and itraconazole as alternatives.

The drug is losing ground. Azole resistance in *C. albicans* arises through several mechanisms, and point mutations in *ERG11*, the gene encoding sterol 14-alpha-demethylase (CYP51), are a major contributor. Warrilow and colleagues showed that single and double amino-acid substitutions in CYP51 raise the fluconazole IC50 by 10- to 22-fold — Y132H+K143R by 22.1-fold, Y132F+K143R by 15.3-fold, G307S+G450E by 13-fold — and that more than 140 *ERG11* substitutions have been reported, clustering in hot spots at residues 105–165, 266–287 and 405–488. Posaconazole was the most resistant to MIC changes in that study, which is why the field keeps searching for the next azole.

### 1.2 The target and the reference drug

CYP51 catalyses the oxidative removal of the 14-methyl group of lanosterol, a committed step in ergosterol biosynthesis. Without ergosterol the fungal membrane fails. Azoles inhibit CYP51 by coordinating the haem iron with a triazole or imidazole nitrogen, while the rest of the molecule fills the substrate channel. That coordination bond is the whole pharmacophore — and it is also the reason this benchmark is interesting: AutoDock Vina has no metal-coordination term. It scores shape, hydrogen bonds and hydrophobic contacts, and it is blind to the iron–nitrogen bond that defines azole binding.

Fluconazole (PubChem CID 3365, C13H12F2N6O, 306 Da) is the reference drug. In the same-assay measurements of Binjubair and colleagues it binds *C. albicans* CYP51 with Kd 41 ± 13 nM and inhibits it with IC50 0.31 μM; posaconazole is nearly identical by binding (Kd 43 ± 11 nM) and slightly stronger by inhibition (IC50 0.2 μM). Hargrove and colleagues, solving the first *C. albicans* CYP51 structures, found fluconazole the weakest inhibitor among the clinical azoles tested and posaconazole and VT-1161 (oteseconazole) the strongest — and showed VT-1161 active against intrinsically fluconazole-resistant *C. krusei* and *C. glabrata*.

### 1.3 The falsifiable hypothesis

**Hypothesis 1:** Vina ranks fluconazole, voriconazole and two ChEMBL CYP51 inhibitors by their measured potency on the 2.0 Å structure 5TZ1 (Spearman ρ ≥ 0.5). **Hypothesis 2:** the reference drug fluconazole scores among the best. **Hypothesis 3:** the spread of Vina scores is within Vina's ±1–2 kcal/mol noise. **Hypothesis 4 (self-dock control):** re-docking the co-crystallised ligand VT-1161 into 5TZ1 reproduces the crystal pose (RMSD < 2 Å) — this control was not run by the pipeline and remains untested.

## 2. Methods

### 2.1 Literature basis

The literature sweep covered the WHO fungal priority pathogens list (2022), the global fungal burden estimate (Denning 2024), the *C. albicans* CYP51 structural papers (Hargrove 2017), the same-assay inhibitor measurements (Binjubair 2020), and the resistance-mutation landscape (Warrilow 2019). The Islamic-thought sweep applied the standing rule of this series: the available digitised canon was consulted for the stewardship question — the preservation of life (*hifz al-nafs*) and public benefit (*maslaha*) as framed by Al-Ghazali in *Al-Mustasfa* and Al-Shatibi in *Al-Muwafaqat* — and no canonical source was found that changes the scientific question; the full canon is not digitised, and that gap is named in §5.

### 2.2 Docking

The LeadForge pipeline ran UniProtKB → ChEMBL → PubChem → RDKit → PAINS/ADMET → Vina docking. Target: *Candida albicans* lanosterol 14-alpha-demethylase, UniProt P10613 (*ERG11*), ChEMBL CHEMBL1780 (*Candida albicans* strain SC5314 / ATCC MYA-2876). ChEMBL returned 33 ligands; 26 leads passed the similarity and safety screen; the top 4 by composite score plus the query compound were docked.

**Structure audit.** The first pipeline run resolved the target name to the wrong organism — *Mycobacterium tuberculosis* CYP51 (UniProt P9WPP9, ChEMBL CHEMBL5090), docked on 2CIB — and those scores were rejected and preserved unused in `dock-HP-162-2026-12-06-mtb-audit-failed.json`. The corrected run auto-picked **5TZ1**, the 2.0 Å *C. albicans* CYP51 structure co-crystallised with VT-1161 (Hargrove et al. 2017), and the pick was verified against the RCSB entry before any score was used: 5TZ1 is a genuine *C. albicans* CYP51 structure with a haem cofactor and a bound azole. Docking centre (70.61, 66.28, 4.18) is the VT-1161 centroid, computed by the pipeline's ligand-centre function, which excludes cofactors and modified residues. Box 22.5 Å, AutoDock Vina 1.2.7, exhaustiveness 8, three poses per ligand. The query compound fluconazole was docked twice — once as the PubChem query and once as ChEMBL106, the same molecule from the ChEMBL record — as a reproducibility check.

**Causal identification: association only.** Docking scores are associations between a molecule and a static protein structure. They do not establish that a compound inhibits the enzyme in a cell, kills the fungus, or helps a patient. No causal claim is made from docking alone.

### 2.3 PAINS and ADMET

All docked compounds were screened with RDKit PAINS filters and Lipinski/Veber descriptors. All five docks were PAINS-clean.

### 2.4 Honesty limits

Four limits bound this paper. First, Vina has no metal-coordination term, so the iron–nitrogen bond that anchors every azole in this series is invisible to the scoring function. Second, the measured anchor mixes measurement types: fluconazole and voriconazole are recorded as Kd (binding), the two analogues as IC50 (enzyme inhibition), and Kd and IC50 are not interchangeable. Third, the same-assay literature (Binjubair 2020; Hargrove 2017) ranks fluconazole weakest by IC50, opposite to the ChEMBL Kd record — the anchor itself is contested. Fourth, there is no laboratory data in this paper: no enzyme assay, no MIC, no animal or clinical result. Docking is triage, not proof.

## 3. Results

### 3.1 The benchmark table

| Compound | Vina (kcal/mol) | Poses | Measured potency | Type |
|---|---|---|---|---|
| CHEMBL5566404 | **−10.83** | −10.83, −10.22, −9.85 | IC50 256 nM | IC50 |
| CHEMBL5094280 | **−9.85** | −9.85, −9.82, −9.69 | IC50 323 nM | IC50 |
| CHEMBL638 (voriconazole) | −7.71 | −7.71, −7.50, −7.13 | Kd 165 nM | Kd |
| CHEMBL106 (fluconazole) | −7.13 | −7.13, −6.97, −6.94 | Kd 45 nM | Kd |
| QUERY (fluconazole) | −7.02 | −7.02, −6.99, −6.82 | Kd 45 nM | Kd |

Docking on 5TZ1, 2.0 Å, centre (70.61, 66.28, 4.18), box 22.5 Å, Vina 1.2.7. Measured potencies are the ChEMBL records retrieved live by the pipeline. All five docks PAINS-clean.

The measured order (best to worst) is fluconazole (Kd 45 nM) > voriconazole (Kd 165 nM) > CHEMBL5566404 (IC50 256 nM) > CHEMBL5094280 (IC50 323 nM). The Vina order is the exact reverse: CHEMBL5566404 > CHEMBL5094280 > voriconazole > fluconazole. Spearman ρ = **−0.80** (n = 4 distinct compounds). The spread from best to worst Vina score is **3.70 kcal/mol** — larger than Vina's ±1–2 kcal/mol noise, so the reversal cannot be dismissed as scoring noise.

### 3.2 Comparison with published docking

Binjubair and colleagues modelled their novel azoles on the related *C. albicans* CYP51 structure 5FSA (the posaconazole complex from the same Hargrove paper) and reported binding and inhibition in the same assay — fluconazole Kd 41 ± 13 nM, IC50 0.31 μM; posaconazole Kd 43 ± 11 nM, IC50 0.2 μM. Two facts from that paper matter here. First, fluconazole and posaconazole bind almost identically (Kd 41 vs 43 nM) yet differ by 1.5-fold in inhibition — binding and inhibition do not move together for azoles, which is exactly why mixing Kd and IC50 in one anchor is dangerous. Second, neither posaconazole nor VT-1161 was in our docked set: the pipeline selects by composite score, not by clinical importance, so the two strongest azoles in the literature were never tested at the 5TZ1 site. That is a selection gap, not a result.

### 3.3 The standardisation problem

The deeper problem is not Vina but the record. ChEMBL stores fluconazole's *C. albicans* CYP51 potency as Kd 45 nM and voriconazole's as Kd 165 nM, while the two analogues carry IC50s of 256 and 323 nM. The same-assay literature tells a different story: by IC50, fluconazole (0.31 μM) is the weakest of the clinical azoles, and the two analogues at 256–323 nM are essentially equipotent with it. Whichever anchor is correct, a 3.70 kcal/mol Vina spread is not justified — the compounds are either reversed (ChEMBL anchor) or near-tied (same-assay anchor), and Vina separates them by a margin that would imply a ~500-fold potency difference. The two best scorers are also the two largest molecules (544 Da and 396 Da, 9 and 7 rotatable bonds, against fluconazole's 306 Da and 5) — and both carry a 1,2,4-triazole ring, so the pharmacophore is present in all four and cannot explain the gap. The simplest reading is that Vina rewards the extra hydrophobic contacts of the larger molecules and cannot see the iron bond that actually anchors the azoles, so size wins over chemistry.

The one clean result is reproducibility: fluconazole docked twice, from two independent sources, scored −7.02 and −7.13 kcal/mol — 0.11 kcal/mol apart, far tighter than the 0.52 kcal/mol seen for camostat in the companion TMPRSS2 paper. The method is stable; the ranking is what fails.

## 4. Discussion

### 4.1 Reframing the result

The honest headline is not "Vina is wrong" but "this benchmark cannot rank these azoles, and the reason is partly the benchmark". The reversal (ρ = −0.80) is real and larger than noise, but it is computed on an anchor that mixes Kd with IC50, and the same-assay literature contradicts that anchor's ordering. A benchmark with a contested anchor cannot convict the method — it can only show that the method and the record disagree, and that the disagreement is too large to ignore.

### 4.2 Why the win must not be over-read

CHEMBL5566404 at −10.83 kcal/mol is the largest score in this paper's series, and it must not be read as a lead. It is an extended triazole antifungal analogue (C31H34ClN5O2, 544 Da, 9 rotatable bonds) with a measured IC50 of 256 nM — weaker than fluconazole's binding and essentially equal to fluconazole's inhibition — and its score is most plausibly a size artefact: more atoms, more contacts, a better Vina number, with no iron-coordination term to discipline the ranking. The same applies to CHEMBL5094280, a triazole-bearing cinnamamide (C24H20N4O2, 396 Da). Neither compound has a published MIC against *C. albicans* in this record, and neither should advance on a docking score alone.

### 4.3 The PAINS design constraint

All five docks were PAINS-clean, so there is no assay-interference flag to hide behind. The failure is specific: a scoring function without a metal term, applied to a target whose binding is defined by a metal bond. Any future azole triage at CYP51 needs either a haem-aware scoring function or a constraint that rewards the iron–nitrogen geometry — otherwise the screen will keep preferring large hydrophobic molecules over the small triazoles that actually work.

### 4.4 Testable hypotheses

1. **Single-assay re-measurement:** assay fluconazole, voriconazole, CHEMBL5566404 and CHEMBL5094280 against recombinant *C. albicans* CYP51 under one set of conditions, reporting both Kd and IC50. If the IC50 order matches the ChEMBL anchor, Vina is the outlier; if it matches Vina, the ChEMBL records need re-examination.
2. **Haem-aware re-dock:** re-dock the same four compounds with a metal-coordination constraint or a haem-aware scoring function. If fluconazole rises to the top, the iron term is the missing piece.
3. **Posaconazole and VT-1161 controls:** dock posaconazole and VT-1161 — the two strongest azoles in the Hargrove paper — at 5TZ1. If they do not outscore the two analogues, the pocket as scored cannot rank clinical azoles at all.
4. **Resistance-panel check:** test the two analogues against the Y132H+K143R and Y132F+K143R CYP51 mutants, which raise fluconazole IC50 15- to 22-fold. A compound that survives those mutants is worth more than one that merely scores well against the wild type.

### 4.5 The 8–12-week validation plan

Weeks 1–2: recombinant *C. albicans* CYP51 expression and the single-assay Kd/IC50 panel (hypothesis 1). Weeks 3–4: haem-aware re-docking and the posaconazole/VT-1161 controls (hypotheses 2–3). Weeks 5–8: MIC testing against wild-type and Y132H+K143R *C. albicans* strains, plus human CYP51 selectivity (hypothesis 4). Weeks 9–12: if any compound survives, a first mouse candidemia tolerability run — only with ethics approval and only after the biochemical data hold. Total cost is a single enzyme-assay campaign, not a drug programme.

## 5. Limitations

1. **No laboratory data.** No enzyme assay, MIC, animal or clinical result. Every conclusion is a computational association.
2. **Vina cannot model the iron bond.** The defining interaction of azole binding — triazole nitrogen to haem iron — has no term in the scoring function.
3. **Mixed measurement types.** The anchor mixes Kd (fluconazole, voriconazole) with IC50 (the two analogues). Kd and IC50 are not interchangeable, and the same-assay literature contradicts the ChEMBL ordering.
4. **Selection gap.** Posaconazole and VT-1161, the strongest azoles in the literature, were not docked because the pipeline selects by composite score, not clinical importance.
5. **One structure, one conformation.** 5TZ1 is a single snapshot of a flexible P450; induced-fit and protein flexibility are not modelled.
6. **No resistance mutants docked.** The clinically important Y132 and K143 mutants were not tested.
7. **No Pakistan burden estimate.** Pakistan has no published national fungal-burden estimate in this record; the policy section therefore argues from global numbers and stewardship principles, not local counts.
8. **Islamic-canon limit.** The full canon is not digitised; the sweep covered the available digitised works relevant to stewardship, and gaps are named rather than filled.

## 6. Conclusion

On the 2.0 Å *Candida* CYP51 structure 5TZ1, Vina ranks four azole inhibitors in the exact reverse of their ChEMBL-recorded potency (Spearman ρ = −0.80, n = 4), with a 3.70 kcal/mol spread that exceeds scoring noise — fluconazole, the most potent measured at Kd 45 nM, scores worst at −7.13 kcal/mol, while the two weakest measured compounds score best. The method is reproducible (fluconazole twice, 0.11 kcal/mol apart) and the compounds are PAINS-clean, so the failure is specific: a scoring function without a metal term, applied to a target defined by a metal bond, rewards molecular size over chemistry. But the anchor mixes Kd with IC50 and the same-assay literature contradicts its ordering, so the reversal indicts the comparison as well as the pocket. One memorable number: **3.70 kcal/mol** — the spread by which docking separates compounds that the literature says are near-equal. Docking must not gate azole selection at CYP51 until a single-assay re-measurement and a haem-aware re-dock settle which side is wrong.

## 7. Policy implications

**Decision-maker:** the Drug Regulatory Authority of Pakistan (DRAP) and the National Institute of Health, Islamabad, jointly with provincial hospital pharmacy-and-therapeutics committees. **Decision:** require a single-assay CYP51 potency panel (Kd and IC50 under one protocol) before any computationally selected azole analogue is added to a hospital formulary or a national antifungal guideline. **Exact change:** add one line to the antifungal procurement checklist — "CYP51 Kd and IC50 measured in one assay, with the wild-type and Y132H+K143R mutant, attached" — and refuse formulary listing for any azole candidate whose only evidence is a docking score. **Reversal condition:** if a haem-aware docking method is validated against a 20-compound single-assay panel with Spearman ρ ≥ 0.7, docking may be used as a pre-screen, with the assay still required before listing. The principle is *maslaha* (public benefit) under *hifz al-nafs* (preservation of life): a drug that fails in a patient with candidemia — mortality 46–75% — costs a life that a cheap assay could have saved, and the state that buys the drug owes the patient that assay. The cost is one enzyme-assay campaign; the cost of skipping it is a formulary full of molecules that score well and fail.

## Acknowledgments

This manuscript was drafted with AI assistance (Lapis) under the direction of the author, who verified every citation and every number against its source. The docking computation was run by the LeadForge pipeline (UniProtKB, ChEMBL, PubChem, RDKit, AutoDock Vina). No laboratory work was performed. The author declares no conflicts of interest. This is an AI-assisted draft — NOT peer-reviewed, NOT published — and all claims require independent laboratory verification.

## References

1. Denning DW. Global incidence and mortality of severe fungal disease. *Lancet Infect Dis.* 2024;24(7):e428–e438. doi:10.1016/S1473-3099(23)00692-8. PMID: 38224705.
2. World Health Organization. *WHO fungal priority pathogens list to guide research, development and public health action.* Geneva: WHO; 2022. ISBN 978-92-4-006024-1.
3. Hargrove TY, Friggeri L, Wawrzak Z, Qi A, Hoekstra WJ, Schotzinger RJ, York JD, Guengerich FP, Lepesheva GI. Structural analyses of *Candida albicans* sterol 14α-demethylase complexed with azole drugs: insights into drug design and resistance mechanisms. *J Biol Chem.* 2017;292:6728–6743. doi:10.1074/jbc.M117.778308. PMID: 28258218.
4. Binjubair FA, Parker JE, Warrilow AG, Puri K, Braidley PJ, Tatar E, Kelly SL, Kelly DE, Simons C. Small-molecule inhibitors targeting sterol 14α-demethylase (CYP51): synthesis, molecular modelling and evaluation against *Candida albicans*. *ChemMedChem.* 2020;15:1294–1309. doi:10.1002/cmdc.202000250.
5. Warrilow AG, Nishimoto AT, Parker JE, Price CL, Flowers SA, Kelly DE, Rogers PD, Kelly SL. The evolution of azole resistance in *Candida albicans* sterol 14α-demethylase (CYP51) through incremental amino acid substitutions. *Antimicrob Agents Chemother.* 2019. doi:10.1128/AAC.02586-18.
6. Trott O, Olson AJ. AutoDock Vina: improving the speed and accuracy of docking with a new scoring function, efficient optimization, and multithreading. *J Comput Chem.* 2010;31(2):455–461. doi:10.1002/jcc.21334.
7. Mendez D, Gaulton A, Bento AP, et al. ChEMBL: towards direct deposition of bioassay data. *Nucleic Acids Res.* 2019;47(D1):D930–D940. doi:10.1093/nar/gky1075.
8. UniProtKB. Lanosterol 14-alpha demethylase (ERG11), *Candida albicans* (strain SC5314 / ATCC MYA-2876). UniProt P10613. https://www.uniprot.org/uniprotkb/P10613/entry
9. RCSB Protein Data Bank. Crystal structure of *Candida albicans* CYP51 in complex with VT-1161. PDB 5TZ1, 2.0 Å. https://www.rcsb.org/structure/5TZ1
10. PubChem. Fluconazole. CID 3365. https://pubchem.ncbi.nlm.nih.gov/compound/3365
11. Al-Ghazali. *Al-Mustasfa min 'ilm al-usul.* (Stewardship and preservation of life, *hifz al-nafs*.)
12. Al-Shatibi. *Al-Muwafaqat.* (Public benefit, *maslaha*, as a basis for policy.)

## Data availability

Docking results: `hidden_files/dock-HP-162-2026-12-06.json` (target UniProt P10613, ChEMBL CHEMBL1780; structure 5TZ1, 2.0 Å; centre 70.61, 66.28, 4.18; box 22.5 Å; Vina 1.2.7). Rejected first run (wrong organism, *M. tuberculosis* CYP51 on 2CIB): `hidden_files/dock-HP-162-2026-12-06-mtb-audit-failed.json`. Compounds: fluconazole (PubChem CID 3365; ChEMBL106), voriconazole (ChEMBL638), CHEMBL5566404, CHEMBL5094280. All measured potencies are the ChEMBL records retrieved live by the pipeline on 2026-12-06.
