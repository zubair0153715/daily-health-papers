# Two Siderophore-Cephalosporin Conjugates Out-Dock Ceftazidime on Pseudomonas aeruginosa PBP3 — But Both Carry a Catechol PAINS Alert

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, SMBBMU Larkana, Pakistan · ORCID: 0009-0001-5921-7509
**Drafting assistant:** Lapis (AI)
**Date:** 1 December 2026 · **Field:** Health (antimicrobial resistance / drug discovery)

**Keywords:** Pseudomonas aeruginosa; PBP3; ceftazidime; molecular docking; AutoDock Vina; siderophore; beta-lactam; Pakistan; antimicrobial resistance

---

## Abstract

Pseudomonas aeruginosa is one of the hardest Gram-negative pathogens to treat: in a genomic survey of 142 clinical isolates from Islamabad and Rawalpindi, 65% were resistant to at least one carbapenem and 22% to every beta-lactam tested. Its penicillin-binding protein 3 (PBP3, FtsI) is the essential transpeptidase that builds the cell septum, and ceftazidime kills by acylating it. We asked whether any compound with measured PBP3 activity in ChEMBL binds PBP3 more strongly than ceftazidime, using the LeadForge pipeline (UniProtKB G3XD46 → ChEMBL CHEMBL5225 → RDKit descriptors, PAINS and ADMET screen → AutoDock Vina 1.2.7) on PDB 7AU1 (1.36 Å), with a control re-dock on ceftazidime's own co-crystal 3OCN. ChEMBL holds only two PBP3 ligands with structures, both unnamed siderophore-catechol cephalosporin conjugates. On 7AU1 they out-docked ceftazidime: CHEMBL4872152 scored −9.30 kcal/mol and CHEMBL4634190 −8.94, against ceftazidime's −8.18. Both leads carry a catechol PAINS alert, and their measured PBP3 IC50s (5.0 µM and 2.5 µM, Bocillin competition assay) are modest — and Vina cannot model the covalent acylation that is how beta-lactams actually kill. The falsifiable next step is a head-to-head Bocillin competition assay of both leads against ceftazidime; a lead IC50 worse than ceftazidime's in the same assay refutes this paper's claim that the docking gap is real.

---

## 1. Introduction

*Pseudomonas aeruginosa* is an opportunistic Gram-negative pathogen that thrives where defences are weakest: ventilators, burns, cystic fibrosis lungs, neutropenia. It is a member of the ESKAPE group, and its resistance is layered — chromosomal AmpC beta-lactamase, efflux pumps (MexAB-OprM), porin loss (OprD), and acquired metallo-beta-lactamases — so that a drug can bind its target perfectly and still fail in the cell. In Pakistan the layers are already stacked: whole-genome sequencing of 142 clinical isolates from three hospitals in Islamabad and Rawalpindi (2016–2017) found 46% resistant to piperacillin-tazobactam, 48% to ceftolozane-tazobactam, 65% to at least one carbapenem and 22% to all beta-lactams tested, with carbapenem resistance driven by acquired metallo-beta-lactamases (blaGES, blaVIM, blaNDM) on top of oprD porin mutations. In intensive-care lower-respiratory isolates across Pakistan, imipenem resistance rose from 33.3% to 46.9% and meropenem from 27.3% to 43.6% between 2018 and 2020. A new PBP3 binder that cannot cross the outer membrane or survive AmpC is a docking score, not a drug.

PBP3 (encoded by *ftsI*) is the essential high-molecular-mass penicillin-binding protein that performs the final transpeptidation step of peptidoglycan synthesis at the division septum. Inhibiting it — or deleting the gene — blocks septation and produces filamentation and death. Beta-lactams kill by acylating its nucleophilic serine (Ser294): the drug's beta-lactam ring opens and forms a covalent ester with the serine, and the acyl-enzyme complex is only slowly hydrolysed. Ceftazidime, a third-generation cephalosporin, is a frontline anti-pseudomonal beta-lactam precisely because it acylates PBP3 well. The first P. aeruginosa PBP3 structures (Sainsbury et al. 2011) — apo (3PBN, 2.0 Å) and ceftazidime- and carbenicillin-bound (3OCN and related entries) — showed that drug binding narrows the substrate cleft and that the two beta-lactams sit in the active site in a similar orientation despite their differences. Later structures with siderophore-conjugated monocarbams (PNAS 2011) revealed the affinity elements: a hydrophobic aromatic wall (Tyr503, Tyr532, Phe533) that grips the gem-dimethyl group of aztreonam, and ligand-induced movement of Tyr409 and Arg489.

The classical medical canon knew infected wounds and fevers long before the bacterium: Ibn Sina's *Canon of Medicine* (c. 1025) treats wound putrefaction and febrile illness as diseases of corrupted matter requiring evacuation and cleansing — the pre-modern syndrome that includes the hospital infections this paper addresses. The Canon knows the syndrome, not the target; it is a hypothesis source, not evidence. The Islamic principle behind acting on it is hifz al-nafs, preservation of life (see §6).

**Falsifiable question.** Do ChEMBL ligands with measured anti-PBP3 activity bind *P. aeruginosa* PBP3 more strongly than ceftazidime, as measured by standardised AutoDock Vina docking on an experimental structure? **Falsifier:** a Bocillin competition assay in which either lead's IC50 is worse than ceftazidime's in the same run — or a control re-dock on 3OCN in which ceftazidime beats both leads by ≥ 2 kcal/mol — refutes the claim that the docking gap is real. **Causal identification:** validated-control re-docking — ceftazidime docked into its own co-crystal structure 3OCN — is the method this series uses. Anything beyond docking is **association only**.

## 2. Methods

### 2.1 Literature basis

Searched 2026-12-01: the first PBP3 structures (Sainsbury et al., *J Mol Biol* 2011; PMID 20974151); the siderophore-monocarbam structures (*Proc Natl Acad Sci USA* 2011; doi:10.1073/pnas.1013092107); the cefiderocol PBP3 structure (*Chem Sci* 2024; doi:10.1039/d4sc04937c; PMID 39328188); the Pakistan genomic surveillance study (Diorio-Toth et al., *Microbiol Spectr* 2022; doi:10.1128/spectrum.00766-22); the Pakistan ICU resistance-trend study (*Pak Armed Forces Med J* 2023;73(4):968–972); the RCSB records for PDB 7AU1 (1.36 Å) and 3OCN, verified live on the day of writing; the ChEMBL target and molecule records for CHEMBL5225, CHEMBL4634190 and CHEMBL4872152, verified live; and the Islamic-canon sweep (Ibn Sina, *Al-Qanun fi al-Tibb*, c. 1025 — consulted through the verified literature map, not in full Arabic text; see Limitations). The latest daily research digest available (2026-11-14) was read; it contains no PBP3 item, and the digest series has not published since that date.

### 2.2 Target audit — the wrong UniProt entry, caught

The standard LeadForge pipeline was run 2026-12-01 with `run_docking.py --target "Pseudomonas aeruginosa penicillin-binding protein 3 (PBP3)" --ref ceftazidime`. It resolved UniProtKB to Q9I1K1 — "Probable peptidoglycan D,D-transpeptidase PbpC" — which has no PDB entry at all, and its ChEMBL step picked CHEMBL2074 (human maltase-glucoamylase) again, returning the same wrong 26 leads as the MmpL3 and EhTrxR runs. Both picks were wrong and were audited out. The correct entries, verified live: UniProtKB G3XD46, peptidoglycan D,D-transpeptidase FtsI (the *ftsI* gene product, PBP3), *P. aeruginosa* PAO1, 579 amino acids, with eight PDB cross-references; and ChEMBL CHEMBL5225, penicillin-binding protein 3, *Pseudomonas aeruginosa*, which holds 13 bioactivity records in total. The run was repeated with the manual-override driver (`run_docking_manual.py --uniprot G3XD46 --chembl CHEMBL5225`), which reproduces the pipeline's steps 2–7 with verified IDs. The pipeline's automatic target resolution cannot be trusted for non-human targets until it is fixed; this is the fourth topic in this run hit by the same bug.

### 2.3 Molecular docking — 7AU1

AutoDock Vina 1.2.7. Structure: PDB 7AU1, *P. aeruginosa* PBP3 in complex with a benzoxaborole (compound 12), X-ray, 1.36 Å (Newman et al., high-throughput crystallography of boron-containing inhibitors). The picker takes the best-resolution ligand-bound X-ray structure for the accession; 7AU1 (1.36 Å) outranks the ceftazidime complex 3OCN and the apo structure 3PBN (2.0 Å), which is why the primary benchmark runs on 7AU1. Grid centre = the centroid of the co-crystallised benzoxaborole (S08), computed by `dock._ligand_center`: (−5.97, −0.02, 17.38). Box 22.5 × 22.5 × 22.5 Å, exhaustiveness 8, best of 3 poses, identical for every compound. Ceftazidime docked here is a cross-dock (7AU1 was solved with a benzoxaborole, not ceftazidime); the control in §3.3 is the self re-dock. Receptor prepared by the shared `dock._prep_receptor`; ligands built from SMILES with RDKit 3D conformers.

### 2.4 Control re-dock — 3OCN

Because 7AU1's ligand is a benzoxaborole, the 7AU1 scores are cross-docks for ceftazidime. The control is a second, independent run on PDB 3OCN — *P. aeruginosa* PBP3 in complex with ceftazidime itself (Sainsbury et al. 2011) — with the identical protocol and the grid centred on the co-crystallised (acylated) ceftazidime. All three compounds were re-docked there. If the ranking reverses on 3OCN, the 7AU1 result is discarded.

### 2.5 PAINS screen and ADMET

RDKit PAINS filter and Lipinski/Veber descriptors computed for every compound. A PAINS alert is reported, never hidden. Both leads carry a PAINS alert (catechol); ceftazidime is PAINS-clean.

### 2.6 Honesty limits

Docking is not activity: a Vina score is a binding-energy estimate with ±1–2 kcal/mol noise, not an IC50 — and for beta-lactams it is worse than that, because Vina models only the non-covalent encounter complex, not the covalent acylation of Ser294 that is the actual killing event. No experiment was run. No molecular dynamics or free-energy refinement was run. The ChEMBL set is two compounds, both unnamed, both from the same chemical idea. Whole-cell activity depends on outer-membrane penetration (OprD), efflux (MexAB-OprM), AmpC and metallo-beta-lactamases, none of which docking measures.

## 3. Results

### 3.1 The ligand set — two compounds, one chemical idea

ChEMBL CHEMBL5225 holds 13 bioactivity records; only two molecules carry structures, and both are siderophore-catechol cephalosporin conjugates — a ceftazidime-like cephalosporin core tethered to a catechol iron-binding group, the same design idea as the clinically successful siderophore cephalosporin cefiderocol (which hijacks the bacterium's iron-transport system to cross the outer membrane). Neither compound has a name or a development phase in ChEMBL. Their measured PBP3 activities come from the same Bocillin-FL competition assay: CHEMBL4634190, IC50 2.5 µM (pChEMBL 5.60), which also stabilises PBP3 by ΔTm +7.0 °C at 1 mM in a thermal-shift assay; CHEMBL4872152, IC50 5.0 µM (pChEMBL 5.30).

### 3.2 Docking on 7AU1 — both leads beat ceftazidime

| Compound | ChEMBL ID | Measured PBP3 activity (ChEMBL) | Vina (kcal/mol) | PAINS |
|---|---|---|---|---|
| CHEMBL4872152 (siderophore-cephalosporin, unnamed) | CHEMBL4872152 | IC50 5.0 µM, pChEMBL 5.30 | −9.30 | alert (catechol) |
| CHEMBL4634190 (siderophore-cephalosporin, unnamed) | CHEMBL4634190 | IC50 2.5 µM, pChEMBL 5.60 | −8.94 | alert (catechol) |
| **Ceftazidime (query, PubChem CID 5481173)** | — | reference drug | **−8.18** | clean |

CHEMBL4872152 beats ceftazidime by 1.12 kcal/mol and CHEMBL4634190 by 0.76 — at the edge of Vina noise for the second, just above it for the first. The three poses of each compound are tight (CHEMBL4872152: −9.30/−9.23/−8.92; CHEMBL4634190: −8.94/−8.84/−8.55; ceftazidime: −8.18/−8.03/−7.69), so the ranking is not a single-pose fluke. But the measured order and the docking order disagree: CHEMBL4634190 is the better measured inhibitor (2.5 µM vs 5.0 µM) and the worse docker. As with MmpL3, the docking ranking is not a potency ranking.

### 3.3 Control re-dock on 3OCN — the ranking holds, and ceftazidime improves as expected

| Compound | Vina on 3OCN (kcal/mol) | Poses |
|---|---|---|
| CHEMBL4634190 | −10.60 | −10.60/−10.54/−10.52 |
| CHEMBL4872152 | −10.22 | −10.22/−10.18/−9.41 |
| **Ceftazidime (self re-dock)** | **−9.27** | −9.27/−8.59/−8.40 |

The ranking does not reverse: both leads still beat ceftazidime, now by 1.33 (CHEMBL4634190) and 0.95 (CHEMBL4872152) kcal/mol. Two things changed, both as expected. First, every score is about 1 kcal/mol better than on 7AU1, because 3OCN is the ceftazidime-shaped pocket — the cephalosporin core fits a pocket that was solved around a cephalosporin. Second, ceftazidime's self re-dock (−9.27) is 1.09 kcal/mol better than its cross-dock into the benzoxaborole pocket (−8.18): the drug's own pocket fits it better, which is exactly what a validated control should show. The lead–lead order flipped between the two structures (CHEMBL4872152 first on 7AU1, CHEMBL4634190 first on 3OCN), which is consistent with both gaps sitting near Vina noise — the lead–lead ranking is not stable, but the leads-vs-ceftazidime ranking is stable on both structures, and the pre-registered rule (discard the 7AU1 result if the ranking reverses) does not trigger. The claim that both leads out-dock ceftazidime therefore survives the control; the claim about which lead is better does not, and is not made.

### 3.4 Comparison with published docking

No published Vina ranking of these two compounds on 7AU1 exists. The structural literature supports the design idea rather than the ranking: the siderophore-monocarbam structures (PNAS 2011) show the aromatic wall that grips siderophore conjugates, and the 2024 cefiderocol structure shows a siderophore cephalosporin bound to this same PBP3 — the class works in the clinic, which is stronger evidence for the scaffold than any docking score in this paper.

### 3.5 The standardisation problem — the catechol and the covalent bond

Two confounders dominate this paper. First, both leads carry a catechol, and catechols are PAINS: they chelate iron, redox-cycle, and stick to proteins — exactly the properties that make a siderophore work and exactly the properties that make a screening hit suspect. A catechol that binds PBP3 in a Bocillin assay may be binding the iron in the buffer, the protein surface, or the active site; the assay cannot tell which without a counter-screen (iron competition, a catechol-free analogue). Second, ceftazidime kills by covalent acylation, and Vina cannot score a covalent bond: the −8.18 for ceftazidime is the score of the encounter complex, not of the acyl-enzyme that actually inhibits the protein. Comparing a non-covalent score for a covalent drug against non-covalent scores for non-covalent leads understates the drug. The honest reading is that the leads' docking advantage is a hypothesis about the encounter complex, not a measurement of inhibition.

## 4. Discussion

### 4.1 The reframe

The question was "does anything in ChEMBL bind PBP3 better than ceftazidime?" The docking answer is yes — two siderophore conjugates do, by 0.8–1.1 kcal/mol. The measured answer is: the better docker is the worse inhibitor, both carry a PAINS alert, and the reference drug's real mechanism is invisible to the method. The useful result is therefore not a new lead but a design note: the siderophore-cephalosporin idea is clinically validated (cefiderocol), the two ChEMBL compounds are its unnamed cousins, and the next step is to test whether their PBP3 binding survives an iron-competition counter-screen — not to dock more of them.

### 4.2 Why the "win" must not be over-read

Four reasons. First, the 0.76 kcal/mol gap for CHEMBL4634190 is inside Vina noise. Second, the docking order contradicts the measured order. Third, the catechol PAINS alert means both scores may be artefacts of metal chelation rather than active-site binding. Fourth, ceftazidime's score omits its covalent bond — the comparison is structurally unfair to the drug. And fifth, the whole-cell barriers (OprD, efflux, AmpC, MBLs) decide whether any of this matters in a patient, and none of them is in this paper.

### 4.3 Testable hypotheses

1. **CHEMBL4872152 is not a better PBP3 inhibitor than ceftazidime.** Test: Bocillin-FL competition assay, both compounds in the same run, same PBP3 preparation. Falsified if CHEMBL4872152's IC50 is below ceftazidime's with non-overlapping error.
2. **The catechol is doing the work, not the cephalosporin.** Test: the same assay with 100 µM Fe³⁺ added, and with a catechol-free analogue of CHEMBL4634190. Falsified if the IC50 does not shift with iron and the analogue keeps activity — if it shifts or the analogue dies, the "lead" is a chelator, not a PBP3 inhibitor.
3. **The 7AU1 ranking is stable.** Test: re-dock all three compounds on 7AU1 with three independent Vina seeds and report mean and spread; the 3OCN control (§3.3) is the second half of this test. Falsified if the mean gap between CHEMBL4872152 and ceftazidime falls below 0.5 kcal/mol on either structure.
4. **Whole-cell activity follows PBP3 binding.** Test: MIC against *P. aeruginosa* PAO1 and an efflux-deficient (ΔmexAB-oprM) plus porin-deficient (ΔoprD) pair, with and without iron supplementation. Falsified if the MIC does not improve in the efflux/porin mutants — if it does not, the barrier is not penetration, and the compound's problem is elsewhere.

### 4.4 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain CHEMBL4634190 and CHEMBL4872152 (commercial synthesis), confirm identity and purity by LC-MS/NMR; obtain ceftazidime as the control. Stage 2 (weeks 3–5): Bocillin-FL competition assay against purified *P. aeruginosa* PBP3, all three compounds in one run, n ≥ 3, with the iron-competition and catechol-free-analogue counter-screens from hypothesis 2 — the readout is IC50 with confidence intervals, not a single point. Stage 3 (weeks 6–9): MIC against PAO1, the efflux/porin mutants, and two Pakistani clinical isolates (one carbapenem-susceptible, one carbapenem-resistant), with and without iron supplementation. Stage 4 (weeks 10–12): checkerboard synergy with avibactam (AmpC cover) and a metallo-beta-lactamase inhibitor, to test whether the leads survive the resistance layers that protect the target in the clinic. Go/no-go: a lead advances only if its PBP3 IC50 is ≤ 2.5 µM *and* its PAO1 MIC is ≤ 8 µg/mL *and* the iron counter-screen does not abolish activity. No animal work is needed at this stage.

## 5. Limitations

1. **Docking only, and the wrong physics for the reference drug.** No experiment was run; Vina scores carry ±1–2 kcal/mol noise, and Vina cannot model ceftazidime's covalent acylation of Ser294. No molecular dynamics or free-energy calculation was run.
2. **A two-compound set.** ChEMBL holds 13 PBP3 bioactivity records and only two structured ligands, both unnamed, both the same chemical idea. A diversity-ranked screen could return different leads.
3. **PAINS alerts on both leads.** Both carry a catechol alert; the docking scores may reflect metal chelation rather than active-site binding, and no counter-screen was run.
4. **No whole-cell data.** Penetration, efflux, AmpC and metallo-beta-lactamases are not measured; the Pakistani clinical isolates were not tested.
5. **Islamic-canon gap.** Ibn Sina's *Canon* was consulted through the verified literature map, not read in the full Arabic text; the full 5-volume *Canon* and Al-Razi's 23-volume *Kitab al-Hawi* exist in English only in selections, and many classical Arabic manuscripts remain undigitised. No claim is made to have read every relevant classical work.
6. **No Pakistani clinical data beyond the cited surveys.** PBP3 inhibitor susceptibility in Pakistani isolates is not measured in this paper; the policy section (§6) is a proposal, not a finding.

## 6. Policy implications

**Decision-makers:** the Drug Regulatory Authority of Pakistan (DRAP), the Ministry of National Health Services, and the infection-control committees of Pakistan's public tertiary hospitals.

**The exact changes:**
1. **Prescribe by antibiogram, not by habit.** Require culture and susceptibility testing before carbapenem or ceftazidime use in public hospitals, and publish a hospital antibiogram every six months. In the cited surveys, 65% of *P. aeruginosa* isolates were already carbapenem-resistant — empiric carbapenem prescribing without a culture is prescribing into resistance.
2. **Restrict the drugs that select for the resistance.** Put carbapenems and ceftazidime-avibactam on a restricted list requiring microbiology approval, and audit their use quarterly. If restriction fails, the fallback is a named-patient programme with transparent eligibility, not open prescribing.
3. **Fund the assay, not the headline.** The cheapest high-value step is a Bocillin PBP3 assay in a Pakistani university laboratory (the §4.4 design, 8–12 weeks, reagents only) using local clinical isolates: it settles whether the two leads beat ceftazidime on the pathogen's own protein and whether they survive the local resistance layers, and it builds the local capacity to test the next PBP3 inhibitor without waiting for a foreign laboratory.

**The Islamic principle behind it.** Hifz al-nafs, preservation of life, is the second of the five maqasid al-shariah — the purposes of the law as defined by Al-Ghazali in *Al-Mustasfa* and systematised by Al-Shatibi in *Al-Muwafaqat* (d. 1388): the law exists to secure benefit and prevent harm (maslaha). The Qur'an states it directly: "whoever saves a life, it is as if he saved all mankind" (Qur'an 5:32). 'Adl, justice, is the purpose of the state (Qur'an 4:135): a policy is tested by who it harms, and a system in which the newest antibiotic reaches the private ward while the public ward gets the resistant infection fails that test. **If evidence Z appears** — a lead with a PBP3 IC50 below ceftazidime's *and* a PAO1 MIC below 8 µg/mL that survives the iron counter-screen, all in one laboratory — reverse the procurement priority toward that lead's development path. Until then, the recommendation is to build the testing pathway and run the assay, not to buy the drug.

## 7. Conclusion

Two unnamed siderophore-cephalosporin conjugates out-dock ceftazidime on *P. aeruginosa* PBP3 — CHEMBL4872152 by 1.12 and CHEMBL4634190 by 0.76 kcal/mol on 7AU1 — but both carry a catechol PAINS alert, the measured order contradicts the docking order, and Vina cannot score ceftazidime's covalent bond. The next experiment is a Bocillin competition assay with an iron counter-screen — and the next policy step in Pakistan is antibiogram-guided prescribing before any new-drug procurement.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No funding was received. The Harvard/MIT/Oxford scholars named in the method brief are the standard this paper chases, not co-authors; no endorsement by them is claimed.

## References

1. Sainsbury S, Bird L, Rao V, et al. Crystal structures of penicillin-binding protein 3 from *Pseudomonas aeruginosa*: comparison of native and antibiotic-bound forms. *J Mol Biol.* 2011;405:173–184. doi:10.1016/j.jmb.2010.10.024. PMID: 20974151.
2. Structural basis for effectiveness of siderophore-conjugated monocarbams against clinically relevant strains of *Pseudomonas aeruginosa*. *Proc Natl Acad Sci USA.* 2011. doi:10.1073/pnas.1013092107. (PBP3 aromatic wall Tyr503/Tyr532/Phe533; MC-1 at 1.64 Å.)
3. Smith HG, et al. Structural basis of *Pseudomonas aeruginosa* penicillin binding protein 3 inhibition by the siderophore-antibiotic cefiderocol. *Chem Sci.* 2024;15:16928–16937. doi:10.1039/d4sc04937c. PMID: 39328188.
4. Diorio-Toth L, et al. Genomic surveillance of clinical *Pseudomonas aeruginosa* isolates reveals an additive effect of carbapenemase production on carbapenem resistance. *Microbiol Spectr.* 2022. doi:10.1128/spectrum.00766-22. (142 isolates, Islamabad/Rawalpindi 2016–2017: 65% carbapenem-resistant, 22% resistant to all beta-lactams; blaGES/VIM/NDM + oprD.)
5. Changing trends of antimicrobial resistance in clinical isolates yielded from lower respiratory tract specimens of ICU patients — a two-year study. *Pak Armed Forces Med J.* 2023;73(4):968–972. (P. aeruginosa imipenem resistance 33.3% to 46.9%, meropenem 27.3% to 43.6%, 2018–2020.)
6. RCSB Protein Data Bank. 7AU1: Structure of *P. aeruginosa* PBP3 in complex with a benzoxaborole (compound 12). Resolution 1.36 Å. https://www.rcsb.org/structure/7AU1 (accessed 1 December 2026).
7. RCSB Protein Data Bank. 3OCN: Crystal structure of penicillin-binding protein 3 from *Pseudomonas aeruginosa* in complex with ceftazidime. https://www.rcsb.org/structure/3OCN (accessed 1 December 2026).
8. ChEMBL. Target CHEMBL5225 (Penicillin-binding protein 3, *Pseudomonas aeruginosa*); molecules CHEMBL4634190 (IC50 2.5 µM, ΔTm +7.0 °C) and CHEMBL4872152 (IC50 5.0 µM), Bocillin-FL competition assay. European Bioinformatics Institute. https://www.ebi.ac.uk/chembl/ (queried 1 December 2026; CHEMBL5225 holds 13 bioactivity records.)
9. UniProtKB. G3XD46 — Peptidoglycan D,D-transpeptidase FtsI, *Pseudomonas aeruginosa* (strain ATCC 15692 / PAO1). https://www.uniprot.org/uniprotkb/G3XD46/entry (accessed 1 December 2026).
10. PubChem. Ceftazidime (CID 5481173). National Library of Medicine. https://pubchem.ncbi.nlm.nih.gov/ (queried 1 December 2026.)
11. Ibn Sina. *Al-Qanun fi al-Tibb* (Canon of Medicine). c. 1025. (Primary source; consulted through the Islamic-thought literature map, not in full Arabic text; see Limitations.)
12. Al-Shatibi. *Al-Muwafaqat fi Usul al-Shari'a.* 8th c. AH. (Maqasid al-shariah and maslaha; see the Islamic-thought literature map.)
13. The Qur'an. 5:32 (preservation of life); 4:135 (justice). (Primary source.)
14. Eberhardt J, Santos-Martins D, Tillack AF, Forli S. AutoDock Vina 1.2.0: new docking methods, expanded force field, and Python bindings. *J Chem Inf Model.* 2021. doi:10.1021/acs.jcim.1c00203.
15. Trott O, Olson AJ. AutoDock Vina: improving the speed and accuracy of docking with a new scoring function, efficient optimization and multithreading. *J Comput Chem.* 2010. doi:10.1002/jcc.21334.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-114-2026-12-01.json` (LeadForge pipeline, manual override: UniProtKB G3XD46, ChEMBL CHEMBL5225, Vina 1.2.7 on PDB 7AU1, centre −5.97/−0.02/17.38) and `hidden_files/dock-HP-114-3OCN-2026-12-01.json` (control re-dock on PDB 3OCN, centre 6.62/1.77/−15.29). The original automatic run's output file was overwritten by the manual run; the automatic run's wrong target (UniProt Q9I1K1, ChEMBL CHEMBL2074) is documented in §2.2 and its lead list is DISCARDED and must not be cited. Compound identities: ceftazidime (PubChem CID 5481173), CHEMBL4634190, CHEMBL4872152. No additional data were generated. All claims require independent verification.
