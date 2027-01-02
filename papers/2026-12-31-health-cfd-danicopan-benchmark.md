# Danicopan Docked Twice, 0.70 kcal/mol Apart: A Complement Factor D Benchmark on 5NB7

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 31 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Complement factor D is the rate-limiting serine protease of the alternative complement pathway, and danicopan is an approved oral factor D inhibitor used as add-on therapy in paroxysmal nocturnal haemoglobinuria. We asked whether a standard automated docking pipeline can benchmark factor D ligands against danicopan. Identity audit passed: UniProt P00746 (human complement factor D, 253 residues), ChEMBL target CHEMBL2176771 (complement factor D, Homo sapiens), 54 bioactivities retrieved. Benchmark docking used PDB 5NB7, the 1.33 Å human factor D structure in complex with a proline-based inhibitor, centred on the co-crystallised ligand. Four pipeline leads docked at -9.39 to -9.91 kcal/mol; danicopan from PubChem scored -9.21 and metformin -4.64 as negative control. The top lead, CHEMBL4250860 (-9.91, similarity 1.0, recorded IC50 4.0 nM), is danicopan itself rediscovered in ChEMBL, with identical molecular weight and logP to the PubChem control, yet it scored 0.70 kcal/mol better than the same drug docked from the other source. That self-gap is larger than the gaps separating the genuine leads, so no lead beats danicopan beyond method noise. The claim would be refuted if re-docking both danicopan representations under identical preparation reproduced one score and a single-format factor D assay then separated a lead from danicopan.

**Keywords:** complement factor D; CFD; danicopan; paroxysmal nocturnal haemoglobinuria; alternative pathway; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

Factor D cleaves factor B bound to C3b, forming the alternative-pathway C3 convertase and driving complement amplification. In paroxysmal nocturnal haemoglobinuria (PNH), uncontrolled complement destroys red blood cells; danicopan, an oral factor D inhibitor approved in 2024 as add-on therapy to C5 inhibition for extravascular haemolysis, blocks that amplification upstream [1,2]. Factor D is an unusually specific serine protease with a self-inhibited resting conformation, which makes it a hard docking target: the pocket in a crystal structure is the inhibitor-bound form, not necessarily the form a new ligand first meets [3]. Proline-based inhibitors, the class danicopan belongs to, were developed by structure-based design against exactly such complexes [3]. This paper asks whether an automated pipeline can rank factor D ligands against danicopan, and it uses a built-in control most benchmarks lack: the same drug arriving from two databases.

**Hypothesis (falsifiable).** A standard automated docking pipeline can benchmark complement factor D ligands against danicopan well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one inhibitor-bound conformation; they cannot establish protease inhibition, complement blockade, haemolysis control or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 31 December 2026 plus the computation below. Every reference was verified against its PubMed or RCSB record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing complement or PNH; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The pipeline was run on 31 December 2026 with target "Complement factor D (CFD)" and query compound danicopan. Identity audit passed. UniProt resolved to P00746, human complement factor D. ChEMBL target CHEMBL2176771 was verified as complement factor D, Homo sapiens. Fifty-four bioactivities were retrieved, giving 26 ranked leads. The top four non-query leads were CHEMBL4250860 (similarity to danicopan 1.0, recorded IC50 4.0 nM), CHEMBL3678944 (0.500, recorded IC50 4.0 nM), CHEMBL3965664 (0.474, recorded IC50 5.0 nM) and CHEMBL3678945 (0.469, recorded IC50 3.0 nM). A similarity of 1.0 identifies CHEMBL4250860 as danicopan itself; its molecular weight (580.4) and logP (3.74) match the PubChem danicopan control exactly. Recorded values are ChEMBL assay records, not measurements made here.

### 2.3 Benchmark re-dock with controls

Structure 5NB7 is human complement factor D in complex with a proline-based inhibitor (ligand 8NQ) at 1.33 Å [3]. HETATM audit: 8NQ (chain A, 31 atoms) is the only drug-like hetero group; two DMSO molecules are solvent and were excluded from centre selection. The grid centre (7.20, 8.54, 3.53) is the chain-A 8NQ centroid. Compounds: the four pipeline leads above; danicopan (PubChem CID 118323590) as reference drug; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported, identical for every compound. RDKit PAINS (A/B/C) screening found no alerts in any docked compound.

### 2.4 Honesty limits

Vina scores carry roughly ±1-2 kcal/mol noise. The receptor is one rigid inhibitor-bound conformation of a self-inhibited protease; the resting-to-active switch, C3b-bound factor B substrate presentation, selectivity against other serine proteases, and infection risk from complement blockade are all unmodelled. No protease, complement, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL4250860 (danicopan, ChEMBL) | top pipeline lead, similarity 1.0, recorded IC50 4.0 nM | -9.91 | 580.4 | 3.74 | none |
| CHEMBL3678944 | pipeline lead, similarity 0.500, recorded IC50 4.0 nM | -9.76 | 498.3 | 1.62 | none |
| CHEMBL3678945 | pipeline lead, similarity 0.469, recorded IC50 3.0 nM | -9.52 | 512.4 | 1.88 | none |
| CHEMBL3965664 | pipeline lead, similarity 0.474, recorded IC50 5.0 nM | -9.39 | 512.4 | 2.01 | none |
| Danicopan (PubChem) | reference drug | -9.21 | 580.4 | 3.74 | none |
| Metformin | negative control | -4.64 | 129.2 | -1.24 | none |

Three readings are honest and one is not. First, separation from the negative control works: every factor D ligand docks between -9.21 and -9.91, well clear of metformin at -4.64. Second, the self-control fails quietly: danicopan docked from its ChEMBL representation scored -9.91, while the same drug from PubChem scored -9.21, a 0.70 kcal/mol gap for one molecule under one protocol, most plausibly from representation or stereochemistry handling in ligand preparation. Third, because that self-gap exceeds the 0.15-0.55 kcal/mol separating the genuine leads from the ChEMBL danicopan score, no lead can be said to beat danicopan. The dishonest reading would be "CHEMBL3678944 beats danicopan." The honest claim template is: "Three factor D leads docked within noise of danicopan at 5NB7, and danicopan disagreed with itself by 0.70 kcal/mol; ranking needs a same-source control."

## 4. Discussion

The reframe is that database representation is part of the method. Two records of one approved drug, identical in weight and logP, produced scores far enough apart to manufacture a false winner if only one had been docked. Rediscovery of the query drug in the lead list is usually reported as a pipeline success; here it is more valuable as a calibration failure, because it prices the noise inside this exact run instead of borrowing a generic ±1-2 kcal/mol figure. Two correctable choices follow. First, benchmark reports should dock the reference drug from every source the leads come from, and state the self-gap beside every claimed margin. Second, leads separated by less than the self-gap should be reported as tied. Factor D selectivity and the infection warnings that accompany complement inhibition remain invisible to docking either way [1].

Testable hypotheses: (i) harmonising stereochemistry and protonation between the two danicopan records collapses the 0.70 kcal/mol self-gap; (ii) in a single-format factor D protease assay, the three leads and danicopan separate by recorded potency, not docked order; (iii) in an alternative-pathway haemolysis assay, none of the leads outperforms danicopan at equal concentration. An 8-12-week validation path for a university biochemistry laboratory: weeks 1-3, establish a factor D activity assay with danicopan control; weeks 4-7, dose-response for the leads; weeks 8-10, selectivity counter-screen against related serine proteases; weeks 11-12, write up with the self-gap stated. Only a compound separating from danicopan in the same assay earns further work.

## 5. Limitations

1. One inhibitor-bound factor D conformation (5NB7, 1.33 Å); the self-inhibited resting state was not modelled.
2. Danicopan disagreed with itself by 0.70 kcal/mol across database representations; all lead margins are smaller than that self-gap.
3. Recorded IC50 values (3.0-5.0 nM) come from source assays whose formats were not re-audited here.
4. Selectivity, complement function, infection risk and pharmacokinetics cannot be inferred from docking.
5. No laboratory data of any kind were generated; nothing here is evidence of factor D inhibition, complement blockade or safety.
6. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses complement; that gap is named, not filled.

## 6. Conclusion

At an audited factor D centre, three leads docked within noise of danicopan, clear of the negative control, while danicopan itself scored 0.70 kcal/mol apart from two sources. The control, not the leads, is the result. Docking is triage, not proof; the protease assay, with a same-source control, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission. **Exact change:** require publicly funded computational drug reports to dock the reference drug from the same database as the leads and to publish the self-gap beside every claimed margin. **Reversal condition:** if independent audits show same-source controls are routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients with rare diseases like PNH are harmed when a representation artefact is sold as a better drug and scarce laboratory resources follow it. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for complement policy, and no classical authority addressed factor D). Honest self-controls are how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Iptacopan and danicopan for paroxysmal nocturnal hemoglobinuria. 2024;30(6):618-623. doi:10.18553/jmcp.2024.30.6.618. PMID: 38824627.
2. US Food and Drug Administration. Voydeya (danicopan) approval, 29 March 2024, as add-on therapy to ravulizumab or eculizumab for extravascular haemolysis in adults with PNH. Accessed 31 December 2026.
3. Lorthiois E, et al. Discovery of Highly Potent and Selective Small-Molecule Reversible Factor D Inhibitors Demonstrating Alternative Complement Pathway Inhibition in Vivo. *J Med Chem*. 2017;60:5717-5735. doi:10.1021/acs.jmedchem.7b00425. PMID: 28621538.
4. RCSB Protein Data Bank. 5NB7: Complement factor D (1.33 Å). Accessed 31 December 2026.
5. UniProt P00746 (human complement factor D); ChEMBL target CHEMBL2176771 (complement factor D, Homo sapiens) — verified live 31 December 2026.
6. PubChem compound records: danicopan CID 118323590; metformin CID 4091. Accessed 31 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on chain-A 8NQ in 5NB7 and both danicopan dockings, are retained in the project workspace (`hidden_files/dock-HP-278-2026-12-31.json`, `health-papers-agent/extra-HP-278.json`) and are available from the author on request. No new experimental data were generated.
