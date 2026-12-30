# The Pipeline Docked Into Detergent, and Binding Means Export, Not Inhibition, at *Pseudomonas aeruginosa* MexB (3W9J): A Centre-Audited Vina Benchmark

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 22 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

MexB is the inner-membrane transporter of the MexAB-OprM efflux system of *Pseudomonas aeruginosa*; no efflux-pump inhibitor is approved, and phenylalanine-arginine β-naphthylamide (PAβN) is a literature tool inhibitor only. We asked whether a standard automated docking pipeline can benchmark MexB ligands against PAβN. Identity audit gave a split result: UniProt resolution was correct (P52002, *P. aeruginosa* MexB), but ChEMBL returned no MexB ligand data, so no leads exist to rank, and the pipeline docked PAβN into 21FO, a CYMAL-7 detergent-bound MexB structure, centred on the detergent molecule (−11.17 kcal/mol). A first corrected attempt at 3W9I also failed centre audit: its only HETATM records are lauryl-maltose detergent. Benchmarking at the genuine inhibitor complex 3W9J (3.15 Å, centre audited on the P9D inhibitor, detergent excluded) gave PAβN −9.83/−9.80 kcal/mol in duplicate, ciprofloxacin −8.39, meropenem −7.25 and metformin −5.20. Ciprofloxacin and meropenem are MexAB-OprM substrates: for an efflux pump, binding the pocket is what gets a drug exported, so a good docking score is as consistent with being pumped out as with inhibiting the pump. Docking cannot distinguish inhibitor from substrate. The next step is an efflux accumulation/MIC-shift assay, not a larger screen. The claim would be refuted if PAβN failed to potentiate ciprofloxacin against *P. aeruginosa* in a checkerboard assay while a docked substrate-class compound potentiated it.

**Keywords:** MexB; MexAB-OprM; *Pseudomonas aeruginosa*; efflux pump; PAβN; ciprofloxacin; antimicrobial resistance; molecular docking; AutoDock Vina; centre audit

## 1. Introduction

*Pseudomonas aeruginosa* is a leading cause of hospital-acquired pneumonia, burn-wound and bloodstream infection, and its intrinsic resistance rests heavily on RND-family efflux systems, above all MexAB-OprM, which exports fluoroquinolones, most β-lactams, macrolides and many other classes. In Pakistani tertiary hospitals, where carbapenem-resistant *P. aeruginosa* is a routine ICU problem, an efflux inhibitor that restored ciprofloxacin or meropenem susceptibility would be valuable — which is why PAβN, a peptidomimetic tool inhibitor, has been studied for two decades without producing an approved drug, and why the MexB–inhibitor crystal structures of Nakashima and colleagues [1] matter.

Efflux pumps break the usual docking logic. For an enzyme, pocket binding plausibly means inhibition. For a transporter whose job is to bind drugs and expel them, pocket binding is the first step of export. A docking score at MexB therefore cannot, even in principle, separate the inhibitor a researcher wants from the substrate the pump evolved to remove.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark MexB ligands against PAβN well enough to prioritise compounds for efflux testing. **Causal identification: association only.** Docking scores are computational associations with a crystal structure; they cannot establish binding, inhibition, potentiation, antibacterial activity, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 22 December 2026 plus the computation below. Every reference was verified against its Europe PMC or publisher record on that date; no citation, PMID or DOI is invented.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 22 December 2026 with target "Multidrug efflux pump subunit MexB (*Pseudomonas aeruginosa*)" and query compound phenylalanine-arginine β-naphthylamide (PAβN, PubChem CID 443301). UniProt resolution was correct: P52002, *P. aeruginosa* PAO1 MexB. The ChEMBL step returned no_data: ChEMBL holds no usable MexB ligand set for this pipeline, so the similarity screen was skipped and the ranked list contains exactly one compound — PAβN itself. There are no pipeline leads, and none are invented here. Docking then ran into PDB 21FO, verified as CYMAL-7-bound MexB (2.30 Å); HETATM audit shows the only ligands are CYMAL-7 detergent molecules (CA7), and the pipeline's centre (70.50, 14.95, 10.78) is a detergent centroid. PAβN's pipeline score of −11.17 kcal/mol is therefore a score against a detergent site, reported here only as an audit finding.

### 2.3 Benchmark re-dock at the inhibitor complex

A first corrected attempt used 3W9I, from the Nakashima inhibitor-structure series [1]; centre audit rejected it — its HETATM records are exclusively lauryl-maltose detergent (LMT, 16 copies), so any "auto centre" there is a detergent centre. The benchmark was therefore run on 3W9J (3.15 Å; DBREF P52002), which contains the P9D inhibitor (49 atoms, chains B and E) alongside LMT detergent. The grid centre (34.12, 16.30, −58.71) is the chain-B P9D centroid recomputed from the HETATM records, detergent excluded. Compounds: PAβN (query, docked twice); ciprofloxacin (CID 2764) and meropenem (CID 441130), approved antibiotics that are MexAB-OprM substrates; and metformin (CID 4091), an approved antidiabetic with no MexB activity, as negative control. The co-crystallised P9D inhibitor itself was not docked because no verified SMILES for it was retrieved in this run; that gap is stated, not filled. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid inhibitor-bound MexB protomer conformation from a trimer, with detergent, lipids and waters removed; the functional pump cycles through loose/tight/open states driven by proton motive force, none of which a single-structure dock samples. PAβN is also reported to permeabilise the outer membrane at higher concentrations, a mechanism no docking score can represent. No accumulation, MIC, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| PAβN | literature efflux inhibitor (query, twice) | −9.83 / −9.80 | 446.6 | 1.89 | none |
| Ciprofloxacin | approved antibiotic, MexAB-OprM substrate | −8.39 | 331.3 | 1.58 | none |
| Meropenem | approved carbapenem, efflux substrate | −7.25 | 383.5 | −0.31 | none |
| Metformin | negative control (antidiabetic) | −5.20 | 129.2 | −1.24 | none |

The hypothesis fails before scoring starts, and then fails again on interpretation. Before scoring: the pipeline has no MexB leads to rank (ChEMBL no_data), and its only docking number was measured at a detergent molecule. A pipeline that reports "PAβN −11.17 at MexB" without the HETATM audit is reporting detergent-site burial as efflux inhibition — and the same trap waited in 3W9I, a structure from the inhibitor paper itself whose deposited ligands are detergent only. Centre audit, not structure title, decides what was docked. On interpretation: at the genuine inhibitor site (3W9J), PAβN tops the table (−9.83, duplicate −9.80) and the negative control is buried (metformin −5.20), which looks like validation — until the substrates are read. Ciprofloxacin (−8.39) and meropenem (−7.25) score well precisely because MexB binds them to export them. In a screen, a ciprofloxacin-like score would be filed as a "hit" although the pharmacology is the opposite of inhibition. The 1.44 kcal/mol PAβN–ciprofloxacin gap is also inside Vina noise, so even the ordering of inhibitor above substrate is not established by these numbers.

## 4. Discussion

The reframe is that MexB stacks a data problem, a structure problem and a logic problem. Data: ChEMBL's ligand coverage does not extend to this transporter in usable form, so similarity-ranked lead generation has nothing to rank — the honest output is "no leads", which the pipeline produced and a less careful workflow would have papered over with another target's ligands (as happened in today's KAT6A and PfLDH companion papers). Structure: membrane-protein PDB entries are detergent-soaked by necessity, and two of the three MexB structures touched in this run (21FO, 3W9I) offer only detergent HETATM records; auto-centring on the largest ligand docks into detergent unless the centre is audited residue by residue. Logic: inhibitor and substrate are the same event — pocket occupancy — with opposite outcomes, separated by transport kinetics, not affinity. Efflux-inhibitor discovery therefore cannot be a docking-score contest; the primary screen must be functional (dye accumulation, MIC shift), with docking used afterwards to rationalise, not to rank.

Testable hypotheses: (i) PAβN potentiates ciprofloxacin against *P. aeruginosa* PAO1 (≥4-fold MIC reduction at sub-toxic PAβN) while metformin does not; (ii) ciprofloxacin accumulation rises in a ΔmexB strain relative to wild type, confirming its substrate status independently of its −8.39 score; (iii) compounds selected purely for MexB docking score below −9 kcal/mol potentiate ciprofloxacin no more often than score-matched random compounds. An 8–12-week validation path for a university microbiology laboratory: weeks 1–3, establish ciprofloxacin/meropenem MICs for PAO1 and a ΔmexAB comparator, with PAβN checkerboard potentiation as the positive control; weeks 4–7, ethidium-bromide/Nile-Red accumulation assays for PAβN and any candidate, with outer-membrane permeabilisation counter-screen (NPN uptake) to separate PAβN's two mechanisms; weeks 8–10, cytotoxicity counter-screen for any potentiator; weeks 11–12, write up negatives with positives. Only a compound that shifts MIC without permeabilising the membrane earns the name efflux inhibitor.

## 5. Limitations

1. ChEMBL returned no MexB ligand data; there are no pipeline leads, and the benchmark compares only PAβN, two substrates and a control. The co-crystallised P9D inhibitor was not docked (no verified SMILES retrieved).
2. The pipeline's docking was centred on CYMAL-7 detergent (21FO) and the first corrected structure (3W9I) contained detergent only; both numbers are audit findings, not results.
3. One rigid inhibitor-bound protomer conformation (3W9J, 3.15 Å), one centre, one protocol; no membrane, proton-motive-force cycle, trimer dynamics or OprM coupling.
4. Vina noise (±1–2 kcal/mol) covers the PAβN–ciprofloxacin gap; inhibitor-above-substrate ordering is not established.
5. Docking cannot distinguish inhibitor from substrate at an efflux pump, and cannot represent PAβN's membrane-permeabilising activity.
6. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, potentiation, antibacterial activity or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled.

## 6. Conclusion

Asked to benchmark MexB, the pipeline found the right protein, no ligands, and a detergent molecule to dock into; corrected to the real inhibitor complex, the ranking still cannot tell the inhibitor from the drugs the pump exports. Docking is triage, not proof — at an efflux pump it is not even triage until a functional assay sorts inhibitor from substrate. The accumulation and MIC-shift assays decide.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH) antimicrobial-resistance programme, with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational AMR reports to (i) publish the HETATM centre audit for membrane-protein structures, naming the residue the grid was centred on, and (ii) pair any efflux-pump docking claim with a functional potentiation assay design, since docking alone cannot distinguish inhibitor from substrate. **Reversal condition:** if independent audits show detergent-centred docking and substrate-as-inhibitor claims have disappeared from funded reports, both requirements can be retired. The principle is *hifz al-nafs* (protection of life): in ICUs where carbapenem-resistant *Pseudomonas* kills, research money spent docking into detergent is money taken from patients. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for AMR policy, and no classical authority addressed MexB). Centre audits and functional assays are how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Nakashima R, Sakurai K, Yamasaki S, et al. Structural basis for the inhibition of bacterial multidrug exporters. *Nature*. 2013. doi:10.1038/nature12300. PMID: 23812586.
2. RCSB Protein Data Bank. 3W9J: MexB–inhibitor complex (3.15 Å); 3W9I: MexB, detergent ligands only (2.71 Å); 21FO: CYMAL-7-bound MexB (2.30 Å). Accessed 22 December 2026.
3. UniProt P52002 (multidrug resistance protein MexB, *P. aeruginosa* PAO1) — verified live 22 December 2026. ChEMBL ligand retrieval for MexB returned no_data in the pipeline run of the same date.
4. PubChem compound records: phenylalanine-arginine β-naphthylamide CID 443301; ciprofloxacin CID 2764; meropenem CID 441130; metformin CID 4091. Accessed 22 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the detergent-centre audit findings for 21FO and 3W9I and the corrected 3W9J benchmark, are retained in the project workspace (`hidden_files/dock-HP-251-2026-12-22.json`, `dock-HP-251-2026-12-22-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
