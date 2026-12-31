# Sub-Nanomolar Leads Out-Score Rivastigmine by Over 2 kcal/mol at Butyrylcholinesterase, and the First Structure Would Not Parse: A Benchmark on 1P0M

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 31 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Butyrylcholinesterase (BChE) hydrolyses choline esters in plasma and brain, is inhibited by rivastigmine in Alzheimer disease, and is a scavenger target in organophosphate exposure. We asked whether a standard automated docking pipeline can benchmark BChE ligands against rivastigmine. Identity audit passed: UniProt P06276 (human cholinesterase, 602 residues), ChEMBL target CHEMBL1914 (cholinesterase, Homo sapiens), 56 bioactivities retrieved. A first benchmark structure, 6EYF, failed receptor preparation for every compound and was discarded openly; docking used PDB 1P0M, the 2.38 Å human BChE-choline complex, centred on the co-crystallised choline. Four pipeline leads docked at -9.15 to -10.16 kcal/mol; rivastigmine scored -7.04 and metformin -5.08 as negative control. Every lead therefore out-scores rivastigmine by 2.11-3.12 kcal/mol, beyond Vina's ±1-2 kcal/mol noise, consistent with their recorded sub-nanomolar potencies (0.08-0.26 nM). That agreement is still not a drug claim: rivastigmine works by carbamylating the catalytic serine, a covalent step rigid docking cannot price, and BChE inhibition alone does not establish benefit in Alzheimer disease or protection from organophosphates. The claim would be refuted if a single-format human BChE assay failed to separate the leads from rivastigmine, or if time-dependent inhibition measurements reversed the order.

**Keywords:** butyrylcholinesterase; BCHE; rivastigmine; Alzheimer disease; organophosphate; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

Butyrylcholinesterase is a plasma and tissue esterase that hydrolyses butyrylcholine and many ester drugs, contributes to cholinergic signalling in brain, and binds organophosphate nerve agents and insecticides, which is why it is studied both as an Alzheimer target and as a bioscavenger [1,2]. Rivastigmine, used in Alzheimer disease, pseudo-irreversibly inhibits both acetylcholinesterase and BChE by carbamylating the active-site serine [2]. That covalent mechanism is exactly what rigid docking cannot see: a docking score prices non-covalent fit, while rivastigmine's duration of action comes from the carbamylated enzyme's slow recovery. A benchmark against rivastigmine therefore tests two things at once, whether leads fit the gorge, and whether the reader remembers what the score omits. In Pakistan, where organophosphate pesticide exposure is a recurring clinical problem, the distinction between inhibiting BChE and protecting a patient from poisoning is not academic.

**Hypothesis (falsifiable).** A standard automated docking pipeline can benchmark BChE ligands against rivastigmine well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one choline-bound conformation; they cannot establish enzyme inhibition, carbamylation, cognitive benefit, organophosphate protection or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 31 December 2026 plus the computation below. Every reference was verified against its PubMed, DOI or RCSB record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing cholinesterases; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The pipeline was run on 31 December 2026 with target "Butyrylcholinesterase (BCHE)" and query compound rivastigmine. Identity audit passed. UniProt resolved to P06276, human cholinesterase. ChEMBL target CHEMBL1914 was verified as cholinesterase, Homo sapiens. Fifty-six bioactivities were retrieved, giving 26 ranked leads. The top four non-query leads were CHEMBL4089082 (similarity to rivastigmine 0.211, recorded Ki 0.131 nM), CHEMBL5195228 (0.200, recorded IC50 0.08 nM), CHEMBL5201951 (0.194, recorded IC50 0.26 nM) and CHEMBL5181960 (0.200, recorded IC50 0.13 nM). Similarities near 0.2 mean these are not rivastigmine analogues; they are structurally distinct potent ligands the similarity screen barely connects to the query. Recorded values are ChEMBL assay records, not measurements made here.

### 2.3 Benchmark re-dock with controls, and a discarded structure

A first structure, 6EYF (human BChE co-crystallised with a rivastigmine analogue), failed receptor preparation with a PDB parse error for every compound; no scores from 6EYF are reported, and the failure is recorded here rather than silently swapped. Benchmark docking used 1P0M, human BChE in complex with choline at 2.38 Å [1]. HETATM audit: choline (CHT, chain A, 7 atoms) marks the catalytic gorge; glycans (NAG, FUC), glycerol, MES buffer and sulfate were excluded from centre selection. The grid centre (133.31, 116.85, 40.47) is the chain-A CHT centroid. Compounds: the four pipeline leads above; rivastigmine (PubChem CID 77991) as reference drug; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported, identical for every compound. RDKit PAINS (A/B/C) screening found no alerts in any docked compound.

### 2.4 Honesty limits

Vina scores carry roughly ±1-2 kcal/mol noise. The receptor is one rigid choline-bound conformation; carbamylation chemistry, gorge dynamics, AChE selectivity, blood-brain barrier penetration and organophosphate scavenging stoichiometry are all unmodelled. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL4089082 | pipeline lead, similarity 0.211, recorded Ki 0.131 nM | -10.16 | 351.5 | 4.42 | none |
| CHEMBL5195228 | pipeline lead, similarity 0.200, recorded IC50 0.08 nM | -9.52 | 433.5 | 4.85 | none |
| CHEMBL5181960 | pipeline lead, similarity 0.200, recorded IC50 0.13 nM | -9.22 | 494.4 | 5.47 | none |
| CHEMBL5201951 | pipeline lead, similarity 0.194, recorded IC50 0.26 nM | -9.15 | 405.5 | 4.30 | none |
| Rivastigmine | reference drug | -7.04 | 250.3 | 2.76 | none |
| Metformin | negative control | -5.08 | 129.2 | -1.24 | none |

Three readings are honest and one is not. First, this is the rare benchmark where docking and recorded potency agree in direction: sub-nanomolar leads dock at -9.15 to -10.16, the smaller covalent drug at -7.04, and the negative control at -5.08, with every lead margin over rivastigmine (2.11-3.12 kcal/mol) beyond the usual noise band. Second, size explains part of that margin: the leads are 351-494 Da and lipophilic (logP 4.30-5.47) against rivastigmine at 250.3 Da, and Vina rewards buried hydrophobic surface. Third, the comparison is mechanistically unfair to rivastigmine, whose carbamylation step and slow enzyme recovery are invisible here [2]. The dishonest reading would be "CHEMBL4089082 is a better Alzheimer drug than rivastigmine." The honest claim template is: "Four sub-nanomolar BChE ligands out-dock rivastigmine at 1P0M by more than noise, as their recorded potencies predict; covalent kinetics, selectivity and brain exposure remain untested."

## 4. Discussion

The reframe is that a benchmark can be right about fit and still wrong about therapy. BChE inhibition is a means, not an outcome: in Alzheimer disease the question is cholinergic benefit against peripheral side effects, and in organophosphate exposure the question is stoichiometric scavenging or reactivation, neither of which a gorge docking score addresses [1,2]. The discarded 6EYF structure carries its own lesson: an automated pipeline that silently substitutes structures after parse failures would have reported this same table with no trace of the failure, and a reader could not tell which structure the numbers came from. Two correctable choices follow. First, benchmark reports should name every structure attempted, including failures. Second, covalent reference drugs should be flagged in the abstract, because their scores systematically understate their pharmacology.

Testable hypotheses: (i) in a single-format human BChE assay, the leads separate from rivastigmine in the docked direction; (ii) in time-dependent inhibition measurements, rivastigmine's apparent potency grows with pre-incubation while the leads' does not, narrowing or reversing the gap; (iii) against AChE, the leads' selectivity is worse than their BChE scores suggest. An 8-12-week validation path for a university biochemistry laboratory: weeks 1-3, establish a BChE activity assay with rivastigmine control; weeks 4-7, dose-response and pre-incubation time courses for the leads; weeks 8-10, AChE counter-screen; weeks 11-12, write up with the covalent limit stated. Only a compound separating from rivastigmine in the same assay, with acceptable selectivity, earns further work.

## 5. Limitations

1. One choline-bound BChE conformation (1P0M, 2.38 Å); the rivastigmine-analogue structure 6EYF failed receptor preparation and contributed no scores.
2. Lead margins over rivastigmine (2.11-3.12 kcal/mol) exceed Vina noise but partly reflect larger, more lipophilic ligands.
3. Rivastigmine's carbamylation kinetics are not modelled; its score understates its pharmacology.
4. Recorded Ki/IC50 values (0.08-0.26 nM) come from source assays whose formats were not re-audited here.
5. AChE selectivity, brain penetration, scavenging capacity and safety cannot be inferred from docking.
6. No laboratory data of any kind were generated; nothing here is evidence of enzyme inhibition, cognitive benefit or organophosphate protection.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses cholinesterases; that gap is named, not filled.

## 6. Conclusion

At an audited BChE centre, four sub-nanomolar leads out-docked rivastigmine by more than noise, clear of the negative control, after a first structure failed openly and was discarded. Fit is not therapy, and a covalent drug's score is not its effect. Docking is triage, not proof; the enzyme assay, with time-dependent kinetics, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with provincial pesticide-safety authorities. **Exact change:** require publicly funded computational cholinesterase reports to name every structure attempted, flag covalent reference drugs, and forbid organophosphate-protection claims from docking alone. **Reversal condition:** if independent audits show such reporting is routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): farm workers exposed to organophosphates are harmed when a docking score is sold as protection and scarce laboratory resources follow it. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for pesticide policy, and no classical authority addressed cholinesterases). Honest structure and mechanism reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Nicolet Y, Lockridge O, Masson P, Fontecilla-Camps JC, Nachon F. Crystal structure of human butyrylcholinesterase and of its complexes with substrate and products. *J Biol Chem*. 2003;278:41141-41147. doi:10.1074/jbc.M210241200. PMID: 12869558.
2. Dighe SN, et al. Rivastigmine and metabolite analogues with putative Alzheimer's disease-modifying properties in a Caenorhabditis elegans model. *Commun Chem*. 2019;2:35. doi:10.1038/s42004-019-0133-4.
3. RCSB Protein Data Bank. 1P0M: Crystal structure of human butyryl cholinesterase in complex with a choline molecule (2.38 Å); 6EYF attempted and failed receptor preparation. Accessed 31 December 2026.
4. UniProt P06276 (human cholinesterase); ChEMBL target CHEMBL1914 (cholinesterase, Homo sapiens) — verified live 31 December 2026.
5. PubChem compound records: rivastigmine CID 77991; metformin CID 4091. Accessed 31 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the failed 6EYF attempt and the centre audit on chain-A CHT in 1P0M, are retained in the project workspace (`hidden_files/dock-HP-267-2026-12-31.json`, `health-papers-agent/extra-HP-267.json`) and are available from the author on request. No new experimental data were generated.
