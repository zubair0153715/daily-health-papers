# The Same Molecule Scores 0.58 kcal/mol Apart From Itself: Pimavanserin, Risperidone and a Pipeline Lead Within Noise at the Serotonin 5-HT2A Receptor (7WC8)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 24 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

The serotonin 5-HT2A receptor (HTR2A) is the target of pimavanserin, an approved inverse agonist for Parkinson's disease psychosis that avoids dopamine-receptor blockade. We asked whether a standard automated docking pipeline can benchmark 5-HT2A ligands against pimavanserin. Identity audit passed: UniProt P28223 (human HTR2A), ChEMBL CHEMBL224 (component P28223), and PDB 7WC8 (2.45 Å), the 5-HT2A receptor in complex with lumateperone, with the grid centre audited on lumateperone (92S) and cholesterol and oleate lipids excluded. Pipeline docking first failed on receptor parsing and was repeated with a charge-blanked receptor preparation. Docking gave risperidone −11.24 kcal/mol, the pipeline lead CHEMBL5414080 −11.21, lumateperone −11.08, ketanserin −10.74, pimavanserin −10.41 and −10.39 in duplicate, serotonin −6.73 and metformin −4.85 as negative control. CHEMBL2111101, which is pimavanserin itself under a ChEMBL identifier, scored −9.83 — the same molecule 0.58 kcal/mol from itself, a direct measure of protocol noise in this run. All antagonist and inverse-agonist scores therefore sit within Vina's ±1–2 kcal/mol noise, and a single antagonist-bound structure cannot show inverse agonism, 5-HT2C selectivity, or the motor safety that decides pimavanserin's clinical value. The next step is a functional 5-HT2A assay, not a larger screen. The claim would be refuted if a single-format 5-HT2A binding and functional assay showed CHEMBL5414080 matching pimavanserin's inverse agonism while risperidone and lumateperone were inactive, reversing the docked order.

**Keywords:** 5-HT2A receptor; HTR2A; pimavanserin; risperidone; lumateperone; ketanserin; inverse agonist; molecular docking; AutoDock Vina

---

## 1. Introduction

Psychosis in Parkinson's disease presents a pharmacological trap: dopamine-receptor blockade, the usual antipsychotic mechanism, worsens motor symptoms. Pimavanserin was developed to escape that trap as a selective serotonin 5-HT2A inverse agonist without dopamine-receptor activity, and a randomised placebo-controlled phase 3 trial showed benefit in Parkinson's disease psychosis [1], following earlier characterisation as a 5-HT2A inverse agonist [2]. Its value is therefore functional and selective — inverse agonism at 5-HT2A, sparing dopamine receptors — not merely occupancy of the 5-HT2A pocket. Risperidone and lumateperone, by contrast, are approved antipsychotics with broader receptor profiles that include 5-HT2A antagonism. A docking pipeline that reports a new 5-HT2A lead owes a comparison against these drugs under one protocol, and honesty about what a single structure cannot show.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark 5-HT2A ligands against pimavanserin well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, inverse agonism, selectivity, efficacy, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 24 December 2026 plus the computation below. Every reference was verified against its Europe PMC or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing serotonin receptors; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 24 December 2026 with target "5-hydroxytryptamine receptor 2A (HTR2A)" and query compound pimavanserin (PubChem CID 10071196). Identity audit passed: UniProt P28223 (human HTR2A), ChEMBL CHEMBL224 verified live with component P28223, 51 bioactivities retrieved, 26 leads ranked. The top non-query lead, CHEMBL2111101 at similarity 1.0, is pimavanserin itself; the next lead, CHEMBL5414080, has similarity 0.588. Pipeline docking selected PDB 7WC8 but every ligand failed with "pdb parse failed", the known charge-annotation failure of the receptor preparation. The benchmark below was therefore run with the series' lenient charge-blanked receptor preparation, which blanks the PDB charge field before parsing and preserves coordinates; protocol otherwise identical.

### 2.3 Benchmark re-dock with class controls

Structure 7WC8 is the human serotonin 2A receptor in complex with lumateperone (2.45 Å). HETATM audit: lumateperone 92S (29 atoms, chain A) is the drug site; the file also contains cholesterol (CLR) and oleate (OLC) lipids, a detergent-like 1PE, PEG and magnesium, all excluded from centre selection by the pipeline's lipid and junk lists. The grid centre (−28.20, −12.86, 143.16) is the 92S centroid. Compounds: pimavanserin (query, docked twice, plus CHEMBL2111101 as the same molecule under its ChEMBL identifier); pipeline lead CHEMBL5414080; risperidone (CID 5073) and lumateperone (CID 21302490), approved antipsychotics; ketanserin (CID 3822), a 5-HT2A antagonist tool compound; serotonin (CID 5202), the endogenous agonist; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise, and this run measures part of that noise directly: pimavanserin docked as the query scored −10.41 and −10.39, while the same molecule as CHEMBL2111101 scored −9.83. The receptor is one rigid, lumateperone-bound conformation with a fusion partner, lipids and waters removed; membrane, G-protein coupling, constitutive activity and the inverse-agonist functional state are unmodelled. Selectivity over 5-HT2C and dopamine receptors, the clinical point of pimavanserin [1,2], is invisible to a single-structure dock. No binding, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| Risperidone | approved antipsychotic | −11.24 | 410.5 | 3.59 | none |
| CHEMBL5414080 | pipeline lead, similarity 0.588 | −11.21 | 411.5 | 3.96 | none |
| Lumateperone | approved antipsychotic; co-crystallised ligand | −11.08 | 393.5 | 3.92 | none |
| Ketanserin | 5-HT2A antagonist tool | −10.74 | 395.4 | 2.42 | none |
| Pimavanserin | approved 5-HT2A inverse agonist (query, twice) | −10.41 / −10.39 | 427.6 | 4.67 | none |
| CHEMBL2111101 | pimavanserin itself, ChEMBL identifier | −9.83 | 427.6 | 4.67 | none |
| Serotonin | endogenous agonist | −6.73 | 176.2 | 1.37 | none |
| Metformin | negative control | −4.85 | 129.2 | −1.24 | none |

The headline is the self-comparison. Pimavanserin as query reproduces tightly (−10.41, −10.39), but pimavanserin as CHEMBL2111101 scores −9.83: identical connectivity, identical descriptors, 0.58 kcal/mol apart, because ligand preparation from a differently written SMILES string produced a different starting conformer. Any ranking gap smaller than that in this table is protocol noise by direct demonstration, not by textbook citation. On that yardstick, risperidone (−11.24), the pipeline lead CHEMBL5414080 (−11.21), lumateperone (−11.08) and ketanserin (−10.74) are indistinguishable from each other and from pimavanserin; the lead's apparent 0.80 kcal/mol edge over pimavanserin is inside the demonstrated self-noise plus Vina's usual ±1–2 kcal/mol band. What docking does show is coarse separation: the large lipophilic antagonists and inverse agonist (−9.83 to −11.24) separate from the small endogenous agonist serotonin (−6.73), as expected from size alone. It does not show that the lead is an inverse agonist, that it spares dopamine receptors, or that it would help Parkinson's psychosis. The honest claim template is: "CHEMBL5414080 docked within noise of pimavanserin, risperidone and lumateperone at 7WC8; function and selectivity are untested."

## 4. Discussion

The reframe is that this benchmark's most useful number is its internal replicate. Series papers usually cite Vina noise from the literature; here the pipeline accidentally docked the reference drug three times under two names and measured a 0.58 kcal/mol spread for the same molecule in the same box. That spread should be printed next to every lead claim from this protocol, because it converts an abstract warning into a run-specific yardstick. It also exposes a deduplication defect: a lead list whose top entry is the query drug itself, at similarity 1.0, has not generated a lead at that rank, and similarity-1.0 entries should be labelled as replicates automatically. The remaining lead, CHEMBL5414080, is a genuine pimavanserin-like chemotype (similarity 0.588) and docks at the top of the table, but "top of a noise band shared with three approved drugs" is a reason to test it in a functional assay, not a reason to call it a candidate. Pimavanserin's clinical rationale [1,2] is inverse agonism without dopamine blockade; neither property is in this table.

Testable hypotheses: (i) in a 5-HT2A functional assay measuring constitutive activity, pimavanserin shows inverse agonism while CHEMBL5414080 shows antagonism, inverse agonism, or no activity — docking does not predict which; (ii) CHEMBL5414080 binds 5-HT2C and dopamine D2 receptors at concentrations similar to its 5-HT2A activity, unlike pimavanserin's selective profile; (iii) re-preparing all ligands from canonical SMILES with a fixed conformer protocol removes the 0.58 kcal/mol self-spread. An 8–12-week validation path for a university pharmacology laboratory: weeks 1–3, establish 5-HT2A binding with ketanserin and pimavanserin controls; weeks 4–7, functional assay for inverse agonism versus antagonism for the lead and comparators; weeks 8–10, 5-HT2C and D2 counter-screens; weeks 11–12, write up with the self-replicate noise stated in the abstract. Only a selective inverse agonist earns further work.

## 5. Limitations

1. One rigid lumateperone-bound conformation (7WC8, 2.45 Å) with fusion partner, membrane and G protein absent; functional state is unmodelled.
2. The same molecule scored 0.58 kcal/mol apart under two identifiers; gaps of that size in this table are demonstrated noise.
3. Inverse agonism, 5-HT2C/D2 selectivity and motor safety — pimavanserin's clinical rationale — cannot be inferred from docking.
4. Pipeline docking failed on receptor parsing; the lenient charge-blanked preparation was used and is stated openly.
5. The pipeline's top lead is pimavanserin itself; only CHEMBL5414080 is a distinct lead, of unverified purity and prior art.
6. No laboratory data of any kind were generated; nothing here is evidence of binding, function, selectivity, efficacy or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses 5-HT2A; that gap is named, not filled.

## 6. Conclusion

At an audited centre, with class controls in the table, pimavanserin, risperidone, lumateperone, ketanserin and the pipeline lead all dock within noise of each other — and pimavanserin docks 0.58 kcal/mol from itself. That self-spread is the yardstick every claim from this protocol must clear. Docking is triage, not proof; the functional assay decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to include the reference drug docked in duplicate under the same protocol, to label similarity-1.0 lead entries as replicates of the query, and to state the resulting self-spread next to any lead claim, so that a lead inside the protocol's own noise cannot be presented as superior. **Reversal condition:** if independent audits show duplicate reference docks and replicate labelling are routine, the requirement can be retired. The principle is *hifz al-'aql* (protection of intellect) alongside *hifz al-nafs* (protection of life): patients with Parkinson's psychosis, for whom the wrong receptor profile worsens movement [1], are harmed by inflated selectivity claims. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for neuropsychiatric policy, and no classical authority addressed 5-HT2A). Honest noise reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Cummings J, Isaacson S, Mills R, et al. Pimavanserin for patients with Parkinson's disease psychosis: a randomised, placebo-controlled phase 3 trial. *Lancet*. 2014. doi:10.1016/S0140-6736(13)62106-6. PMID: 24183563.
2. Meltzer HY, Mills R, Revell S, et al. Pimavanserin, a serotonin(2A) receptor inverse agonist, for the treatment of Parkinson's disease psychosis. *Neuropsychopharmacology*. 2010. doi:10.1038/npp.2009.176. PMID: 19907417.
3. RCSB Protein Data Bank. 7WC8: Crystal structure of serotonin 2A receptor in complex with lumateperone (2.45 Å). Accessed 24 December 2026.
4. UniProt P28223 (human 5-hydroxytryptamine receptor 2A); ChEMBL target CHEMBL224 (component P28223) — verified live 24 December 2026.
5. PubChem compound records: pimavanserin CID 10071196; risperidone CID 5073; lumateperone CID 21302490; ketanserin CID 3822; serotonin CID 5202; metformin CID 4091. Accessed 24 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on lumateperone 92S with lipid exclusion, are retained in the project workspace (`hidden_files/dock-HP-245-2026-12-24.json`, `dock-HP-245-2026-12-24-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
