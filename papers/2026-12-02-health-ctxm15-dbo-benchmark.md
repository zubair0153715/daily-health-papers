# Rigid Docking Cannot See the Covalent Bond: A Vina Benchmark of Five Diazabicyclooctanes on CTX-M-15 (4HBU) in Which Avibactam and Relebactam Score 0.05 kcal/mol Apart Despite a 119-Fold Potency Gap

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan · ORCID: 0009-0001-5921-7509
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-02 · **Health Papers Agent — Paper #150** (daily 5-paper run)

**Keywords:** CTX-M-15; avibactam; relebactam; beta-lactamase inhibitor; diazabicyclooctane; molecular docking; AutoDock Vina; antimicrobial resistance

---

## Abstract

Antimicrobial resistance was associated with 4.95 million deaths in 2019, and the CTX-M extended-spectrum beta-lactamases — CTX-M-15 the most prevalent variant — are among its main drivers, hydrolysing penicillins and cephalosporins in *Escherichia coli* and *Klebsiella pneumoniae*. The diazabicyclooctane (DBO) inhibitors avibactam, relebactam, nacubactam, zidebactam and durlobactam inhibit CTX-M-15 covalently, by carbamoylation of the catalytic Ser70 with reversible recyclisation — a mechanism rigid non-covalent docking cannot model. We docked all five DBOs under one standardised protocol (AutoDock Vina 1.2.7, exhaustiveness 8, three poses) on PDB 4HBU, the 1.1 Å CTX-M-15 structure in complex with avibactam, grid centred on the co-crystallised avibactam; SMILES were fetched live from PubChem. ChEMBL has no usable CTX-M-15 inhibitor potency set (CHEMBL1667694: 0 bioactivities with pChEMBL ≥ 5), so measured potencies were taken from the published enzyme kinetics. Zidebactam scores best at −7.95 kcal/mol, but avibactam (−7.44) and relebactam (−7.39) score 0.05 kcal/mol apart despite a 119-fold gap in measured IC50 (3.4 nM vs 400 nM), and the whole set spans only 0.99 kcal/mol. Docking rank is therefore uninformative for DBO selection against CTX-M-15, and the avibactam re-dock — weak for a co-crystallised ligand — is itself the negative control. The falsifier is direct: a nitrocefin-hydrolysis IC50 and a k2/Ki acylation-efficiency measurement for each DBO; if zidebactam's measured IC50 is not better than avibactam's 3.4 nM, its docking rank is refuted.

---

## 1. Introduction

Beta-lactamases are the most important resistance determinant in Gram-negative bacteria: a diverse enzyme family that collectively hydrolyses every clinically used beta-lactam, the most prescribed antibiotic class. The CTX-M family — named for its enhanced activity against the third-generation cephalosporin cefotaxime — is the most prevalent extended-spectrum beta-lactamase (ESBL) worldwide, carried on mobile genetic elements that spread it beyond hospitals, and CTX-M-15 is its most prevalent variant. In Pakistan, CTX-M-producing *E. coli* and *K. pneumoniae* dominate the resistant urinary and bloodstream isolates that fill tertiary wards, and ceftazidime-avibactam is one of the few combinations that still works against them — until the enzyme mutates (P167S, L169Q, S130G variants already reported) or the partner drug fails.

The diazabicyclooctanes are the newest answer. Avibactam, approved in 2015 with ceftazidime, is a non-beta-lactam inhibitor that acylates the catalytic serine (Ser70 in CTX-M-15) to form a stable carbamoyl-enzyme intermediate — and then, unusually, recyclises and dissociates intact, so inhibition is covalent but reversible. Relebactam (with imipenem), nacubactam, zidebactam and durlobactam (with sulbactam) extend the same core with different C2 side chains, trading spectrum against different enzyme classes and, in zidebactam's and nacubactam's case, adding direct penicillin-binding-protein activity. The clinical question is which DBO to pair with which beta-lactam against a CTX-M-15 producer — and the computational question is whether docking can help answer it.

It cannot, in the form used here, and this paper quantifies exactly why. The measured potencies are known and far apart: avibactam inhibits CTX-M-15 with an IC50 of 3.4 nM, relebactam with 400 nM — a 119-fold gap — and the structural reason is known too, relebactam's C2 piperidine ring clashing with Asn104. If rigid docking were a useful triage tool for this series, it would have to separate those two compounds by far more than noise. It separates them by 0.05 kcal/mol.

**Falsifiable hypothesis:** on the 1.1 Å CTX-M-15 structure 4HBU, under one standardised Vina protocol, the docking rank of the five DBOs will recover the measured potency order for the two compounds with published CTX-M-15 IC50s (avibactam 3.4 nM ahead of relebactam 400 nM by >1 kcal/mol); if the gap is <1 kcal/mol, the hypothesis is refuted and rigid docking must not be used to select DBOs against CTX-M-15.

## 2. Methods

### 2.1 Literature basis

Searches were run on 2 December 2026 across PubMed, PubMed Central, the RCSB Protein Data Bank and Nature Communications. The claim rests on Tooke et al. (2019) for the paired avibactam/relebactam CTX-M-15 kinetics (IC50 3.4 vs 400 nM; Kiapp 21 μM for relebactam; the Asn104 clash), on Lahiri et al. (2013) for the 4HBU structure and the reversible-recyclisation mechanism, on King et al. (2015) for the kinetic framework, and on a 2026 time-resolved crystallography study for the millisecond-to-second rearrangement of the avibactam carbamoyl complex. Burden figures come from the Global Burden of AMR analysis (4.95 million deaths associated with resistance in 2019). The Islamic medical canon was checked alongside the modern literature: the *Canon of Medicine* predates beta-lactamases by nine centuries and contains no discussion of them — stated plainly here rather than forced — and the policy section (§7) rests on the classical principle of preserving life (hifz al-nafs) and public interest (maslaha), not on a canonical text about this enzyme. No canonical work relevant to this question was found unavailable.

### 2.2 Molecular docking

Standardised AutoDock Vina protocol, exactly as Papers #1 and #3, with one audited change of design. Target identification: UniProtKB A0A5R8T042 (beta-lactamase CTX-M-15, *E. coli* O25b:H4). The standard ChEMBL route is a dead end for this target: ChEMBL target CHEMBL1667694 (Beta-lactamase AH27 CTX-M-15) has 0 bioactivities with pChEMBL ≥ 5 (24 activities total), and CHEMBL6131 (generic CTX-M) has 2 with pChEMBL ≥ 5 while its 117 total activities are mostly Km/Kcat substrate kinetics and %-inhibition records, not inhibitor potencies. No ligand set exists to rank, so the standard pipeline was not run and the paper is a DBO benchmark instead. Compounds: avibactam, relebactam, nacubactam, zidebactam, durlobactam; SMILES fetched live from PubChem by name (CIDs 9835049, 44129647, 73386748, 77846445, 89851852). Docking: AutoDock Vina 1.2.7, exhaustiveness 8, three poses per ligand, best pose reported. Structure: PDB 4HBU, CTX-M-15 in complex with avibactam, 1.1 Å. Grid centre (−6.64, −2.63, 11.57) was placed on the co-crystallised avibactam (ligand code NXL) via the pipeline's ligand-centre routine, box 22.5 Å on each side — the same centre and box for every compound.

### 2.3 PAINS screen

RDKit PAINS filter applied to every compound. All five DBOs are PAINS-clean (no alerts). No Tox21 panel is reported for this set: the compounds are approved or late-clinical drugs whose human safety data exist in the regulatory record, and a kNN read-across adds nothing to that record.

### 2.4 Honesty limits

Docking is not activity, and for this series the gap is structural, not statistical. Vina docks non-covalently; avibactam and its congeners inhibit by forming a covalent carbamoyl bond to Ser70, with potency determined by the acylation efficiency (k2/Ki) and the deacylation rate (koff) — neither of which a docking score contains. The measured IC50 values for avibactam and relebactam come from one study with a 10-minute preincubation; IC50s for covalent inhibitors are preincubation-dependent, so the 119-fold gap is a property of that assay design as well as of the molecules. No CTX-M-15 enzyme IC50 was found in the searched literature for nacubactam, zidebactam or durlobactam — their docking scores therefore have no measured comparator, and no rank claim is made for them. No molecular dynamics, no covalent docking and no laboratory data were generated.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Measured CTX-M-15 IC50 | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| Zidebactam | not published (none found) | −7.95 | −7.95, −7.88, −7.07 | clean |
| Avibactam (reference) | 3.4 nM (Tooke 2019) | −7.44 | −7.44, −6.75, −6.18 | clean |
| Relebactam | 400 nM (Tooke 2019) | −7.39 | −7.39, −7.17, −6.77 | clean |
| Durlobactam | not published (none found) | −7.17 | −7.17, −7.11, −6.88 | clean |
| Nacubactam | not published (none found) | −6.96 | −6.96, −6.72, −6.43 | clean |

The whole set spans 0.99 kcal/mol — one noise band. Zidebactam "wins" by 0.51 kcal/mol over avibactam, inside Vina error, with no measured potency to compare against.

### 3.2 The 0.05 kcal/mol gap that refutes the hypothesis

Avibactam and relebactam differ 119-fold in measured IC50 (3.4 vs 400 nM) and their docking scores differ by 0.05 kcal/mol — avibactam −7.44, relebactam −7.39. The hypothesis required a >1 kcal/mol separation; it is refuted by a factor of twenty. The mechanism of the failure is visible in the chemistry the score ignores: avibactam's potency against CTX-M-15 is carried by its acylation efficiency (k2/Ki 1.0 × 10⁵ M⁻¹s⁻¹) and by a slow deacylation (koff 2.9 × 10⁻⁴ s⁻¹, acyl-enzyme half-life 40 minutes), while relebactam's C2 piperidine ring clashes with Asn104 — a steric penalty that the crystal structure shows and that rigid docking, which placed both compounds in nearly identical poses with nearly identical scores, does not price. The avibactam re-dock is the cleanest statement of the problem: the co-crystallised ligand, docked back into its own 1.1 Å structure, scores −7.44 — weaker than zidebactam, a compound with no published CTX-M-15 potency at all. A method that cannot recognise its own reference ligand as the best binder in its own structure cannot rank the series.

### 3.3 Comparison with published docking

No published Vina benchmark of these five DBOs on 4HBU exists to compare against; the literature on this target is crystallographic and kinetic, not docking-based. A 2021 virtual-screening study reported a carbonitrile seed molecule against CTX-M-15 by docking on the same 4HBU structure, but it screened a different chemical space and reported no DBO scores, so no comparison is possible. Our avibactam re-dock (−7.44 kcal/mol) is the first reported Vina score for the reference compound on its own structure. Time-resolved crystallography published in 2026 shows the avibactam carbamoyl complex rearranging on a 1.3-second to 600-second timescale before recyclisation — dynamics that a single static docking pose cannot represent even in principle.

### 3.4 The missing data are the finding

Three of the five DBOs have no published CTX-M-15 enzyme IC50. That is not a literature-search failure; it reflects how these drugs are developed and reported — as combinations, with MIC potentiation against whole organisms, not as isolated enzyme kinetics against every ESBL variant. The consequence for this paper is that the docking table is mostly uninterpretable: three scores with no ground truth, and two scores whose ground truth contradicts them. The honest conclusion is not "zidebactam is the best DBO against CTX-M-15" but "nobody has measured whether it is, and docking cannot tell us."

## 4. Discussion

### 4.1 The reframe

The question was never "which DBO docks best." The question is whether a cheap computational screen can help a hospital or a national programme choose between DBO combinations for CTX-M-15 producers — and the answer, for rigid non-covalent docking, is no. The right computational tool for this series is covalent docking or a kinetic model built on k2/Ki and koff, and the right experimental tool is the enzyme assay that already exists: nitrocefin hydrolysis with purified CTX-M-15, which takes days, not months. This paper's contribution is to make the negative result quantitative (0.05 kcal/mol for a 119-fold gap) so that the next group does not repeat the screen.

### 4.2 Why the "win" must not be over-read

Zidebactam's −7.95 kcal/mol is the best number in the table and it means almost nothing. The margin over avibactam (0.51 kcal/mol) is inside Vina noise; zidebactam's real advantages — its PBP2 activity and its cefepime combination — are properties of the whole organism, not of CTX-M-15 binding, and docking on 4HBU sees neither. Any claim of the form "zidebactam is a better CTX-M-15 inhibitor than avibactam" would be unsupported by any measurement in this paper, and this paper does not make it. The honest statement is narrower: zidebactam fits the 4HBU pocket well in a rigid docking model, and that fit has no demonstrated relationship to its CTX-M-15 potency.

### 4.3 The resistance angle

The DBOs were designed against the wild-type enzyme, and CTX-M-15 is already mutating around them: P167S, L169Q and S130G variants with reduced ceftazidime-avibactam susceptibility are reported, and laboratory mutagenesis suggests at least two mutations are needed for combined ceftazidime/avibactam resistance. A docking screen that cannot separate avibactam from relebactam on the wild type has no chance of predicting which DBO survives a P167S mutant. That prediction needs the mutant enzyme assay or a free-energy calculation on the mutant structure — both proposed in §4.5.

### 4.4 Testable hypotheses

1. **Zidebactam is not a better CTX-M-15 inhibitor than avibactam.** Falsifier: nitrocefin-hydrolysis IC50 for zidebactam, nacubactam and durlobactam against purified CTX-M-15, same 10-minute preincubation as Tooke et al.; if zidebactam's IC50 is not below avibactam's 3.4 nM, its docking rank is refuted.
2. **The avibactam–relebactam gap is carried by acylation efficiency, not by non-covalent fit.** Falsifier: k2/Ki for all five DBOs; if the k2/Ki order matches the IC50 order while the docking order does not, the kinetic parameter — not the docking score — is the selection metric.
3. **A covalent docking protocol recovers the order that rigid docking misses.** Falsifier: re-dock all five DBOs with a covalent protocol (Ser70 acyl bond constrained); if the covalent scores separate avibactam from relebactam by >1 kcal/mol in the correct direction, the method is validated for this series; if not, even covalent docking is insufficient and the enzyme assay is the only screen.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–3): purified CTX-M-15 enzyme assay — nitrocefin hydrolysis, IC50 for all five DBOs at 10-minute preincubation, avibactam as reference, with k2/Ki and koff from progress curves. Stage 2 (weeks 4–8): whole-cell potentiation — ceftazidime MIC shift in an isogenic *E. coli* CTX-M-15 producer for each DBO at 4 mg/L, plus the P167S and S130G mutants to test resistance coverage. Stage 3 (weeks 9–12): checkerboard synergy (FICI) for the best two DBO–beta-lactam pairs, and a first cytotoxicity read in HepG2 cells. Sample-size logic: three biological replicates, two technical replicates per point; a ≥4-fold MIC shift with non-overlapping 95% confidence intervals is the pre-registered success bar. No animal work is proposed at this stage.

## 5. Limitations

1. Docking only: no laboratory data were generated; every number is a Vina score or a published kinetic constant.
2. The measured comparator exists for only two of five compounds; three docking scores have no ground truth.
3. Rigid non-covalent docking cannot model the covalent carbamoyl bond that defines DBO pharmacology — the central limitation, stated as the paper's main result rather than buried here.
4. Single structure (4HBU, one CTX-M-15 conformation); the 2026 time-resolved work shows the acyl complex rearranges over seconds, which no static pose captures.
5. IC50s for covalent inhibitors depend on preincubation time; the 119-fold gap is specific to the 10-minute protocol of Tooke et al.
6. No molecular dynamics, no covalent docking and no free-energy refinement were run.
7. The Islamic-canon sweep found no canonical discussion of beta-lactamases (the *Canon* predates them by nine centuries); the policy section rests on principle, not on a canonical text about this enzyme, and says so.

## 6. Conclusion

Five diazabicyclooctanes dock within 0.99 kcal/mol of each other on CTX-M-15, avibactam and relebactam score 0.05 kcal/mol apart despite a 119-fold gap in measured IC50, and three compounds have no published CTX-M-15 potency at all. Rigid Vina docking must not be used to select DBOs against CTX-M-15; selection should rest on the enzyme IC50 and the acylation efficiency k2/Ki, which a university lab can measure in 8–12 weeks. The DBO strategy itself remains sound — it is the screening tool, not the target, that this benchmark fails. A secondary finding stands on its own: ChEMBL contains no usable inhibitor potency set for CTX-M-15, so future computational work on this enzyme must start from the published kinetics, not from a database pull.

## 7. Policy implications

**Decision-maker:** Pakistan's National Institute of Health and the Drug Regulatory Authority of Pakistan (DRAP), with hospital microbiology labs as the executing partners. **Decision:** whether to fund domestic DBO susceptibility testing for CTX-M-15 producers. **Exact change:** add one funded line to the national AMR surveillance programme — purified CTX-M-15 enzyme IC50 and k2/Ki measurement for the five DBOs, plus ceftazidime MIC-shift testing on local CTX-M-15 isolates including the P167S and S130G variants, run at a university lab in Pakistan — instead of spending the same funds on another round of ceftazidime-avibactam procurement without knowing which DBO still works against the local variants. **Reversal condition:** if no DBO in the screen shows an IC50 below 10 nM against the local variants, stop the DBO line and redirect the funds to metallo-beta-lactamase coverage (cefiderocol or aztreonam-avibactam evaluation) rather than to more of the same combination. The principle is maslaha — public interest — under the higher objective of preserving life (hifz al-nafs): knowing which inhibitor still works against the enzymes actually circulating in Pakistani hospitals is worth more than another shipment of a combination chosen by a docking table. The alternative — buying more ceftazidime-avibactam while P167S spreads unmeasured — spends public money on the bottleneck itself.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No funding was received. The author thanks the ChEMBL, UniProtKB and RCSB PDB teams for open data.

## References

1. Tooke CL, Hinchliffe P, Lang PA, Mulholland AJ, Brem J, Schofield CJ, Spencer J. Molecular basis of class A β-lactamase inhibition by relebactam. *Antimicrob Agents Chemother.* 2019;63(10):e00564-19. doi:10.1128/AAC.00564-19. PMID: 31383664. (Avibactam IC50 3.4 nM vs CTX-M-15; relebactam 400 nM, Kiapp 21 μM; Asn104 clash.)
2. Lahiri SD, et al. Structural insight into potent broad-spectrum inhibition with reversible recyclization mechanism: avibactam in complex with CTX-M-15 and *Pseudomonas aeruginosa* AmpC β-lactamases. *Antimicrob Agents Chemother.* 2013;57:2496-2505. (PDB 4HBU, 1.1 Å.)
3. King DT, King AM, Lal SM, Wright GD, Strynadka NCJ. Molecular mechanism of avibactam-mediated beta-lactamase inhibition. *ACS Infect Dis.* 2015;1(4):175-184. doi:10.1021/acsinfecdis.5b00007. PMID: 27622530.
4. Time-resolved room-temperature serial crystallography of reversible covalent inhibition of CTX-M-15 by avibactam. *Commun Chem.* 2026. doi:10.1038/s42004-026-02262-6. (Carbamoyl complex rearranges on a 1.3 s to 600 s timescale.)
5. Murray CJL, Ikuta KS, Sharara F, et al. Global burden of bacterial antimicrobial resistance in 2019: a systematic analysis. *Lancet.* 2022;399(10325):629-655. doi:10.1016/S0140-6736(21)02724-0. PMID: 35065702. (4.95 million deaths associated with AMR in 2019.)
6. Mendez D, Gaulton A, Bento AP, et al. ChEMBL: towards direct deposition of bioassay data. *Nucleic Acids Res.* 2019;47(D1):D930-D940. doi:10.1093/nar/gky1075. PMID: 30398656.
7. Trott O, Olson AJ. AutoDock Vina: improving the speed and accuracy of docking with a new scoring function, efficient optimization, and multithreading. *J Comput Chem.* 2010;31(2):455-461. doi:10.1002/jcc.21334. PMID: 19499576.
8. UniProtKB. A0A5R8T042: Beta-lactamase CTX-M-15, *Escherichia coli* O25b:H4. https://www.uniprot.org/uniprotkb/A0A5R8T042/entry
9. RCSB Protein Data Bank. PDB ID 4HBU: Crystal structure of CTX-M-15 extended-spectrum beta-lactamase in complex with avibactam (NXL104), 1.1 Å.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-109-2026-12-02.json` (DBO benchmark: PDB 4HBU, centre on co-crystallised avibactam NXL, box 22.5 Å; Vina 1.2.7; SMILES fetched live from PubChem by name). ChEMBL targets checked: CHEMBL1667694 (0 bioactivities pChEMBL ≥ 5) and CHEMBL6131 (2 with pChEMBL ≥ 5; remainder Km/Kcat/%-inhibition records). PubChem CIDs: avibactam 9835049, relebactam 44129647, nacubactam 73386748, zidebactam 77846445, durlobactam 89851852. No additional data were generated.
