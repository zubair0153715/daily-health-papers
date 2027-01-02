# Etoposide Docked Into the Wrong Protein: A Topoisomerase II Alpha Benchmark After Retrieval and Structure-Pick Failures

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 1 January 2027
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

DNA topoisomerase II alpha (TOP2A) untangles DNA during replication, and etoposide treats solid tumours and leukaemias by trapping TOP2A on DNA as a cleavage complex. We asked whether a standard automated docking pipeline can benchmark TOP2A ligands against etoposide. Identity audit passed at the name level (UniProt P11388, human TOP2A; ChEMBL CHEMBL1806, DNA topoisomerase 2-alpha, Homo sapiens), but the pipeline then failed twice: it retrieved zero bioactivities although CHEMBL1806 has 460 recorded activities with pChEMBL values, leaving only the query compound as its own lead list; and its auto-picked structure, PDB 5NNE, is not TOP2A at all but the first bromodomain of BRD4 in complex with a diacetylated TOP2A peptide, into which etoposide docked at -9.34 kcal/mol. The corrected benchmark used PDB 5GWK, the 3.15 Å human topoisomerase II alpha-DNA-etoposide complex, centred on the co-crystallised etoposide. Four corrected ChEMBL leads docked at -9.79 to -11.25 kcal/mol; etoposide scored -11.61, best in the table, and metformin -5.21 as negative control. No lead beats etoposide, and three of four leads carry PAINS quinone alerts. The claim would be refuted if a single-format TOP2A cleavage-complex assay showed a lead separating from etoposide while the uncorrected pipeline's BRD4 docking predicted TOP2A activity.

**Keywords:** topoisomerase II alpha; TOP2A; etoposide; molecular docking; AutoDock Vina; ChEMBL; PAINS; benchmark

---

## 1. Introduction

Topoisomerase II alpha passes one DNA duplex through another to resolve tangles during replication and chromosome segregation. Etoposide is a topoisomerase II poison: it stabilises the covalent TOP2A-DNA cleavage complex, converting a transient break into lethal DNA damage in dividing tumour cells. The human TOP2A-DNA-etoposide structure 5GWK shows etoposide at the cleavage site between protein and DNA [1]. That binding site is a protein-DNA interface, not a conventional pocket, which makes it a hard and instructive case for automated docking: pick the wrong structure, or strip the DNA, and the benchmark measures a different question. This paper reports two pipeline failures and a corrected benchmark.

**Hypothesis (falsifiable).** A standard automated docking pipeline can benchmark TOP2A ligands against etoposide well enough to prioritise candidates for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one cleavage-complex conformation; they cannot establish TOP2A poisoning, catalytic inhibition, DNA damage, anticancer activity or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 1 January 2027 plus the computation below. Every reference was verified against its PubMed or RCSB record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing topoisomerase II or etoposide; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The pipeline was run on 1 January 2027 with target "DNA topoisomerase II alpha (TOP2A)" and query compound etoposide. Name-level identity audit passed: UniProt P11388, human TOP2A; ChEMBL target CHEMBL1806, "DNA topoisomerase 2-alpha", Homo sapiens, single protein. Two downstream failures followed. First, bioactivity retrieval returned zero records and the lead list contained only the query compound, although a direct ChEMBL query on 1 January 2027 returned 460 CHEMBL1806 activities with pChEMBL values. Second, the auto-picked docking structure was PDB 5NNE at 1.15 Å, which RCSB titles "Crystal Structure of the first bromodomain of human BRD4 in complex with a diacetylated TOP2A peptide" — a different protein that merely binds a TOP2A-derived peptide. Etoposide docked into BRD4 at -9.34 kcal/mol in that run; that score is reported only as evidence of the failure. Corrected leads are the top recorded-potency CHEMBL1806 activities: CHEMBL440125 (recorded IC50 0.21 nM), CHEMBL1232279 (IC50 1.5 nM), CHEMBL1117 (IC50 2.6 nM) and CHEMBL417 (IC50 3.0 nM). Those values are ChEMBL assay records, not measurements made here, and assay formats behind them were not re-audited.

### 2.3 Benchmark re-dock with controls

Structure 5GWK is human topoisomerase II alpha in complex with DNA and etoposide at 3.15 Å [1]. HETATM audit: etoposide (EVP, 42 atoms) appears in chains D and F at the two cleavage sites, with magnesium ions; no glycan, lipid or modified residue competed for centre selection. The grid centre (31.34, -23.17, -57.75) is the chain-D etoposide centroid. Compounds: the four corrected leads above; etoposide (PubChem CID 36462) as reference drug; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported, identical for every compound. The receptor preparation keeps ATOM records, which include the DNA chains, so the protein-DNA interface is present in the receptor; magnesium ions and waters are stripped. RDKit PAINS (A/B/C) screening is reported per compound in the table; three leads carry quinone alerts, etoposide and metformin do not.

### 2.4 Honesty limits

Vina scores carry roughly ±1-2 kcal/mol noise. The receptor is one rigid cleavage-complex conformation at modest resolution (3.15 Å); DNA cleavage chemistry, ATPase-cycle states, TOP2B selectivity and cellular DNA-damage response are all unmodelled. A docking score at a protein-DNA interface does not distinguish a TOP2A poison from a catalytic inhibitor. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| Etoposide | reference drug (TOP2A poison) | -11.61 | 588.6 | 1.34 | none |
| CHEMBL1117 | corrected lead, recorded IC50 2.6 nM | -11.25 | 497.5 | 1.02 | quinone_A |
| CHEMBL1232279 | corrected lead, recorded IC50 1.5 nM | -10.90 | 643.6 | 0.35 | quinone_A |
| CHEMBL417 | corrected lead, recorded IC50 3.0 nM | -10.70 | 543.5 | 0.0 | quinone_A |
| CHEMBL440125 | corrected lead, recorded IC50 0.21 nM | -9.79 | 364.4 | 3.92 | none |
| Metformin | negative control | -5.21 | 129.2 | -1.24 | none |

Three readings are honest and one is not. First, the pipeline failures are the main result: zero retrieved activities from a target with 460, and a confident etoposide score (-9.34) inside BRD4, the wrong protein. Second, after correction, separation from the negative control works and etoposide itself tops the table at -11.61, as a reference drug at its own co-crystallised site should. Third, no lead beats etoposide: the closest, CHEMBL1117 at -11.25, is 0.36 kcal/mol behind and carries a PAINS quinone alert, as do two other leads; quinones are redox-active assay interferents, so their recorded potencies and docked ranks both need redox-controlled confirmation. The dishonest reading would be "CHEMBL1117 nearly beats etoposide and is a tumour candidate." The honest claim template is: "After retrieval and structure-pick failures were corrected, four TOP2A ligands docked behind etoposide at 5GWK, three with PAINS alerts; a cleavage-complex assay with redox controls must decide."

## 4. Discussion

The reframe is that structure selection by name matching is unsafe when a protein's name appears in other proteins' complexes. "TOP2A peptide bound to BRD4" matched a TOP2A query and produced a high-resolution, plausible, entirely wrong docking target. Two correctable choices follow. First, verify the picked structure's polymer entity against the target UniProt accession before docking, and fail loudly on mismatch. Second, treat zero retrieved bioactivities as an error state to investigate, not as a lead list of one. The corrected table also shows the PAINS problem in concrete form: the three closest challengers to etoposide are quinones, exactly the chemotype whose assay records most need artefact controls. Etoposide topping its own site is the sanity check the uncorrected run never performed.

Testable hypotheses: (i) in a TOP2A cleavage-complex assay, etoposide stabilises cleavage and the quinone leads' apparent activity falls under redox-controlled conditions; (ii) CHEMBL440125, the only PAINS-clean lead, shows weaker cleavage-complex stabilisation than etoposide despite its recorded 0.21 nM IC50; (iii) accession-verified structure picking eliminates wrong-protein docking in this pipeline. An 8-12-week validation path for a university pharmacology laboratory: weeks 1-3, establish a topoisomerase II decatenation or cleavage assay with etoposide and metformin controls; weeks 4-7, dose-response for the leads with and without redox controls; weeks 8-10, distinguish poisoning from catalytic inhibition; weeks 11-12, write up with the PAINS limit stated. Only a compound that stabilises the cleavage complex in vitro earns further work.

## 5. Limitations

1. The pipeline retrieved zero bioactivities for a target with 460 recorded activities and auto-picked BRD4 (5NNE), the wrong protein; both failures were corrected manually and the uncorrected scores are not TOP2A evidence.
2. One cleavage-complex conformation (5GWK, 3.15 Å); DNA cleavage chemistry, ATPase states and TOP2B selectivity were not modelled.
3. No lead beats etoposide; the closest margin is 0.36 kcal/mol behind, inside Vina ±1-2 kcal/mol noise.
4. Three of four leads carry PAINS quinone alerts; their recorded IC50 values may include redox assay artefacts and were not re-audited here.
5. Docking at a protein-DNA interface cannot distinguish TOP2A poisoning from catalytic inhibition.
6. No laboratory data of any kind were generated; nothing here is evidence of TOP2A poisoning, anticancer efficacy or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses topoisomerase II; that gap is named, not filled.

## 6. Conclusion

An audit caught an automated pipeline retrieving no ligands and docking etoposide into BRD4, the wrong protein; the corrected TOP2A benchmark at 5GWK puts etoposide first, four leads behind it, three with PAINS quinone alerts and none with a proven beat. Docking is triage, not proof; the cleavage-complex assay decides, and accession-verified structure picking decides whether the docking was about TOP2A at all.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission. **Exact change:** require publicly funded computational oncology reports to state the PDB polymer-entity UniProt accession and retrieved-activity count for every benchmark, and to withdraw candidate claims when the structure is not the named target. **Reversal condition:** if independent audits show accession-verified structure reporting is routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients are harmed when scarce laboratory resources chase scores computed inside the wrong protein. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for oncology policy, and no classical authority addressed topoisomerase II). Honest structure identification is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Wang YR, Chen SF, Wu CC, et al. Producing irreversible topoisomerase II-mediated DNA breaks by site-specific Pt(II)-methionine coordination chemistry. *Nucleic Acids Res*. 2017. doi:10.1093/nar/gkx742. PMID: 28977631.
2. RCSB Protein Data Bank. 5GWK: Human topoisomerase IIalpha in complex with DNA and etoposide (3.15 Å); 5NNE: first bromodomain of human BRD4 in complex with a diacetylated TOP2A peptide (1.15 Å). Accessed 1 January 2027.
3. UniProt P11388 (human DNA topoisomerase 2-alpha); ChEMBL target CHEMBL1806 (DNA topoisomerase 2-alpha, Homo sapiens) — verified live 1 January 2027.
4. PubChem compound records: etoposide CID 36462; metformin CID 4091. Accessed 1 January 2027.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the failed retrieval, the BRD4 structure pick and the centre audit on chain-D etoposide in 5GWK, are retained in the project workspace (`hidden_files/dock-HP-297-2027-01-01.json`, `health-papers-agent/extra-HP-297.json`) and are available from the author on request. No new experimental data were generated.
