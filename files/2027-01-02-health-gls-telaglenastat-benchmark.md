# Telaglenastat Docked Twice, 0.07 kcal/mol Apart: A Glutaminase Benchmark Where One Lead Could Not Be Docked at All

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2 January 2027
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Glutaminase (GLS) converts glutamine to glutamate and supports glutamine-addicted cancers, and telaglenastat is an investigational GLS inhibitor, not an approved drug. We asked whether a standard automated docking pipeline can benchmark GLS ligands against telaglenastat. Identity audit passed: UniProt O94925 (human glutaminase kidney isoform, mitochondrial), ChEMBL target CHEMBL2146302 (same name, Homo sapiens, single protein), 40 bioactivities retrieved, 26 ranked leads. Benchmark docking used PDB 8JUB, the 2.01 Å glutaminase C structure in complex with an inhibitor, centred on the co-crystallised ligand V4I. Two genuine leads docked at -11.93 and -10.17 kcal/mol; telaglenastat scored -11.69, BPTES -9.40 and metformin -4.53 as negative control. One ranked lead, CHEMBL3639788, has similarity 1.0 to telaglenastat and identical molecular weight and logP, because it is telaglenastat itself, and it docked at -11.62, only 0.07 kcal/mol from the PubChem telaglenastat entry. A fourth lead, CHEMBL4469040, could not be docked at all: ligand preparation failed on its selenium atom. The best genuine margin over telaglenastat is 0.24 kcal/mol, inside Vina's ±1-2 kcal/mol noise, so no beat is proven. The claim would be refuted if a GLS enzyme assay showed the best lead separating from telaglenastat by more than the docked margin while the self-match and the undockable lead were correctly handled by the same pipeline.

**Keywords:** glutaminase; GLS; telaglenastat; glutamine addiction; molecular docking; AutoDock Vina; ChEMBL; benchmark

---

## 1. Introduction

Glutaminase, encoded by GLS, catalyses the first step of glutaminolysis, converting glutamine to glutamate. Some cancers depend heavily on this pathway, which makes GLS a drug target. Telaglenastat is an investigational allosteric GLS inhibitor; it is a reference compound here, not an approved standard of care, and that status is stated honestly. Structure 8JUB is glutaminase C in complex with a thiadiazole-pyridazine inhibitor at 2.01 Å [1], so this should be a tractable docking case. This paper tests whether the pipeline's ranking and ligand preparation, not just its docking, survive audit.

**Hypothesis (falsifiable).** A standard automated docking pipeline can benchmark GLS ligands against telaglenastat well enough to prioritise candidates for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one glutaminase conformation; they cannot establish enzyme inhibition, anticancer activity or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 2 January 2027 plus the computation below. Every reference was verified against its PubMed or RCSB record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing glutaminase or telaglenastat; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The pipeline was run on 2 January 2027 with target "Glutaminase (GLS)" and query compound telaglenastat. Identity audit passed. UniProt resolved to O94925, human glutaminase kidney isoform, mitochondrial. ChEMBL target CHEMBL2146302 was verified with the same name, Homo sapiens, single protein, component accession O94925. Forty bioactivities were retrieved, giving 26 ranked leads. The top four non-query leads were CHEMBL3639788 (similarity to telaglenastat 1.0, recorded IC50 2.0 nM), CHEMBL4547874 (0.691, IC50 0.2 nM), CHEMBL4469040 (0.724, IC50 1.0 nM) and CHEMBL3675043 (0.628, IC50 3.0 nM). CHEMBL3639788 is telaglenastat itself: similarity 1.0, and in the benchmark below it has identical molecular weight (571.6) and logP (4.55) to the PubChem telaglenastat entry. It was retained in the table as a self-match audit, not counted as a discovered lead. Recorded IC50 values are ChEMBL assay records, not measurements made here.

### 2.3 Benchmark re-dock with controls

Structure 8JUB is glutaminase C in complex with compound 27, a thiadiazole-pyridazine inhibitor, at 2.01 Å [1]. HETATM audit: the only non-water hetero groups are that inhibitor (V4I, chains A and D, 30 atoms each); no cofactor, glycan, lipid or modified residue competed for centre selection. The grid centre (-4.73, -9.68, 44.97) is the chain-A V4I centroid. Compounds: the four pipeline leads above, including the telaglenastat self-match; telaglenastat (PubChem CID 71577426) as reference compound; BPTES (CID 3372016), a known GLS inhibitor, as positive control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported, identical for every compound. RDKit PAINS (A/B/C) screening found no alerts in any compound. CHEMBL4469040 failed ligand preparation: RDKit's UFF typer reported an unrecognised selenium atom type (Se2+2), so no docking score exists for it and none is invented.

### 2.4 Honesty limits

Vina scores carry roughly ±1-2 kcal/mol noise, larger than every lead margin in this table. The receptor is one rigid conformation; allosteric dynamics, tetramer context, metabolism and exposure are unmodelled. Telaglenastat is investigational; nothing here compares against an approved therapy. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL4547874 | pipeline lead, similarity 0.691, recorded IC50 0.2 nM | -11.93 | 583.6 | 4.72 | none |
| Telaglenastat | reference compound (investigational) | -11.69 | 571.6 | 4.55 | none |
| CHEMBL3639788 | pipeline lead, similarity 1.0 — telaglenastat itself, recorded IC50 2.0 nM | -11.62 | 571.6 | 4.55 | none |
| CHEMBL3675043 | pipeline lead, similarity 0.628, recorded IC50 3.0 nM | -10.17 | 611.7 | 4.43 | none |
| BPTES | known GLS inhibitor control | -9.40 | 524.7 | 4.27 | none |
| Metformin | negative control | -4.53 | 129.2 | -1.24 | none |
| CHEMBL4469040 | pipeline lead, similarity 0.724, recorded IC50 1.0 nM | not docked — selenium preparation failure | 618.5 | 3.55 | none |

Three readings are honest and one is not. First, separation from the negative control works, and the known inhibitor BPTES sits well clear of metformin. Second, the self-match calibrates the noise floor directly: the same molecule, telaglenastat, docked at -11.62 as a ChEMBL lead and -11.69 as the PubChem reference, a 0.07 kcal/mol self-gap. Third, no genuine lead beats telaglenastat beyond noise: the best margin is 0.24 kcal/mol. A fourth fact is a pipeline limit, not a result: one of four ranked leads could not be prepared for docking because of its selenium atom, so the ranking silently loses a quarter of its top list unless failures are reported. The dishonest reading would be "CHEMBL4547874 beats telaglenastat and is a cancer candidate." The honest claim template is: "Two genuine GLS leads docked around telaglenastat at 8JUB with no proven beat, one lead was telaglenastat itself, and one lead was undockable; an enzyme assay must decide."

## 4. Discussion

The reframe is that lead lists need two filters before they need a docking engine: a self-match filter and a dockability filter. A pipeline that ranks the query drug as its own lead inflates its apparent hit rate, and a pipeline that drops undockable leads without reporting them overstates its coverage. Selenium-containing compounds are uncommon but real in medicinal chemistry; a preparation failure on selenium must be a reported outcome with a named cause, not a missing row. Two correctable choices follow. First, exclude exact-structure matches to the query compound from lead lists, and report how many were excluded. Second, report every preparation failure with its atom-level cause, and state the docked fraction of the ranked list in the abstract.

Testable hypotheses: (i) in a single-format GLS enzyme assay, CHEMBL4547874 does not separate from telaglenastat by more than the docked margin; (ii) excluding self-matches and reporting undockable leads changes the pipeline's top-four list but not its conclusions; (iii) CHEMBL4469040, if prepared with a selenium-capable force field, docks within the same band as the other leads. An 8-12-week validation path for a university pharmacology laboratory: weeks 1-3, establish a GLS enzyme assay with telaglenastat, BPTES and metformin controls; weeks 4-7, dose-response for the genuine leads including CHEMBL4469040; weeks 8-10, cellular glutamine-dependence check; weeks 11-12, write up with the self-match and dockability limits stated. Only a compound that inhibits GLS in vitro earns further work.

## 5. Limitations

1. One glutaminase conformation (8JUB, 2.01 Å); allosteric and tetramer dynamics were not modelled.
2. One ranked lead (CHEMBL3639788) is telaglenastat itself; it is reported as a self-match audit, not a discovery.
3. One ranked lead (CHEMBL4469040) could not be docked because ligand preparation failed on selenium; no score is claimed for it.
4. The best genuine margin over telaglenastat is 0.24 kcal/mol, inside Vina ±1-2 kcal/mol noise; no beat is proven.
5. Recorded IC50 values come from source assays that were not re-audited here.
6. Telaglenastat is investigational, not an approved therapy; no clinical comparison is made.
7. No laboratory data of any kind were generated; nothing here is evidence of enzyme inhibition, anticancer efficacy or safety.
8. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses glutaminase; that gap is named, not filled.

## 6. Conclusion

At an audited GLS centre, two genuine leads docked around telaglenastat with no proven beat, clear of the negative control, while one lead was telaglenastat itself docked 0.07 kcal/mol from its own reference entry and one lead could not be docked at all. Docking is triage, not proof; the enzyme assay decides, and the self-match and dockability filters decide whether the lead list is honest.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission. **Exact change:** require publicly funded computational oncology reports to state self-match exclusion, the docked fraction of every ranked lead list, and the cause of every preparation failure. **Reversal condition:** if independent audits show such reporting is routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients are harmed when scarce laboratory resources chase a reference drug renamed as a discovery, or a ranking that silently lost a quarter of its leads. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for oncology policy, and no classical authority addressed glutaminase). Honest lead-list reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Sun H, Du T, Yang M, et al. Targeting the Subpocket Enables the Discovery of Thiadiazole-Pyridazine Derivatives as Glutaminase C Inhibitors. *ACS Med Chem Lett*. 2023;14:1455-1466. doi:10.1021/acsmedchemlett.3c00375. PMID: 37849538. RCSB PDB 8JUB, 2.01 Å.
2. RCSB Protein Data Bank. 8JUB: Crystal structure of glutaminase C in complex with compound 27 (2.01 Å). Accessed 2 January 2027.
3. UniProt O94925 (human glutaminase kidney isoform, mitochondrial); ChEMBL target CHEMBL2146302 (same name, Homo sapiens) — verified live 2 January 2027.
4. PubChem compound records: telaglenastat CID 71577426; BPTES CID 3372016; metformin CID 4091. Accessed 2 January 2027.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the self-match pair, the selenium preparation failure and both telaglenastat dockings, are retained in the project workspace (`hidden_files/dock-HP-299-2027-01-02.json`, `health-papers-agent/extra-HP-299.json`) and are available from the author on request. No new experimental data were generated.
