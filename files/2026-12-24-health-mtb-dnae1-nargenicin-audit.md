# No Approved Drug, No Ligand Site, and the Leads Came From a Human Gut Enzyme: An Identity Audit of Mycobacterium tuberculosis DnaE1 and Nargenicin

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 24 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

DNA polymerase III subunit alpha DnaE1 is the replicative polymerase of Mycobacterium tuberculosis and a proposed tuberculosis target with no approved inhibitor. Nargenicin is a literature DnaE1 inhibitor whose binding is DNA-dependent. We asked whether a standard automated docking pipeline can benchmark DnaE1 ligands against nargenicin. Identity audit failed at the ligand step: UniProt resolution was correct (P9WNT7, M. tuberculosis H37Rv DnaE1), but the ChEMBL target whose bioactivities supplied the leads, CHEMBL2074, is human maltase-glucoamylase (component O43451), an intestinal digestive enzyme. Those 25 ranked leads, at similarity about 0.13 to nargenicin, were discarded in full. The experimental structure the pipeline found, PDB 5LEW (2.80 Å), is genuine M. tuberculosis DnaE1 but contains no inhibitor and no drug-like ligand site, only zinc ions, so docking was skipped rather than centred on an invented pocket. Nargenicin itself (PubChem CID 3706221; MW 515.6, logP 2.40, no PAINS alert) therefore has no docked score in this paper, and no compound is prioritised. The result is a provenance failure with a clear fix: verify the ChEMBL component accession against the UniProt accession before ranking, and require a DNA-bound DnaE1 structure or a defined binding site before docking a DNA-dependent inhibitor. The claim would be refuted if a DnaE1 polymerase assay with DNA present showed the discarded maltase-glucoamylase leads inhibiting DnaE1 as potently as nargenicin, or if nargenicin inhibited DnaE1 equally without DNA, contradicting its reported mechanism.

**Keywords:** DnaE1; Mycobacterium tuberculosis; nargenicin; tuberculosis; DNA polymerase; antimicrobial resistance; molecular docking; target audit; AutoDock Vina

---

## 1. Introduction

Tuberculosis remains a leading infectious cause of death, and drug-resistant disease forces the search for targets outside the current drug set. DnaE1, the alpha subunit of DNA polymerase III, carries out replicative DNA synthesis in Mycobacterium tuberculosis and has no direct human equivalent performing the same role in the same complex. Reviews of mycobacterial DNA replication identify the replisome, including DnaE1, as a source of new therapeutic targets precisely because existing tuberculosis drugs do not hit it [1,2].

There is, however, no approved DnaE1 inhibitor to benchmark against. The literature comparator used here is nargenicin, a natural product reported to inhibit M. tuberculosis replication through DNA-dependent binding to DnaE1 [3]. That mechanism matters for computation: if binding requires DNA, then docking nargenicin into an apo polymerase structure without DNA tests the wrong molecular system, whatever score it returns.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark DnaE1 ligands against nargenicin well enough to prioritise compounds for enzyme testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, polymerase inhibition, antibacterial activity, or clinical benefit. In this run, as shown below, no docking score was produced at all, and that absence is the honest result.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 24 December 2026 plus the computation below. Every reference was verified against its Europe PMC or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing DNA polymerases or tuberculosis microbiology in modern terms; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 24 December 2026 with target "DNA polymerase III subunit alpha DnaE1 (Mycobacterium tuberculosis)" and query compound nargenicin (PubChem CID 3706221). UniProt resolution was correct: P9WNT7, DNA polymerase III subunit alpha, M. tuberculosis strain ATCC 25618 / H37Rv, 1,184 residues. The ChEMBL step failed: the pipeline retrieved 55 bioactivities for CHEMBL2074, which live verification on the same day shows is human maltase-glucoamylase, component O43451. The 26 ranked entries (query plus 25 leads) are therefore maltase-glucoamylase ligands ranked by similarity to nargenicin, at low similarity (top leads about 0.12–0.13). Several contain silicon, a signature of that unrelated ligand set, not of polymerase inhibitors. They were discarded in full and are not named as DnaE1 leads anywhere in this paper.

### 2.3 Structure audit and docking decision

The pipeline's structure search returned PDB 5LEW and reported no ligand site. Independent audit confirms the first half and the second: 5LEW is DNA polymerase III subunit alpha from M. tuberculosis H37Rv (gene dnaE1 / Rv1547), X-ray diffraction at 2.80 Å, but its non-polymer components are zinc ions only. There is no co-crystallised inhibitor, no DNA, and no experimentally defined small-molecule pocket in the deposited file from which to take a grid centre. Docking was therefore skipped. Centring a grid on a zinc ion, or on a pocket chosen by eye, would have manufactured numbers with no experimental anchor, for a compound whose reported binding is DNA-dependent [3]. No Vina score is reported for nargenicin or for any other compound in this paper.

### 2.4 Descriptors and honesty limits

RDKit descriptors for nargenicin from the pipeline run: MW 515.6, logP 2.40, 3 hydrogen-bond donors, 8 acceptors, formula C28H37NO8, one Lipinski violation (MW above 500), no PAINS alert. These describe the molecule; they are not evidence of DnaE1 binding. Vina noise (±1–2 kcal/mol) is not applicable because no docking was run. No polymerase, bacterial, animal or human data were generated.

## 3. Results

| Item | Audit outcome |
|---|---|
| UniProt resolution | Correct: P9WNT7, M. tuberculosis H37Rv DnaE1 |
| ChEMBL target used for leads | Wrong: CHEMBL2074, human maltase-glucoamylase, component O43451 |
| Bioactivities retrieved | 55, all from the wrong target |
| Ranked leads | 25, similarity about 0.13 to nargenicin, discarded |
| Structure found | 5LEW, genuine M. tuberculosis DnaE1, 2.80 Å |
| Ligand site in 5LEW | None; zinc ions only, no inhibitor, no DNA |
| Docking | Skipped; no score for nargenicin or any lead |
| Approved DnaE1 drug | None exists; nargenicin is a literature inhibitor only |

The hypothesis fails before scoring begins. At the identity level, the ligand list came from a human digestive enzyme; had the audit not been performed, this paper would have presented maltase-glucoamylase ligands, several of them silicon-containing, as candidate tuberculosis polymerase inhibitors. At the structure level, the correct protein is available (5LEW) but in a state that cannot support the benchmark: no inhibitor site and no DNA, for a DNA-dependent binder [3]. At the comparator level, there is no approved drug, so even a successful dock could only have ranked compounds against an investigational natural product, not against clinical standard of care. The honest claim template is: "pipeline leads for DnaE1 were retrieved from the wrong human target and discarded; docking was skipped for lack of a ligand site; no compound is prioritised."

## 4. Discussion

The reframe is that DnaE1 separates two checks that automated pipelines often merge. Target identity is not one check but two: the UniProt accession can be right while the ChEMBL component is wrong, and only comparing the two accessions catches it. That comparison is a one-line, fully automatable test — P9WNT7 is not O43451 — and its absence is a pipeline defect, not bad luck. The second check is structural state: a correct structure in the wrong state (apo, no DNA) is not a docking receptor for a DNA-dependent inhibitor. Nargenicin's mechanism [3] makes the DNA part of the binding system, so the minimal credible computation is a DNA-bound DnaE1 complex, ideally with a bound inhibitor, and until such a structure is used, enzyme assays carry the evidentiary weight.

Testable hypotheses: (i) nargenicin inhibits purified M. tuberculosis DnaE1 polymerase activity in the presence of DNA and weakly or not at all without DNA, reproducing the reported mechanism [3]; (ii) the discarded maltase-glucoamylase leads show no DnaE1 inhibition at concentrations where nargenicin is active; (iii) adding an accession-match gate to the pipeline removes wrong-target lead lists of this kind across targets. An 8–12-week validation path for a university microbiology laboratory, subject to biosafety approvals for M. tuberculosis work or use of a surrogate mycobacterial polymerase: weeks 1–3, establish a primer-extension polymerase assay with nargenicin as positive control, with and without DNA; weeks 4–7, dose–response for nargenicin and a small set of literature DnaE1 inhibitors; weeks 8–10, counter-screen against human DNA polymerases for selectivity; weeks 11–12, write up, including the negative pipeline audit. Whole-cell work belongs only in appropriately contained facilities and is not proposed here.

## 5. Limitations

1. No docking was performed; this paper contains no affinity estimate for nargenicin or any other compound at DnaE1.
2. The pipeline's ChEMBL target was wrong (human maltase-glucoamylase, CHEMBL2074/O43451); its leads were discarded, so no pipeline-lead result is reported.
3. 5LEW is an apo structure without DNA or inhibitor; it cannot test a DNA-dependent binding mechanism.
4. There is no approved DnaE1 inhibitor; nargenicin is an investigational literature comparator, and its potency values are taken from the cited report, not re-measured.
5. Nargenicin exceeds 500 Da and is a natural product; supply, purity and prior art were not assessed.
6. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, antibacterial activity or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses DnaE1; that gap is named, not filled.

## 6. Conclusion

The pipeline found the right tuberculosis polymerase, retrieved its leads from a human gut enzyme, and found a genuine DnaE1 structure with no site to dock into. Reporting that sequence, and refusing to invent a centre or a score, is the result. Docking is triage, not proof; here it could not even triage. A DNA-bound structure and a polymerase assay decide what comes next.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH) tuberculosis and antimicrobial-resistance programmes, with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to deposit target-provenance verification — UniProt accession matched against ChEMBL component accession — and to state the structural state used for docking, including whether required partners such as DNA are present, before any lead is presented as a candidate. **Reversal condition:** if independent audits show provenance errors and wrong-state docking have disappeared from funded reports, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): tuberculosis research money spent following gut-enzyme ligands is money diverted from patients with drug-resistant disease. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for tuberculosis policy, and no classical authority addressed DnaE1). Provenance checks are how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Ditse Z, Lamers MH, Warner DF. DNA Replication in Mycobacterium tuberculosis. *Microbiol Spectr*. 2017. doi:10.1128/microbiolspec.TBTB2-0027-2016. PMID: 28361736.
2. Reiche MA, Warner DF, Mizrahi V. Targeting DNA Replication and Repair for the Development of Novel Therapeutics against Tuberculosis. *Front Mol Biosci*. 2017. doi:10.3389/fmolb.2017.00075. PMID: 29184888.
3. DNA-Dependent Binding of Nargenicin to DnaE1 Inhibits Replication in Mycobacterium tuberculosis. *ACS Infect Dis*. 2022. doi:10.1021/acsinfecdis.1c00643. PMID: 35143160.
4. RCSB Protein Data Bank. 5LEW: DNA polymerase III subunit alpha, Mycobacterium tuberculosis H37Rv (2.80 Å). Accessed 24 December 2026.
5. UniProt P9WNT7 (M. tuberculosis DnaE1); ChEMBL target CHEMBL2074 (human maltase-glucoamylase, component O43451) — verified live 24 December 2026.
6. PubChem compound record: nargenicin CID 3706221. Accessed 24 December 2026.

## Data availability

Pipeline raw output is retained in the project workspace (`hidden_files/dock-HP-250-2026-12-24.json`) and is available from the author on request. No docking was performed and no new experimental data were generated.
