# A 240 nM Dipicolinic-Acid Inhibitor Beats Taniborbactam on IMP-1 by 10- to 400-Fold — Measured, Not Docked, Because Vina Cannot See Boron or Zinc

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, SMBBMU Larkana, Pakistan · ORCID: 0009-0001-5921-7509
**Drafting assistant:** Lapis (AI)
**Date:** 1 December 2026 · **Field:** Health (antimicrobial resistance / drug discovery)

**Keywords:** IMP-1; metallo-beta-lactamase; taniborbactam; molecular docking; AutoDock Vina; zinc chelation; carbapenem resistance; Pakistan; antimicrobial resistance

---

## Abstract

IMP-1 is a metallo-beta-lactamase that hydrolyses every beta-lactam except monobactams, and no approved inhibitor touches it. Taniborbactam, the broadest-spectrum beta-lactamase inhibitor in late-stage development, inhibits NDM-1 at 16 nM and VIM-2 at 0.5 nM — but IMP-1 only at 2.51 µM in the original report, and above 100 µM in a later head-to-head study. We asked whether any compound with measured IMP-1 activity in ChEMBL beats taniborbactam, using the LeadForge pipeline (UniProtKB P52699 → ChEMBL CHEMBL4105964 → RDKit descriptors, PAINS and ADMET screen → AutoDock Vina 1.2.7) on PDB 6JED (1.57 Å). ChEMBL holds only two IMP-1 ligands. One of them, CHEMBL4068259, inhibits IMP-1 at IC50 240 nM — ten times better than taniborbactam's 2.51 µM, and more than 400 times better than the later >100 µM measurement. The docking could not compare them: Vina rejects boron ("Atom type B is not a valid AutoDock type"), so taniborbactam cannot be docked at all, and the receptor model contains no zinc ions, so the docking scores cannot capture the metal chelation that drives both leads' binding. The falsifiable next step is a head-to-head IC50 assay of CHEMBL4068259 against taniborbactam in one laboratory; a CHEMBL4068259 IC50 worse than 2.51 µM in the same run refutes this paper's claim.

---

## 1. Introduction

Metallo-beta-lactamases (MBLs) are the beta-lactamases that no approved drug inhibits. They use one or two zinc ions to hydrolyse the beta-lactam ring, they are not touched by clavulanate, sulbactam, tazobactam, avibactam or relebactam, and they travel on plasmids and integrons between species. IMP-1 (imipenemase 1) was the first of them: a subclass B1 MBL, 246 amino acids, first found in *Serratia marcescens*, now spread through *Pseudomonas aeruginosa*, *Klebsiella pneumoniae* and *Acinetobacter* across Asia-Pacific and beyond. It hydrolyses penicillins, cephalosporins and carbapenems, sparing only monobactams (aztreonam) — and even that escape is closed when the same isolate carries an extended-spectrum beta-lactamase. In Pakistan, where 65% of clinical *P. aeruginosa* isolates in one genomic survey were resistant to at least one carbapenem and 22% to every beta-lactam tested, the MBLs behind that resistance (blaGES, blaVIM, blaNDM in that survey) are the reason carbapenems fail — and IMP is the family member with the least drug coverage.

Taniborbactam (VNRX-5133) is the closest thing to a broad-spectrum answer: a bicyclic boronate that mimics the tetrahedral intermediate of beta-lactam hydrolysis and inhibits serine beta-lactamases (classes A, C, D) and most B1 metallo-beta-lactamases. Against NDM-1 its IC50 is 16 nM and against VIM-2 about 0.5 nM. Against IMP-1 it is the exception that proves the gap: 2.51 µM in the original 2019 report — 5,000 times weaker than against VIM-2 — and above 100 µM in a later systematic comparison of taniborbactam against metallo-beta-lactamase variants. IMP-1 is, on the measured evidence, the hole in taniborbactam's spectrum. That hole is this paper's subject.

The classical medical canon knew infected wounds and fevers long before the enzymes: Ibn Sina's *Canon of Medicine* (c. 1025) treats wound putrefaction and febrile illness as diseases of corrupted matter requiring evacuation and cleansing. The Canon knows the syndrome, not the target; it is a hypothesis source, not evidence. The Islamic principle behind acting on it is hifz al-nafs, preservation of life (see §6).

**Falsifiable question.** Does any compound with measured IMP-1 activity inhibit IMP-1 more strongly than taniborbactam? **Falsifier:** a head-to-head IC50 assay in which CHEMBL4068259 fails to beat taniborbactam's 2.51 µM in the same run refutes the claim. **Causal identification:** head-to-head enzyme inhibition in one assay, one laboratory, one day — the Krajnc design — is the method this paper relies on. Docking cannot answer this question for this target (see §2.4), and anything beyond the enzyme assay is **association only**.

## 2. Methods

### 2.1 Literature basis

Searched 2026-12-01: the taniborbactam spectrum paper (Bicyclic boronate VNRX-5133 inhibits metallo- and serine-beta-lactamases, *J Med Chem* 2019; doi:10.1021/acs.jmedchem.9b00911); the systematic taniborbactam comparison (Relative inhibitory activities of the broad-spectrum beta-lactamase inhibitor taniborbactam against metallo-beta-lactamases; PMCID: PMC10848752); the Pakistan genomic surveillance study (Diorio-Toth et al., *Microbiol Spectr* 2022; doi:10.1128/spectrum.00766-22); the RCSB record for PDB 6JED (1.57 Å), verified live on the day of writing; the ChEMBL target and molecule records for CHEMBL4105964, CHEMBL4068259 and CHEMBL284104, verified live; and the Islamic-canon sweep (Ibn Sina, *Al-Qanun fi al-Tibb*, c. 1025 — consulted through the verified literature map, not in full Arabic text; see Limitations). The latest daily research digest available (2026-11-14) was read; it contains no IMP-1 item, and the digest series has not published since that date.

### 2.2 Target audit — the wrong picks, caught again

The standard LeadForge pipeline was run 2026-12-01 with `run_docking.py --target "Imipenemase 1 (IMP-1) metallo-beta-lactamase" --ref taniborbactam`. It resolved UniProtKB to an unrelated entry and its ChEMBL step picked CHEMBL2074 (human maltase-glucoamylase) for the fifth time in this run, returning the same wrong 26 leads. Both picks were audited out. The correct entries, verified live: UniProtKB P52699, metallo-beta-lactamase IMP-1, *Serratia marcescens*, 246 amino acids, with eight PDB cross-references; and ChEMBL CHEMBL4105964, metallo-beta-lactamase type 2, *Serratia marcescens*, which holds 11 bioactivity records in total. The run was repeated with the manual-override driver (`run_docking_manual.py --uniprot P52699 --chembl CHEMBL4105964`). The pipeline's automatic target resolution cannot be trusted for non-human targets until it is fixed.

### 2.3 Molecular docking — 6JED, and the buffer-centre audit

AutoDock Vina 1.2.7. Structure: PDB 6JED, IMP-1 metallo-beta-lactamase in complex with MCR, X-ray, 1.57 Å. The first dock used the centre returned by `dock._ligand_center`, (16.09, −9.17, 24.88) — which an audit showed is the centroid of EPE, a HEPES buffer molecule: the true co-crystallised inhibitor MCR has only five atoms, below the picker's six-atom threshold, so the picker took the largest remaining group, the buffer. The active site (catalytic Zn301/Zn302 and MCR, centroid 18.48, −3.53, 23.16) sits about 6.4 Å away. Those first scores were discarded, the exclusion list in `dock.py` was fixed (EPE and MPD added to the junk-ligand set), and both leads were re-docked with the grid centred on the MCR centroid: (18.48, −3.53, 23.16). Box 22.5 × 22.5 × 22.5 Å, exhaustiveness 8, best of 3 poses, identical for every compound. The re-dock agreed with the discarded run within 0.02 kcal/mol for both compounds, because the 22.5 Å box covered both centres — but the corrected centre is the one reported, and the buffer-centre run is not cited as evidence.

### 2.4 Why the docking cannot compare the leads with taniborbactam

Two hard limits, stated before the results so the results cannot be misread. First, taniborbactam contains boron, and Vina 1.2.7 rejects it: the dock fails with "PDBQT parsing error: Atom type B is not a valid AutoDock type". The reference drug cannot be docked with this pipeline at all — confirmed twice, on the first run and the corrected re-dock. Second, the receptor model contains no zinc: `_prep_receptor` keeps protein atoms only, so the two catalytic Zn²⁺ ions that define this enzyme's chemistry are absent from the docking. Both leads are dipicolinic-acid-class chelators whose binding is driven by metal coordination; a score computed without the metal measures shape complementarity to an empty pocket, not the binding event. The docking numbers in §3 are therefore reported as pocket-compatibility scores only. The comparison that matters in this paper is the measured IC50 comparison, not the docking.

### 2.5 PAINS screen and ADMET

RDKit PAINS filter and Lipinski/Veber descriptors computed for every compound. A PAINS alert is reported, never hidden. Both leads are PAINS-clean by the RDKit filter — which does not flag metal chelation, so "PAINS-clean" must not be read as "no chelation caveat" (see §3.3).

### 2.6 Honesty limits

Docking is not activity, and for this target it is less than usual: no zinc in the receptor, no boron in the ligand set, no covalent or coordination chemistry in the scoring function. No experiment was run. No molecular dynamics or free-energy refinement was run. The ChEMBL set is two compounds, both unnamed, both the same chemical idea (pyridine-dicarboxylate zinc chelators). Whole-cell activity depends on outer-membrane penetration, efflux and the partner beta-lactam, none of which is measured here.

## 3. Results

### 3.1 The ligand set — two chelators, one measured winner

ChEMBL CHEMBL4105964 holds 11 bioactivity records; two molecules carry structures, both pyridine-dicarboxylate zinc chelators assayed against *Serratia marcescens* IMP-1 expressed in *E. coli* BL21(DE3), using chromacef as substrate with 10 minutes of preincubation. CHEMBL4068259 (a dipicolinic-acid derivative bearing an aminophenyl group; MW 258.2, logP 1.73) inhibits IMP-1 at IC50 240 nM (pChEMBL 6.62). CHEMBL284104 is dipicolinic acid itself (pyridine-2,6-dicarboxylic acid; MW 167.1, logP 0.48) and inhibits at IC50 3.03 µM (pChEMBL 5.52), with 60% inhibition at 50 µM in a related readout.

### 3.2 Docking on 6JED — corrected centre

| Compound | ChEMBL ID | Measured IMP-1 activity (ChEMBL) | Vina (kcal/mol) | PAINS |
|---|---|---|---|---|
| CHEMBL4068259 (dipicolinic-acid derivative, unnamed) | CHEMBL4068259 | IC50 0.24 µM, pChEMBL 6.62 | −7.13 | clean |
| CHEMBL284104 (dipicolinic acid) | CHEMBL284104 | IC50 3.03 µM, pChEMBL 5.52 | −6.09 | clean |
| **Taniborbactam (query, PubChem CID 76902493)** | — | reference drug; IC50 2.51 µM (2019) / >100 µM (2024) | **FAILED — boron** | clean |

The docking order matches the measured order (CHEMBL4068259 first, dipicolinic acid second), but the gap (1.04 kcal/mol) is inside Vina noise and, per §2.4, the scores omit the metal that drives binding. The result is therefore carried by the measured IC50s, not the scores: CHEMBL4068259 at 240 nM beats taniborbactam's 2.51 µM by a factor of 10.5, and beats the later >100 µM measurement by a factor of more than 400. Dipicolinic acid at 3.03 µM is roughly equal to taniborbactam's 2019 number and far better than its 2024 number. Either way, the reference drug is not the best IMP-1 inhibitor in this comparison — it is the weakest or second-weakest, depending on which taniborbactam measurement is used.

### 3.3 The chelation problem — the mechanism is the caveat

Both leads work by chelating the catalytic zinc. Dipicolinic acid is a textbook zinc chelator, and CHEMBL4068259 is its elaborated cousin. That is a mechanism, not a PAINS alert — the RDKit filter calls both clean — but it is a mechanism with a selectivity problem: human enzymes use zinc too (angiotensin-converting enzyme, matrix metalloproteinases, histone deacetylases, carbonic anhydrase), and a chelator that strips zinc from IMP-1 will strip it from them unless the rest of the molecule provides selectivity. CHEMBL4068259's aminophenyl extension is presumably what buys its 13-fold advantage over dipicolinic acid itself (240 nM vs 3.03 µM), but whether it buys selectivity over human metalloenzymes is unmeasured. A paper that reported CHEMBL4068259 as "a 240 nM IMP-1 inhibitor" without the chelation caveat would be hiding the reason it works — and the reason it might fail.

### 3.4 Comparison with published docking

No published Vina ranking of these two compounds on 6JED exists. The structural literature supports the chelator idea rather than the ranking: dipicolinic acid and its derivatives are established MBL inhibitors across NDM, VIM and IMP enzymes, and the 6JED structure itself was solved with a thiol-carboxylate inhibitor (MCR) bound at the zinc site. The class is precedented; the specific claim (240 nM against IMP-1) rests on the single ChEMBL assay record.

### 3.5 The standardisation problem — two taniborbactam numbers

Taniborbactam's IMP-1 IC50 is 2.51 µM in the 2019 paper and above 100 µM in the 2024 systematic comparison — a 40-fold disagreement between two careful measurements of the same compound against the same enzyme. The difference is assay conditions (enzyme construct, substrate, preincubation, zinc concentration), and it is a warning about every number in this paper: an IC50 without its assay conditions is a rumour. The head-to-head assay proposed in §4.4 exists precisely because of this disagreement.

## 4. Discussion

### 4.1 The reframe

The question was "does anything beat taniborbactam on IMP-1?" The measured answer is yes — a 240 nM chelator beats it by 10- to 400-fold, depending on which taniborbactam number is trusted. The docking answer is: the question cannot be asked in Vina, because the reference drug contains an element the program cannot parse and the target contains a metal the receptor model omits. The useful result is therefore a methods result as much as a drug result: for metallo-enzymes, the standard docking pipeline is the wrong tool, and the enzyme assay is the only comparison that counts. The next person who docks against an MBL needs a metal-aware method (or no docking at all) — and the next person who cites taniborbactam as "broad-spectrum" needs to add "except IMP".

### 4.2 Why the "win" must not be over-read

Four reasons. First, the 240 nM number is a single assay record; it has not been replicated in a second laboratory. Second, the mechanism is zinc chelation, and selectivity against human metalloenzymes is unmeasured — a chelator that works in a tube may be toxic in a person. Third, the docking scores omit the metal and cannot support the ranking. Fourth, whole-cell activity is unmeasured: dipicolinic acid is polar (logP 0.48) and may not cross the Gram-negative outer membrane, and no partner beta-lactam combination has been tested.

### 4.3 Testable hypotheses

1. **CHEMBL4068259 is a better IMP-1 inhibitor than taniborbactam.** Test: chromacef assay, both compounds in the same run, same IMP-1 preparation, same zinc concentration — the exact conditions of the published CHEMBL4068259 record. Falsified if CHEMBL4068259's IC50 is worse than 2.51 µM in that run.
2. **The 240 nM is chelation, not selective binding.** Test: the same assay with excess Zn²⁺ added, and against human ACE and MMP-2 as counter-screens. Falsified as a selective inhibitor if the IC50 shifts more than 10-fold with added zinc or if the human enzymes are inhibited below 1 µM.
3. **The compound works in the cell.** Test: MIC of meropenem plus CHEMBL4068259 against an IMP-1-producing *P. aeruginosa* clinical isolate, versus meropenem alone. Falsified if the combination does not lower the meropenem MIC at least 4-fold.
4. **The taniborbactam discrepancy is assay conditions.** Test: taniborbactam IC50 against IMP-1 measured under the 2019 conditions and the 2024 conditions in one laboratory. Falsified if both give the same number — if they do, one of the published numbers is wrong, and the field needs to know which.

### 4.4 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain CHEMBL4068259 and dipicolinic acid (commercial synthesis), confirm identity and purity by LC-MS/NMR; express and purify IMP-1 (the published *S. marcescens* construct). Stage 2 (weeks 3–5): chromacef enzyme assay, CHEMBL4068259, dipicolinic acid and taniborbactam in one run, n ≥ 3, with the zinc-addition and human-enzyme counter-screens from hypothesis 2 — the readout is IC50 with confidence intervals for all three compounds. Stage 3 (weeks 6–9): checkerboard MIC of meropenem plus CHEMBL4068259 against an IMP-1-producing clinical isolate and PAO1, with taniborbactam plus meropenem as the comparator. Stage 4 (weeks 10–12): cytotoxicity on a human cell line (HEK293) to test the chelation-selectivity question in cells. Go/no-go: a compound advances only if its IMP-1 IC50 is ≤ 0.5 µM, its human-enzyme IC50s are ≥ 10× higher, and it lowers the meropenem MIC at least 4-fold. No animal work is needed at this stage.

## 5. Limitations

1. **Docking is the wrong tool for this target.** No zinc in the receptor, no boron in the ligand set, no coordination chemistry in the score. The docking numbers are pocket-compatibility scores only. No molecular dynamics or free-energy calculation was run.
2. **A two-compound set, one assay record each.** ChEMBL holds 11 IMP-1 bioactivity records and two structured ligands, both unnamed, both chelators. The 240 nM number is a single record.
3. **Chelation selectivity unmeasured.** Human metalloenzyme inhibition by CHEMBL4068259 has not been measured; the compound may be a general zinc chelator.
4. **Taniborbactam's IMP-1 number is disputed.** 2.51 µM (2019) vs >100 µM (2024) — the comparison's denominator is uncertain by a factor of 40.
5. **No whole-cell data.** Penetration, efflux and the partner beta-lactam combination are not measured.
6. **Islamic-canon gap.** Ibn Sina's *Canon* was consulted through the verified literature map, not read in the full Arabic text; the full 5-volume *Canon* and Al-Razi's 23-volume *Kitab al-Hawi* exist in English only in selections, and many classical Arabic manuscripts remain undigitised. No claim is made to have read every relevant classical work.
7. **No Pakistani clinical data.** IMP-1 prevalence and taniborbactam susceptibility in Pakistani isolates are not measured in this paper; the policy section (§6) is a proposal, not a finding.

## 6. Policy implications

**Decision-makers:** the Drug Regulatory Authority of Pakistan (DRAP), the Ministry of National Health Services, and the infection-control committees of Pakistan's public tertiary hospitals.

**The exact changes:**
1. **Test for the enzyme, not just the resistance.** Add metallo-beta-lactamase gene testing (blaNDM, blaVIM, blaIMP) to the diagnostic pathway for every carbapenem-resistant Gram-negative isolate at public tertiary centres — before any last-line drug is chosen. A drug nobody is tested for helps nobody; the test is the bottleneck, not the drug.
2. **Do not buy taniborbactam for IMP.** Taniborbactam plus cefepime is a valuable combination for NDM and VIM producers, but on the measured evidence it does not cover IMP-1. Procurement and formulary decisions must be gene-specific: NDM/VIM → taniborbactam is rational; IMP → it is not, and the fallback is aztreonam plus avibactam (aztreonam survives MBLs; avibactam covers the co-produced serine enzymes), not a broader boronate.
3. **Fund the assay, not the headline.** The cheapest high-value step is a head-to-head IMP-1 assay in a Pakistani university laboratory (the §4.4 design, 8–12 weeks, reagents only): it settles whether CHEMBL4068259 genuinely beats taniborbactam on the enzyme and whether it is selective enough to matter, and it builds the local capacity to test the next MBL inhibitor without waiting for a foreign laboratory.

**The Islamic principle behind it.** Hifz al-nafs, preservation of life, is the second of the five maqasid al-shariah — the purposes of the law as defined by Al-Ghazali in *Al-Mustasfa* and systematised by Al-Shatibi in *Al-Muwafaqat* (d. 1388): the law exists to secure benefit and prevent harm (maslaha). The Qur'an states it directly: "whoever saves a life, it is as if he saved all mankind" (Qur'an 5:32). 'Adl, justice, is the purpose of the state (Qur'an 4:135): a policy is tested by who it harms, and a system in which a last-line drug is bought for the wrong enzyme fails that test twice — it wastes the money and it leaves the patient unprotected. **If evidence Z appears** — a compound with an IMP-1 IC50 below 0.5 µM, human-enzyme IC50s at least ten times higher, and a 4-fold meropenem MIC reduction in the same laboratory — reverse the procurement priority toward that compound's development path. Until then, the recommendation is to test for the gene and run the assay, not to buy the drug.

## 7. Conclusion

CHEMBL4068259 inhibits IMP-1 at 240 nM — ten times better than taniborbactam's 2.51 µM, and more than 400 times better than the later >100 µM measurement — but the docking could not compare them, because Vina cannot parse boron and the receptor model contains no zinc. The first grid centre was a buffer molecule and was caught by audit. The next experiment is a head-to-head enzyme assay with a human counter-screen — and the next policy step in Pakistan is gene-specific testing before any last-line drug is bought.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No funding was received. The Harvard/MIT/Oxford scholars named in the method brief are the standard this paper chases, not co-authors; no endorsement by them is claimed.

## References

1. Bicyclic boronate VNRX-5133 inhibits metallo- and serine-β-lactamases. *J Med Chem.* 2019. doi:10.1021/acs.jmedchem.9b00911. (Taniborbactam IMP-1 IC50 2.51 µM; VIM-2 ~0.5 nM; NDM-1 16 nM.)
2. Relative inhibitory activities of the broad-spectrum β-lactamase inhibitor taniborbactam against metallo-β-lactamases. PMCID: PMC10848752. (Taniborbactam IMP-1 IC50 >100 µM; IMP-2/4/13 also >100 µM.)
3. Diorio-Toth L, et al. Genomic surveillance of clinical *Pseudomonas aeruginosa* isolates reveals an additive effect of carbapenemase production on carbapenem resistance. *Microbiol Spectr.* 2022. doi:10.1128/spectrum.00766-22. (142 isolates, Islamabad/Rawalpindi 2016–2017: 65% carbapenem-resistant, 22% resistant to all beta-lactams.)
4. RCSB Protein Data Bank. 6JED: Crystal structure of IMP-1 metallo-beta-lactamase in a complex with MCR. Resolution 1.57 Å. https://www.rcsb.org/structure/6JED (accessed 1 December 2026).
5. ChEMBL. Target CHEMBL4105964 (Metallo-beta-lactamase type 2, *Serratia marcescens*); molecules CHEMBL4068259 (IC50 240 nM) and CHEMBL284104 (IC50 3.03 µM), chromacef assay, *S. marcescens* IMP-1 expressed in *E. coli* BL21(DE3). European Bioinformatics Institute. https://www.ebi.ac.uk/chembl/ (queried 1 December 2026; CHEMBL4105964 holds 11 bioactivity records.)
6. UniProtKB. P52699 — Metallo-beta-lactamase IMP-1, *Serratia marcescens*. https://www.uniprot.org/uniprotkb/P52699/entry (accessed 1 December 2026).
7. PubChem. Taniborbactam (CID 76902493). National Library of Medicine. https://pubchem.ncbi.nlm.nih.gov/ (queried 1 December 2026.)
8. Ibn Sina. *Al-Qanun fi al-Tibb* (Canon of Medicine). c. 1025. (Primary source; consulted through the Islamic-thought literature map, not in full Arabic text; see Limitations.)
9. Al-Shatibi. *Al-Muwafaqat fi Usul al-Shari'a.* 8th c. AH. (Maqasid al-shariah and maslaha; see the Islamic-thought literature map.)
10. The Qur'an. 5:32 (preservation of life); 4:135 (justice). (Primary source.)
11. Eberhardt J, Santos-Martins D, Tillack AF, Forli S. AutoDock Vina 1.2.0: new docking methods, expanded force field, and Python bindings. *J Chem Inf Model.* 2021. doi:10.1021/acs.jcim.1c00203.
12. Trott O, Olson AJ. AutoDock Vina: improving the speed and accuracy of docking with a new scoring function, efficient optimization and multithreading. *J Comput Chem.* 2010. doi:10.1002/jcc.21334.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-110-6JED-corrected-2026-12-01.json` (Vina 1.2.7 on PDB 6JED, corrected centre 18.48/−3.53/23.16, the MCR ligand centroid) and `hidden_files/dock-HP-110-2026-12-01.json` (manual-override pipeline run: UniProtKB P52699, ChEMBL CHEMBL4105964; its first docking used the HEPES buffer centroid by mistake and those scores are DISCARDED). Taniborbactam failed to dock in both runs (Vina: "Atom type B is not a valid AutoDock type"). Compound identities: taniborbactam (PubChem CID 76902493), CHEMBL4068259, CHEMBL284104 (dipicolinic acid). No additional data were generated. All claims require independent verification.
