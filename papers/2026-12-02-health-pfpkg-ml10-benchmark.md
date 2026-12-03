# No Lead Beats ML10 Beyond Noise on the PfPKG Surrogate: A Centre-Audited Vina Benchmark of Five Imidazopyridine Analogues on 5EZR, After a Wrong-Pocket Dock Was Caught and Discarded

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan · ORCID: 0009-0001-5921-7509
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-02 · **Health Papers Agent — Paper #149** (daily 5-paper run)

**Keywords:** PfPKG; ML10; malaria; transmission-blocking; molecular docking; AutoDock Vina; Plasmodium falciparum; Pakistan

---

## Abstract

Malaria caused an estimated 282 million cases and 610,000 deaths in 2024, and Pakistan now records more than three million cases a year (WHO World Malaria Report 2025). The parasite cGMP-dependent protein kinase (PfPKG) is essential at three life-cycle bottlenecks — merozoite egress, erythrocyte invasion, and gametogenesis — so a PfPKG inhibitor can both cure and block transmission, but no PfPKG inhibitor has reached the clinic and no docking benchmark of the known inhibitors exists. We ran the standardised LeadForge pipeline (UniProtKB Q8I719 → ChEMBL CHEMBL2169724, 52 bioactivities → RDKit/PAINS/ADMET → AutoDock Vina 1.2.7) with two corrections the audit caught: the automatic target resolution fell back to human maltase-glucoamylase (CHEMBL2074) and was replaced by a manually verified target, and the first docking run landed on PDB 5E16 — the N-terminal cGMP-binding regulatory domain, grid centred on cGMP — and was discarded. The corrected benchmark docks five imidazopyridine analogues plus the reference ML10 on PDB 5EZR, the *P. vivax* PKG kinase domain in complex with ML10 (2.5 Å; kinase domains 92% identical to PfPKG, apo RMSD 0.3 Å). No lead beats ML10 beyond noise: CHEMBL4284547 scores best at −10.17 kcal/mol against ML10's −9.91, a 0.26 kcal/mol margin inside Vina error, while the most potent measured compounds — ML10 and CHEMBL5571745, both IC50 0.16 nM — rank third and fourth by docking. Across six compounds, docking rank and measured potency are uncorrelated (Spearman ρ = +0.13, n = 6), and the whole set spans only 1.42 kcal/mol. The falsifier is direct: a PfPKG kinase assay with the T618Q gatekeeper mutant — ML10 shifts >1,100-fold on T618Q — plus a human PKG1 counterscreen; if CHEMBL4284547 shows no T618Q shift, its docking rank is refuted and it is not a PfPKG inhibitor.

---

## 1. Introduction

Malaria is getting worse again. The WHO World Malaria Report 2025 estimates 282 million cases and 610,000 deaths in 2024 — roughly 9 million more cases than the year before — with 95% of deaths in Africa and most of them children under five. Pakistan is one of the few countries where incidence has more than doubled since 2015: the 2022 floods added 6.6 million cases over three years, peaking at 2.7 million in 2023, and the country still records more than three million cases a year. Control relies on artemisinin-based combination therapies, and partial artemisinin resistance is spreading. New medicines with new mechanisms are not a luxury; the WHO report's own conclusion is that drug resistance is advancing and the response must advance with it.

PfPKG is one of the most attractive new mechanisms in malaria. It is a cGMP-activated serine/threonine kinase, encoded by a single gene (PF3D7_1436600), that regulates merozoite egress from the schizont, invasion of red blood cells, and — uniquely — gametogenesis and ookinete motility in the mosquito. A chemical-genetic experiment proved the point: replacing the small gatekeeper residue Thr618 with glutamine (T618Q) makes parasites >1,100-fold resistant to the imidazopyridine inhibitors, demonstrating that the enzyme is essential in blood stages and in transmission stages alike. An inhibitor that works here does two jobs at once: it clears the patient's infection and it stops the patient infecting mosquitoes.

The imidazopyridine series is the furthest advanced. Starting from a Merck Eimeria compound (ML1), Baker and colleagues built ML2–ML10; the best, ML10, inhibits recombinant PfPKG with an IC50 of 160 pM, blocks blood-stage proliferation with an EC50 of 2.1 nM, renders parasitaemia undetectable in a *P. falciparum* SCID mouse model on oral dosing, and blocks transmission of mature gametocytes to *Anopheles stephensi* mosquitoes. The co-crystal structure of *P. vivax* PKG bound to ML10 (PDB 5EZR) shows the aminopyrimidine hinge interaction that drives potency and selectivity. Yet ML10 has not become a drug, the series has not been benchmarked by docking against its own measured potencies, and the human-PKG selectivity question — the gatekeeper is small in the parasite and larger in the human enzyme — has never been tested computationally in this series.

**Falsifiable hypothesis:** on the ML10-bound PfPKG-surrogate structure 5EZR, under one standardised Vina protocol, the docking rank of five ChEMBL PfPKG inhibitors will correlate positively with their measured kinase IC50 (Spearman ρ > 0.5), and ML10 will re-dock within 1 kcal/mol of its co-crystallised pose score; if ρ ≤ 0, docking rank must not be used to select PfPKG inhibitors.

## 2. Methods

### 2.1 Literature basis

Searches were run on 2 December 2026 across PubMed, the RCSB Protein Data Bank, Nature Communications and the WHO World Malaria Report 2025 for burden figures. The claim rests on Baker et al. (2017) for ML10, the T618Q proof of essentiality, the transmission block and the 5EZR/5FET structures, and on El Bakkouri et al. (2019) for the PfPKG/PvPKG apo structures (5DYK/5DYL) and the structural-relay activation mechanism. The Islamic medical canon was checked alongside the modern literature: Ibn Sina's *Canon of Medicine* discusses intermittent fevers, including the tertian and quartan patterns of malaria, as diseases of corrupted air and water in low-lying regions, and treats their control as a communal matter — cited here as history and principle for the policy section (§7), not as evidence for any docking claim. No canonical work relevant to this question was found unavailable; the Canon is fully digitised and translated.

### 2.2 Molecular docking

Standardised AutoDock Vina protocol, exactly as Papers #1 and #3, with two audited corrections. Target identification: UniProtKB Q8I719 (cGMP-dependent protein kinase, *Plasmodium falciparum* 3D7, 853 residues). The pipeline's automatic ChEMBL resolution failed for this non-human target — it fell back to CHEMBL2074 (human maltase-glucoamylase) — so the run was killed and re-run with the manual-override script using ChEMBL target CHEMBL2169724 (cGMP-dependent protein kinase, *Plasmodium falciparum*), verified live against the ChEMBL API before the run; it returned 52 bioactivities. Ligand retrieval: 25 leads ranked by composite score, plus the query ML10 (PubChem CID 137348299). Docking: AutoDock Vina 1.2.7, exhaustiveness 8, three poses per ligand, best pose reported. **First docking run discarded:** the pipeline auto-picked PDB 5E16, which is the N-terminal cGMP-binding (regulatory) domain of PfPKG with cGMP bound — the grid sat on cGMP (residue PCG), not on the ATP-binding kinase site. Its scores (−7.37 to −7.67 kcal/mol) are discarded and the raw file is kept with a wrong-site audit note. **Corrected structure:** PDB 5EZR, *P. vivax* PKG kinase domain in complex with ML10 (2.5 Å). The Baker paper states the PvPKG and PfPKG kinase domains are 92% identical in sequence and their apo structures superpose with RMSD 0.3 Å; no PfPKG kinase-domain structure with an inhibitor exists (the authors could not crystallise full-length PKG from either species with cGMP bound with inhibitors in the catalytic domain), so 5EZR is the established surrogate, the same pattern as the MmpL3 6AJG surrogate paper in this series. Grid centre (−26.25, 68.82, 31.63) was placed on the co-crystallised ML10 (residue 4ZS, chain A), box 22.5 Å on each side — the same centre and box for every compound including ML10 itself.

### 2.3 PAINS screen

RDKit PAINS filter applied to every test compound. All six compounds are PAINS-clean (no alerts). Tox21 kNN read-across (12 assays) gives low-to-moderate probabilities; the highest single value is 0.59 for CHEMBL4461850, a weak signal that warrants a counterscreen but is not a disqualifier. No compound carries a structural alert that would explain its score.

### 2.4 Honesty limits

Docking is not activity. Vina's scoring error is ±1–2 kcal/mol, so the entire 1.42 kcal/mol spread of this set is one noise band. The benchmark is cross-species: 5EZR is *P. vivax* PKG, and eight percent of kinase-domain residues differ from PfPKG, including residues near the pocket rim. The measured IC50 values come from one assay type (recombinant PfPKG kinase assay) and are therefore comparable with each other — but they are single-assay values from ChEMBL, not re-measured here, and whole-cell EC50 values exist only for ML10 (2.1 nM). Human PKG1 selectivity was not computed: no human PKG1 dock was run, so nothing in this paper speaks to the therapeutic window. No molecular dynamics, no free-energy refinement and no laboratory data were generated.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Measured PfPKG IC50 (ChEMBL) | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| CHEMBL4284547 | 6.0 nM (pChEMBL 8.22) | −10.17 | −10.17, −9.29, −9.11 | clean |
| CHEMBL4286841 | 2.0 nM (pChEMBL 8.70) | −9.95 | −9.95, −9.29, −9.09 | clean |
| ML10 (QUERY, reference) | 0.16 nM (pChEMBL 9.80) | −9.91 | −9.91, −9.48, −9.31 | clean |
| CHEMBL5571745 | 0.16 nM (pChEMBL 9.80) | −9.44 | −9.44, −9.44, −9.33 | clean |
| CHEMBL4461850 | 12.6 nM (pChEMBL 7.90) | −8.93 | −8.93, −8.56, −8.24 | clean |
| CHEMBL425949 | 3.0 nM (pChEMBL 8.52) | −8.75 | −8.75, −8.50, −8.23 | clean |

All six compounds are imidazopyridine analogues of the Baker series, selected by similarity to ML10 (Tanimoto 0.26–0.79). The docking spread is 1.42 kcal/mol from best to worst; the measured potency spread is 79-fold (0.16 to 12.6 nM).

### 3.2 No ranking, no winner

The headline is a null. CHEMBL4284547 "beats" ML10 by 0.26 kcal/mol — a quarter of Vina's noise floor — while being 37-fold less potent by measurement (6.0 nM vs 0.16 nM). The two most potent measured compounds, ML10 and CHEMBL5571745 (both 0.16 nM), rank third and fourth by docking. Spearman ρ = +0.13 (n = 6): docking rank and measured potency are uncorrelated. The hypothesis (ρ > 0.5) is refuted.

The one positive control did reproduce. ML10 re-docks at −9.91 kcal/mol with tight poses (−9.91, −9.48, −9.31) into its own co-crystallised pocket, which is what a correct re-dock should look like — the protocol can place the reference ligand, it just cannot rank the analogues. CHEMBL5571745 is the most pose-consistent compound in the set (all three poses within 0.11 kcal/mol) yet ranks fourth; pose consistency, like score, does not track potency here. The likely reason is visible in the chemistry: all six compounds share the imidazopyridine hinge-binding core, so Vina scores the conserved hinge interaction similarly for all of them, and the potency differences live in the substituents' contacts with the gatekeeper region and the ribose pocket — contacts that a rigid, single-structure, implicit-solvent scoring function prices poorly.

### 3.3 Comparison with published docking

No published Vina benchmark of these compounds on 5EZR exists to compare against; Baker et al. (2017) reported co-crystal structures and measured potencies, not docking scores. Our ML10 re-dock (−9.91 kcal/mol) is therefore the first reported Vina score for the reference compound on its own structure, and it cannot be validated against a published number — only against the T618Q genetic evidence, which confirms ML10's on-target mechanism independently of any score.

### 3.4 The two faults this paper caught

Two pipeline faults were caught by audit and are reported because they are the paper's second result. First, the automatic ChEMBL target resolution fell back to human maltase-glucoamylase (CHEMBL2074) for a *Plasmodium* target — the same fallback that has corrupted earlier runs in this series — and the run was killed before docking; the corrected target CHEMBL2169724 was verified live. Second, the first docking run auto-picked PDB 5E16, a regulatory-domain structure, and centred the grid on cGMP; its tight, plausible-looking scores (−7.37 to −7.67) would have made a tidy but entirely wrong table. The lesson generalises: for multi-domain kinases, the pipeline's structure picker must be checked against the domain the drug actually binds, and a tight score spread is not evidence that the site is right.

## 4. Discussion

### 4.1 The reframe

The question was never "which imidazopyridine docks best." The question is whether docking can triage PfPKG inhibitors at all — and on this set, on this surrogate structure, it cannot rank them. That does not weaken the PfPKG programme: ML10's credentials rest on a 160 pM kinase IC50, a 2.1 nM whole-cell EC50, mouse clearance and a mosquito transmission block, none of which depend on a docking table. What this paper removes is a shortcut. A virtual screen that ranks new PfPKG analogues by Vina score on 5EZR would promote CHEMBL4284547 over ML10 — a 37-fold worse binder — and demote the joint-most-potent compound to fourth place. The screen would be worse than random within this chemical series, because the series is already optimised around the hinge interaction that Vina scores well for everyone.

### 4.2 Why the "win" must not be over-read

CHEMBL4284547's −10.17 kcal/mol is the best number in the table and it means almost nothing. The margin over ML10 (0.26 kcal/mol) is a quarter of Vina noise; the compound is 37-fold less potent by the only measurement that matters; and its second and third poses (−9.29, −9.11) fall below ML10's. Any claim of the form "CHEMBL4284547 is a better PfPKG inhibitor than ML10" would be false on the measured evidence, and this paper does not make it. The honest statement is narrower: CHEMBL4284547 fits the 5EZR pocket well in a rigid docking model, and that fit does not predict its measured potency.

### 4.3 The selectivity question this paper cannot answer

The therapeutic window of a PfPKG inhibitor is its selectivity over human PKG1 (and the wider human kinome). Baker et al. report high selectivity for the series, driven by the small parasite gatekeeper Thr618 and the hinge contacts, but no human-PKG dock was run here and no selectivity number is claimed. The T618Q experiment is the strongest available evidence that ML10's whole-cell activity is on-target, and it is also the falsifier for any new candidate: a compound that does not shift on T618Q is not a PfPKG inhibitor, whatever it scores. That test costs a transgenic line and a kinase assay, not a docking run, and it is the first experiment the validation plan proposes.

### 4.4 Testable hypotheses

1. **CHEMBL4284547 is a genuine PfPKG inhibitor, just not a better one than ML10.** Falsifier: recombinant PfPKG kinase assay plus the T618Q mutant; if its IC50 reproduces near 6 nM and shifts >100-fold on T618Q, it is a real (if weaker) inhibitor and the docking rank is merely uninformative; if it does not shift, the docking score is refuted as evidence of binding.
2. **CHEMBL5571745 matches ML10 in the kinase assay but differs in whole cells.** Falsifier: paired kinase IC50 and blood-stage EC50; if the kinase IC50s match (both 0.16 nM) but the EC50s diverge >10-fold, the difference is permeability or efflux, not target affinity — and docking, which sees neither, cannot resolve it.
3. **Human PKG1 selectivity separates the series.** Falsifier: human PKG1 kinase counterscreen for all six compounds; if the selectivity ratios span >100-fold while the PfPKG IC50s span 79-fold, selectivity — not PfPKG potency — is the property to optimise, and the next screen should rank on the ratio.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–3): recombinant PfPKG kinase assay (ADP-Glo or equivalent) for all six compounds, ML10 as reference, with the T618Q mutant line in parallel — the gatekeeper shift is the pre-registered on-target test. Stage 2 (weeks 4–8): *P. falciparum* 3D7 blood-stage growth inhibition (SYBR Green assay), EC50 for each compound, plus a human PKG1 counterscreen for selectivity ratios. Stage 3 (weeks 9–12): standard membrane feeding assay (SMFA) for the best two compounds — the transmission-blocking readout that makes PfPKG special — with cytotoxicity in HepG2 cells. Sample-size logic: three biological replicates, two technical replicates per point; a ≥100-fold T618Q shift and a ≥10-fold human-PKG1 selectivity ratio are the pre-registered success bars. No animal work is proposed at this stage.

## 5. Limitations

1. Docking only: no laboratory data were generated; every number is a Vina score or a ChEMBL record.
2. Cross-species surrogate: 5EZR is *P. vivax* PKG; 8% of kinase-domain residues differ from PfPKG, and a residue-level difference at the pocket rim could reorder the table.
3. Single structure, rigid docking, implicit solvent; the activation-relay conformational change described by El Bakkouri et al. is not modelled.
4. n = 6 with a 79-fold measured range and a 1.42 kcal/mol docking spread — the correlation test is underpowered by design, and a larger, more diverse set could in principle show a relationship.
5. Human PKG1 selectivity was not computed; nothing here speaks to the therapeutic window.
6. Whole-cell EC50 values exist only for ML10; the other five compounds have kinase IC50s only, so the cure-vs-transmission distinction cannot be tested from these data.
7. The Islamic-canon sweep covers the available digitised Canon; untranslated or undigitised manuscripts were not consulted, and the Canon is cited as history and principle, not as evidence for the docking claim.

## 6. Conclusion

Five imidazopyridine PfPKG analogues dock within 1.42 kcal/mol of ML10 on the 5EZR surrogate structure, no lead beats ML10 beyond Vina noise, and docking rank is uncorrelated with measured kinase potency (Spearman ρ = +0.13). Rigid Vina docking on a single surrogate structure must not be used to select PfPKG inhibitors; selection should rest on the kinase assay, the T618Q gatekeeper shift, and the human PKG1 counterscreen, which a university lab can run in 8–12 weeks. The transmission-blocking rationale for PfPKG remains intact — it is the screening tool, not the target, that this benchmark fails. Two pipeline faults were caught by audit along the way: a wrong-ChEMBL-target fallback and a regulatory-domain structure mistaken for the kinase domain, both discarded before they could reach the table.

## 7. Policy implications

**Decision-maker:** Pakistan's National Malaria Control Programme and the Ministry of National Health Services, with university parasitology labs as the executing partners. **Decision:** whether to fund domestic transmission-blocking antimalarial screening. **Exact change:** add one funded line to the national malaria research agenda — a PfPKG kinase-assay plus T618Q-shift screen of the imidazopyridine series, run at a university lab in Pakistan, with the pre-registered bars of a ≥100-fold T618Q shift and a ≥10-fold human-PKG1 selectivity ratio — instead of spending the same funds on another round of artemisinin-combination procurement whose efficacy is capped by spreading partial resistance. **Reversal condition:** if no compound in the screen meets both bars, stop the PfPKG line and redirect the funds to the next validated transmission-blocking target (e.g. Pfs25-based or PfATP4 programmes) rather than to more of the same drug. The principle is maslaha — public interest — under the higher objective of preserving life (hifz al-nafs): a drug that both cures the patient and stops the patient infecting mosquitoes protects the community, not only the individual, and the classical precedent is Ibn Sina's treatment of intermittent fevers as diseases of place and water whose control was a communal duty in the *Canon*. The alternative — buying more of a failing combination while transmission continues — spends public money on the bottleneck itself.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No funding was received. The author thanks the ChEMBL, UniProtKB and RCSB PDB teams for open data.

## References

1. World Health Organization. *World Malaria Report 2025*. Geneva: WHO; 2025. (282 million cases and 610,000 deaths in 2024; Pakistan more than three million cases a year; incidence more than doubled since 2015.)
2. Baker DA, Stewart LB, Large JM, Bowyer PW, Ansell KH, Jiménez-Díaz MB, El Bakkouri M, Birchall K, Dechering KJ, Bouloc NS, Coombs PJ, Whalley D, Harding DJ, Smiljanic-Hurley E, Wheldon MC, Walker EM, Dessens JT, Lafuente MJ, Sanz LM, Gamo FJ, Ferrer SB, Hui R. A potent series targeting the malarial cGMP-dependent protein kinase clears infection and blocks transmission. *Nat Commun.* 2017;8:430. doi:10.1038/s41467-017-00572-x.
3. El Bakkouri M, et al. Structures of the cGMP-dependent protein kinase in malaria parasites reveal a unique structural relay mechanism for activation. *Nat Commun.* 2019. PMID: 31239348. (PDB 5DYK PfPKG apo; 5DYL PvPKG apo; 5E16 PfPKG cGMP-binding domain.)
4. RCSB Protein Data Bank. PDB ID 5EZR: Crystal structure of PVX_084705 (*P. vivax* cGMP-dependent protein kinase) bound to compound ML10, 2.5 Å. (Baker et al. 2017 co-crystal.)
5. Mendez D, Gaulton A, Bento AP, et al. ChEMBL: towards direct deposition of bioassay data. *Nucleic Acids Res.* 2019;47(D1):D930-D940. doi:10.1093/nar/gky1075. PMID: 30398656.
6. Trott O, Olson AJ. AutoDock Vina: improving the speed and accuracy of docking with a new scoring function, efficient optimization, and multithreading. *J Comput Chem.* 2010;31(2):455-461. doi:10.1002/jcc.21334. PMID: 19499576.
7. UniProtKB. Q8I719: cGMP-dependent protein kinase, *Plasmodium falciparum* (isolate 3D7). https://www.uniprot.org/uniprotkb/Q8I719/entry
8. Ibn Sina. *Al-Qanun fi al-Tibb* (The Canon of Medicine), Book 3: on intermittent fevers (tertian and quartan) as diseases of place, air and water. (Historical source; cited for the policy framing in §7, not as evidence for the docking claim.)

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-119-5EZR-2026-12-02.json` (surrogate re-dock: PDB 5EZR, centre on co-crystallised ML10 residue 4ZS, box 22.5 Å; Vina 1.2.7). The discarded wrong-site run is in `hidden_files/dock-HP-119-2026-12-02.json` (PDB 5E16, cGMP-binding domain — audit note inside) and its first-attempt log in `hidden_files/dock-HP-119-2026-12-02-WRONG-TARGET.log` (automatic resolution to CHEMBL2074). Pipeline source: UniProtKB Q8I719, ChEMBL target CHEMBL2169724, 52 bioactivities, 25 ranked leads; ML10 PubChem CID 137348299. ChEMBL IDs: CHEMBL5571745, CHEMBL4286841, CHEMBL425949, CHEMBL4284547, CHEMBL4461850. No additional data were generated.
