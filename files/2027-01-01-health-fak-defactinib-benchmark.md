# Defactinib Docked Twice, 0.13 kcal/mol Apart: A FAK Benchmark Where the Top Lead List Contains the Reference Drug Itself

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 1 January 2027
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Focal adhesion kinase (FAK, PTK2) drives tumour cell migration and survival signalling, and defactinib is an investigational FAK inhibitor studied in solid tumours. We asked whether a standard automated docking pipeline can benchmark FAK ligands against defactinib. Identity audit passed: UniProt Q05397 (human protein tyrosine kinase 2), ChEMBL target CHEMBL2695 (focal adhesion kinase 1, Homo sapiens, single protein), 55 bioactivities retrieved, 26 ranked leads. Benchmark docking used PDB 6YOJ, the 1.36 Å FAK catalytic domain in complex with a pyrimidine inhibitor, centred on the co-crystallised ligand. Four pipeline leads docked at -10.05 to -10.50 kcal/mol; defactinib scored -10.14 and metformin -4.50 as negative control. The sharpest finding is a self-match: one ranked lead, CHEMBL3137331, has similarity 1.0 to defactinib and the same molecular weight and logP, because it is defactinib itself in ChEMBL, and it docked at -10.27, only 0.13 kcal/mol from the PubChem defactinib entry. The best genuine lead, CHEMBL4862042 (-10.50, recorded IC50 0.59 nM), leads defactinib by only 0.36 kcal/mol, far inside Vina's ±1-2 kcal/mol noise, so no beat is proven. The claim would be refuted if a single-format FAK kinase assay showed CHEMBL4862042 separating from defactinib by more than the docked margin while the self-match was correctly excluded by the same pipeline.

**Keywords:** focal adhesion kinase; FAK; PTK2; defactinib; molecular docking; AutoDock Vina; ChEMBL; benchmark

---

## 1. Introduction

Focal adhesion kinase (FAK), encoded by PTK2, is a non-receptor tyrosine kinase at integrin adhesion sites that supports tumour cell migration, invasion and survival. Defactinib is an investigational small-molecule FAK inhibitor evaluated in solid tumours; it is a reference compound here, not an approved standard of care, and that status is stated honestly. FAK is a well-structured kinase with high-resolution inhibitor complexes, including 6YOJ at 1.36 Å from a structure-kinetic study of FAK inhibitor selectivity over PYK2 [1], so it should be an easy case for automated docking. This paper tests whether the pipeline's ranking, not just its docking, survives audit.

**Hypothesis (falsifiable).** A standard automated docking pipeline can benchmark FAK ligands against defactinib well enough to prioritise candidates for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one kinase-domain conformation; they cannot establish kinase inhibition, selectivity over PYK2, anticancer activity or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 1 January 2027 plus the computation below. Every reference was verified against its PubMed or RCSB record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing focal adhesion kinase or defactinib; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The pipeline was run on 1 January 2027 with target "Protein tyrosine kinase 2 (PTK2/FAK)" and query compound defactinib. Identity audit passed. UniProt resolved to Q05397, human protein tyrosine kinase 2. ChEMBL target CHEMBL2695 was verified as "Focal adhesion kinase 1", Homo sapiens, single protein. Fifty-five bioactivities were retrieved, giving 26 ranked leads. The top four non-query leads were CHEMBL4862042 (similarity to defactinib 0.797, recorded IC50 0.59 nM), CHEMBL3137331 (similarity 1.0, recorded IC50 0.2 nM), CHEMBL5974452 (0.746, IC50 0.59 nM) and CHEMBL5908560 (0.68, IC50 0.59 nM). CHEMBL3137331 is defactinib itself: similarity 1.0, and in the benchmark below it has identical molecular weight (510.5) and logP (2.4) to the PubChem defactinib entry. It was retained in the table as a self-match audit, not counted as a discovered lead. Recorded IC50 values are ChEMBL assay records, not measurements made here.

### 2.3 Benchmark re-dock with controls

Structure 6YOJ is the FAK catalytic domain in complex with a methanesulfonyl-benzylamino pyrimidine inhibitor at 1.36 Å [1]. HETATM audit: the only drug-like hetero group is that inhibitor (P4N, chain A, 34 atoms); no cofactor, glycan, lipid or modified residue competed for centre selection. The grid centre (-16.61, -2.07, 20.31) is the P4N centroid. Compounds: the four pipeline leads above, including the defactinib self-match; defactinib (PubChem CID 25117126) as reference compound; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported, identical for every compound. RDKit PAINS (A/B/C) screening found no alerts in any docked compound, including defactinib.

### 2.4 Honesty limits

Vina scores carry roughly ±1-2 kcal/mol noise, larger than every gap in this table. The receptor is one rigid catalytic-domain conformation; activation-loop dynamics, PYK2 selectivity, cellular adhesion context, metabolism and exposure are all unmodelled. Defactinib is investigational; nothing here compares against an approved therapy. No kinase, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL4862042 | pipeline lead, similarity 0.797, recorded IC50 0.59 nM | -10.50 | 509.5 | 3.0 | none |
| CHEMBL5974452 | pipeline lead, similarity 0.746, recorded IC50 0.59 nM | -10.48 | 523.5 | 3.31 | none |
| CHEMBL3137331 | pipeline lead, similarity 1.0 — defactinib itself, recorded IC50 0.2 nM | -10.27 | 510.5 | 2.4 | none |
| Defactinib | reference compound (investigational) | -10.14 | 510.5 | 2.4 | none |
| CHEMBL5908560 | pipeline lead, similarity 0.68, recorded IC50 0.59 nM | -10.05 | 523.5 | 3.39 | none |
| Metformin | negative control | -4.50 | 129.2 | -1.24 | none |

Three readings are honest and one is not. First, separation from the negative control works: every FAK ligand docks between -10.05 and -10.50, well clear of metformin at -4.50. Second, the self-match calibrates the noise floor directly: the same molecule, defactinib, docked at -10.27 as a ChEMBL lead and -10.14 as the PubChem reference, a 0.13 kcal/mol self-gap from structure representation alone. Third, no genuine lead beats defactinib beyond noise: the best margin is 0.36 kcal/mol, barely above the self-gap and far inside Vina noise. The dishonest reading would be "CHEMBL4862042 beats defactinib and is a solid-tumour candidate." The honest claim template is: "Four FAK ligands, one of them defactinib itself, docked around defactinib at 6YOJ with no proven beat; a kinase assay must decide, and self-matches must be excluded before ranking."

## 4. Discussion

The reframe is that similarity-ranked lead lists need a self-match filter before they need a docking engine. A pipeline that ranks the query drug as its own lead inflates its apparent hit rate and wastes a docking slot, and here the self-match also provided the most honest number in the paper: a 0.13 kcal/mol representation-noise floor measured on the reference compound itself. Two correctable choices follow. First, exclude exact-structure matches to the query compound from lead lists, and report how many were excluded. Second, report the self-gap whenever the reference compound appears in the source database, as a built-in noise calibration. Selectivity over PYK2, the property the 6YOJ structure was determined to explain [1], is invisible in a single-target table and must not be claimed from it.

Testable hypotheses: (i) in a single-format FAK kinase assay, CHEMBL4862042 does not separate from defactinib by more than the docked margin; (ii) excluding self-matches changes the pipeline's top-four list but not its conclusions; (iii) none of the leads shows PYK2 selectivity predictable from this table. An 8-12-week validation path for a university pharmacology laboratory: weeks 1-3, establish a FAK kinase assay with defactinib and metformin controls; weeks 4-7, dose-response for the genuine leads; weeks 8-10, PYK2 counter-screen for selectivity; weeks 11-12, write up with the self-match limit stated. Only a compound that inhibits FAK in vitro earns further work.

## 5. Limitations

1. One FAK catalytic-domain conformation (6YOJ, 1.36 Å); activation dynamics and PYK2 selectivity were not modelled.
2. One ranked lead (CHEMBL3137331) is defactinib itself; it is reported as a self-match audit, not a discovery.
3. The best genuine margin over defactinib is 0.36 kcal/mol, inside Vina ±1-2 kcal/mol noise and close to the 0.13 kcal/mol self-gap; no beat is proven.
4. Recorded IC50 values come from source assays that were not re-audited here.
5. Defactinib is investigational, not an approved therapy; no clinical comparison is made.
6. No laboratory data of any kind were generated; nothing here is evidence of kinase inhibition, anticancer efficacy or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses focal adhesion kinase; that gap is named, not filled.

## 6. Conclusion

At an audited FAK centre, four pipeline leads docked around defactinib with no proven beat, clear of the negative control, and one lead was defactinib itself, docked 0.13 kcal/mol from its own reference entry. Docking is triage, not proof; the kinase assay decides, and the self-match filter decides whether the lead list is honest.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission. **Exact change:** require publicly funded computational oncology reports to state self-match exclusion and reference-compound self-gap for every ranked lead list, and to withdraw candidate claims when the query compound appears as its own lead. **Reversal condition:** if independent audits show self-match-filtered reporting is routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients are harmed when scarce laboratory resources chase a reference drug renamed as a discovery. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for oncology policy, and no classical authority addressed focal adhesion kinase). Honest lead-list reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Berger BT, Amaral M, Kokh DB, et al. Structure-kinetic relationship reveals the mechanism of selectivity of FAK inhibitors over PYK2. *Cell Chem Biol*. 2021;28:686. doi:10.1016/j.chembiol.2021.01.003. PMID: 33497606.
2. RCSB Protein Data Bank. 6YOJ: Focal adhesion kinase catalytic domain in complex with a pyrimidine inhibitor (1.36 Å). Accessed 1 January 2027.
3. UniProt Q05397 (human protein tyrosine kinase 2); ChEMBL target CHEMBL2695 (focal adhesion kinase 1, Homo sapiens) — verified live 1 January 2027.
4. PubChem compound records: defactinib CID 25117126; metformin CID 4091. Accessed 1 January 2027.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on P4N in 6YOJ and both defactinib dockings, are retained in the project workspace (`hidden_files/dock-HP-317-2027-01-01.json`, `health-papers-agent/extra-HP-317.json`) and are available from the author on request. No new experimental data were generated.
