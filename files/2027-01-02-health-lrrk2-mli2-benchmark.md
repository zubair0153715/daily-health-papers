# Docked Into 14-3-3, Not LRRK2: A Parkinson Kinase Benchmark After a Wrong-Protein Structure Pick

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2 January 2027
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Leucine-rich repeat kinase 2 (LRRK2) is a Parkinson disease kinase target, and MLi-2 is an investigational LRRK2 inhibitor tool compound, not an approved drug. We asked whether a standard automated docking pipeline can benchmark LRRK2 ligands against MLi-2. Identity audit passed for the target: UniProt Q5S007 (human LRRK2), ChEMBL target CHEMBL1075104 (LRRK2, Homo sapiens, single protein), 48 bioactivities retrieved, 26 ranked leads. But the pipeline's auto-picked structure, PDB 5MY9 at 1.33 Å, is not LRRK2 kinase: it is human 14-3-3 sigma in complex with an LRRK2 phosphopeptide, so its docking scores describe the wrong protein. The corrected benchmark used PDB 8FO7, the 3.52 Å cryo-EM structure of LRRK2 bound to a type I inhibitor, centred on the co-crystallised inhibitor. Three genuine leads docked at -8.43 to -9.96 kcal/mol; MLi-2 scored -9.10, LRRK2-IN-1 -9.62 and metformin -4.16 as negative control. One ranked lead, CHEMBL4098877, is MLi-2 itself (similarity 1.0, identical molecular weight and logP) and docked at -9.01, 0.09 kcal/mol from the PubChem MLi-2 entry. The best genuine margin over MLi-2 is 0.86 kcal/mol, inside Vina's ±1-2 kcal/mol noise, so no beat is proven. The claim would be refuted if a LRRK2 kinase assay showed the best lead separating from MLi-2 by more than the docked margin while wrong-protein structures were correctly rejected by the same pipeline.

**Keywords:** LRRK2; Parkinson disease; MLi-2; kinase inhibitor; molecular docking; AutoDock Vina; cryo-EM; benchmark

---

## 1. Introduction

Leucine-rich repeat kinase 2, encoded by LRRK2, is a large multidomain kinase whose mutations cause familial Parkinson disease and whose kinase activity is a therapeutic target. MLi-2 is a potent, selective investigational LRRK2 inhibitor used as a tool compound; it is a reference here, not an approved standard of care, and that status is stated honestly. LRRK2 is hard to crystallise: its kinase domain structures are mostly cryo-EM reconstructions of large constructs at about 3.5 Å, while many high-resolution entries mentioning LRRK2 are actually partner proteins bound to LRRK2 peptides. This paper tests whether an automated structure pick can tell the difference.

**Hypothesis (falsifiable).** A standard automated docking pipeline can benchmark LRRK2 ligands against MLi-2 well enough to prioritise candidates for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one kinase conformation; they cannot establish kinase inhibition, brain exposure, neuroprotection or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 2 January 2027 plus the computation below. Every reference was verified against its PubMed or RCSB record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing LRRK2 or MLi-2; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The pipeline was run on 2 January 2027 with target "Leucine-rich repeat kinase 2 (LRRK2)" and query compound MLi-2. Target identity audit passed. UniProt resolved to Q5S007, human leucine-rich repeat serine/threonine-protein kinase 2. ChEMBL target CHEMBL1075104 was verified as LRRK2, Homo sapiens, single protein, component accession Q5S007. Forty-eight bioactivities were retrieved, giving 26 ranked leads. The top four non-query leads were CHEMBL4098877 (similarity to MLi-2 1.0, recorded IC50 0.4 nM), CHEMBL5884560 (0.797, IC50 0.49 nM), CHEMBL6054778 (0.672, IC50 0.45 nM) and CHEMBL5267350 (0.465, IC50 0.3 nM). CHEMBL4098877 is MLi-2 itself: similarity 1.0, and in the benchmark below it has identical molecular weight (379.5) and logP (3.56) to the PubChem MLi-2 entry. It was retained as a self-match audit, not counted as a discovered lead. Recorded IC50 values are ChEMBL source-assay records, not measurements made here.

### 2.3 Wrong-protein pick and corrected re-dock

The pipeline auto-picked PDB 5MY9 (1.33 Å) and docked MLi-2 at -7.05 kcal/mol with leads at -6.41 to -6.90. Structure audit rejects 5MY9: its title is "Crystal structure of human 14-3-3 sigma in complex with LRRK2 peptide pS935" [1]. The protein in the crystal is 14-3-3 sigma; LRRK2 contributes only a short phosphopeptide. Those scores describe a phosphopeptide-binding groove on the wrong protein and are reported only as the failure record. The corrected benchmark used PDB 8FO7, the 3.52 Å cryo-EM structure of LRRK2 bound to type I inhibitor LRRK2-IN-1 [2]. HETATM audit: the only non-water hetero groups are that inhibitor (4K4, chain C, 42 atoms) and GDP in the GTPase domain. The grid centre (211.76, 166.42, 197.45) is the 4K4 centroid, in the kinase ATP site. Compounds: the four pipeline leads including the MLi-2 self-match; MLi-2 (PubChem CID 78319901) as reference compound; LRRK2-IN-1 (CID 46843906) as known-inhibitor control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported, identical for every compound. RDKit PAINS (A/B/C) screening found no alerts in any docked compound.

### 2.4 Honesty limits

Vina scores carry roughly ±1-2 kcal/mol noise, larger than the lead margins here. The corrected structure is a 3.52 Å cryo-EM reconstruction, so side-chain placement is far less certain than in a 1.33 Å crystal structure — of the wrong protein. The receptor is one rigid conformation; G2019S and other Parkinson mutations, brain exposure, metabolism and safety are unmodelled. MLi-2 is investigational; nothing here compares against an approved therapy. No kinase, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina at 8FO7 (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL5267350 | pipeline lead, similarity 0.465, recorded IC50 0.3 nM | -9.96 | 388.5 | 3.64 | none |
| LRRK2-IN-1 | known LRRK2 inhibitor control | -9.62 | 570.7 | 3.44 | none |
| MLi-2 | reference compound (investigational tool) | -9.10 | 379.5 | 3.56 | none |
| CHEMBL4098877 | pipeline lead, similarity 1.0 — MLi-2 itself, recorded IC50 0.4 nM | -9.01 | 379.5 | 3.56 | none |
| CHEMBL5884560 | pipeline lead, similarity 0.797, recorded IC50 0.49 nM | -8.98 | 392.5 | 3.48 | none |
| CHEMBL6054778 | pipeline lead, similarity 0.672, recorded IC50 0.45 nM | -8.43 | 396.5 | 3.04 | none |
| Metformin | negative control | -4.16 | 129.2 | -1.24 | none |

Three readings are honest and one is not. First, the wrong-protein scores were plausible-looking: MLi-2 at -7.05 in 14-3-3 sigma would pass any casual sanity check, which is exactly why structure identity, not score plausibility, must gate a benchmark. Second, at the correct protein, separation from the negative control works and the known inhibitor LRRK2-IN-1 ranks near the top, as it should in its own structure. Third, no genuine lead beats MLi-2 beyond noise: the best margin is 0.86 kcal/mol, and the self-match gap is 0.09 kcal/mol. The dishonest reading would be "CHEMBL5267350 beats MLi-2 and is a Parkinson candidate," quoted from either structure. The honest claim template is: "Three genuine LRRK2 leads docked around MLi-2 in a cryo-EM kinase structure with no proven beat, after the pipeline's first structure turned out to be 14-3-3; a kinase assay must decide."

## 4. Discussion

The reframe is that accession-based structure search returns partner complexes, peptide complexes and domain fragments alongside the target itself, and resolution sorting then prefers the wrong protein because partner proteins crystallise better. LRRK2 is an extreme case: a 2,527-residue kinase whose best-resolution entries are other proteins holding its peptides. Two correctable choices follow. First, verify that the target accession covers the binding-site domain in the chosen entry, with residue-range coverage reported, before docking. Second, report the structure title verbatim in every docking table; "14-3-3 sigma in complex with LRRK2 peptide" cannot survive being printed next to an LRRK2 claim. Accepting a 3.52 Å cryo-EM structure of the right protein over a 1.33 Å crystal structure of the wrong one is the honest trade, and its uncertainty must travel with the scores.

Testable hypotheses: (i) in a single-format LRRK2 kinase assay, CHEMBL5267350 does not separate from MLi-2 by more than the docked margin; (ii) domain-coverage filtering changes pipeline structure picks for large multidomain targets but not for small single-domain ones; (iii) none of the leads shows G2019S selectivity predictable from this table. An 8-12-week validation path for a university pharmacology laboratory: weeks 1-3, establish a LRRK2 kinase assay with MLi-2, LRRK2-IN-1 and metformin controls; weeks 4-7, dose-response for the genuine leads; weeks 8-10, G2019S counter-screen; weeks 11-12, write up with the wrong-protein and cryo-EM limits stated. Only a compound that inhibits LRRK2 in vitro earns further work.

## 5. Limitations

1. The pipeline's original structure (5MY9) is 14-3-3 sigma with an LRRK2 peptide, not LRRK2 kinase; its scores are invalid as LRRK2 evidence and are reported only as a failure record.
2. The corrected structure (8FO7) is a 3.52 Å cryo-EM reconstruction; side-chain uncertainty is high.
3. One ranked lead (CHEMBL4098877) is MLi-2 itself; it is reported as a self-match audit, not a discovery.
4. The best genuine margin over MLi-2 is 0.86 kcal/mol, inside Vina ±1-2 kcal/mol noise; no beat is proven.
5. Recorded IC50 values come from source assays that were not re-audited here.
6. MLi-2 is an investigational tool compound, not an approved therapy; no clinical comparison is made.
7. No laboratory data of any kind were generated; nothing here is evidence of kinase inhibition, neuroprotection or safety.
8. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses LRRK2; that gap is named, not filled.

## 6. Conclusion

At an audited LRRK2 kinase centre, three genuine leads docked around MLi-2 with no proven beat, clear of the negative control, after the pipeline had first docked everything into 14-3-3 sigma, the wrong protein. Docking is triage, not proof; the kinase assay decides, and the structure-identity audit decides whether the table is about the named target at all.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission. **Exact change:** require publicly funded computational reports to print the chosen structure's title and target-domain residue coverage, and to withdraw candidate claims when the structure is a partner or peptide complex. **Reversal condition:** if independent audits show such reporting is routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): Parkinson patients are harmed when scarce laboratory resources chase rankings computed on the wrong protein. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for Parkinson policy, and no classical authority addressed LRRK2). Structure-title reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Stevers LM, de Vries RM, Doveston RG, et al. Structural interface between LRRK2 and 14-3-3 protein. *Biochem J*. 2017;474:1273-1287. doi:10.1042/BCJ20161078. PMID: 28202711. RCSB PDB 5MY9, 1.33 Å.
2. Zhu H, Hixson P, Ma W, Sun J. Pharmacology of LRRK2 with type I and II kinase inhibitors revealed by cryo-EM. *Cell Discov*. 2024;10:10. doi:10.1038/s41421-023-00639-8. PMID: 38263358. RCSB PDB 8FO7, 3.52 Å.
3. UniProt Q5S007 (human LRRK2); ChEMBL target CHEMBL1075104 (LRRK2, Homo sapiens) — verified live 2 January 2027.
4. PubChem compound records: MLi-2 CID 78319901; LRRK2-IN-1 CID 46843906; metformin CID 4091. Accessed 2 January 2027.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the wrong-protein 5MY9 failure record and the corrected 8FO7 re-dock, are retained in the project workspace (`hidden_files/dock-HP-327-2027-01-02.json`, `health-papers-agent/extra-HP-327.json`) and are available from the author on request. No new experimental data were generated.
