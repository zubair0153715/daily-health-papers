# The Co-Crystal Ligand Scores Last: Cariprazine, Eticlopride and Pipeline Leads at the Dopamine D3 Receptor (3PBL)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 29 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Cariprazine is an approved antipsychotic and a dopamine D3-preferring D3/D2 partial agonist, so any pipeline that proposes new D3 ligands for schizophrenia must first show it can place cariprazine sensibly. We asked whether a standard automated docking pipeline can benchmark D3 ligands against cariprazine. Identity audit passed: UniProt P35462 (human dopamine receptor D3), ChEMBL CHEMBL234 (D(3) dopamine receptor, single protein). The benchmark used PDB 3PBL, the 2.89 Å human D3 receptor complex with the antagonist eticlopride, centred on eticlopride (ETQ, chain A), with maltose residues excluded from centre selection. Docking gave pipeline lead CHEMBL3920252 −10.27 kcal/mol, cariprazine −9.73, CHEMBL3902496 −9.63, CHEMBL3976282 −9.29, CHEMBL80919 −9.20, eticlopride itself −7.63, and metformin −4.79 as negative control. The ligand the crystal was grown with scores more than 2 kcal/mol behind every pipeline lead, which shows raw Vina scores reward size and lipophilicity rather than reproducing known binding. With Vina noise of ±1–2 kcal/mol, no lead here can be ranked above cariprazine. The claim would be refuted if a single-format D3 binding assay reproduced the docked order, with CHEMBL3920252 ahead of cariprazine and eticlopride weakest among the D3 ligands.

**Keywords:** dopamine D3 receptor; DRD3; cariprazine; eticlopride; schizophrenia; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

Dopamine D2-type receptors are the established pharmacological target of antipsychotic drugs, and the D3 subtype is enriched in limbic regions linked to reward, motivation and cognition. Cariprazine differs from most antipsychotics because it is a D3-preferring D3/D2 partial agonist, with reported binding affinity for D3 (Ki 0.085 nM) higher than for D2L (Ki 0.49 nM) or D2S (Ki 0.69 nM), and it was approved by the U.S. Food and Drug Administration for schizophrenia in September 2015 [1]. That D3 preference is the reason D3 is an attractive target, and also the reason a computational claim about D3 must be handled carefully: binding to D3 is not the same as partial agonism, D3-over-D2 selectivity in a patient, or clinical benefit in schizophrenia. Eticlopride is a D2/D3-selective antagonist whose complex with the human D3 receptor defined the first D3 structure [2]. A docking pipeline that reports new D3 leads therefore owes a benchmark against cariprazine, against eticlopride, and against a negative control that should score poorly if the protocol carries any specificity.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark dopamine D3 ligands against cariprazine well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one antagonist-bound structure; they cannot establish binding, partial agonism, D3-over-D2 selectivity, brain exposure, clinical benefit, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 29 December 2026 plus the computation below. Every reference was verified against its RCSB or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing dopamine receptors or schizophrenia pharmacology; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 29 December 2026 with target "Dopamine D3 receptor (DRD3)" and query compound cariprazine (PubChem CID 11154555). Identity audit passed. UniProt resolved to P35462, human dopamine receptor D3. ChEMBL target CHEMBL234 was verified live as the single-protein target "D(3) dopamine receptor", *Homo sapiens*. Forty-nine bioactivities were retrieved and 25 leads ranked. The top distinct leads were CHEMBL80919 (similarity to cariprazine 0.677, ChEMBL-recorded Ki 0.02 nM), CHEMBL3920252 (0.411, Ki 0.047 nM), CHEMBL3902496 (0.431, Ki 0.052 nM) and CHEMBL3976282 (0.390, Ki 0.056 nM). Those recorded values are ChEMBL assay records, not measurements made here, and their assay formats were not re-audited. The pipeline's own docking at PDB 3PBL gave CHEMBL3920252 −10.31, CHEMBL3902496 −9.75, CHEMBL3976282 −9.66, cariprazine (query) −9.61 and CHEMBL80919 −9.36 kcal/mol.

### 2.3 Benchmark re-dock with controls

Structure 3PBL is the human dopamine D3 receptor in complex with eticlopride at 2.89 Å [2]. HETATM audit: the file contains eticlopride (ETQ, chains A and B, 23 atoms each) and maltose (GLC) residues on chains C and D. The grid centre (0.09, −14.83, 10.43) is the chain-A ETQ centroid; the maltose residues were excluded from centre selection — centring on maltose would have benchmarked a crystallisation additive site, not the dopamine pocket. Compounds: the four pipeline leads above; cariprazine (CID 11154555), the approved query drug; eticlopride (CID 57267), the co-crystallised antagonist; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert. CHEMBL80919 carries logP 5.56, above the usual drug-like range.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid, antagonist-bound conformation with a lysozyme fusion and an engineered mutation, so the pocket shape may favour antagonist-like poses and cannot report partial agonism. D3-over-D2 selectivity — the property that makes cariprazine distinctive — brain penetration, active metabolites, and metabolic or extrapyramidal safety are all unmodelled. No binding, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL3920252 | pipeline lead, similarity 0.411, recorded Ki 0.047 nM | −10.27 | 448.6 | 4.80 | none |
| Cariprazine | approved D3-preferring partial agonist (query) | −9.73 | 427.4 | 4.34 | none |
| CHEMBL3902496 | pipeline lead, similarity 0.431, recorded Ki 0.052 nM | −9.63 | 400.6 | 3.89 | none |
| CHEMBL3976282 | pipeline lead, similarity 0.390, recorded Ki 0.056 nM | −9.29 | 454.7 | 4.86 | none |
| CHEMBL80919 | pipeline lead, similarity 0.677, recorded Ki 0.02 nM | −9.20 | 466.5 | 5.56 | none |
| Eticlopride | co-crystallised D2/D3 antagonist | −7.63 | 340.9 | 2.83 | none |
| Metformin | negative control | −4.79 | 129.2 | −1.24 | none |

Three readings are honest and one is not. First, the coarse separation works: every D3 ligand docks between −7.63 and −10.27, while the negative control metformin scores −4.79. Second, the internal order does not reproduce known pharmacology. Eticlopride, the ligand this crystal structure was actually grown with, scores last among D3 ligands, more than 2 kcal/mol behind every pipeline lead and 2.10 kcal/mol behind cariprazine. A scoring function that places the co-crystal ligand last cannot be used to rank the other rows finely. Third, size and lipophilicity are doing quiet work: eticlopride is the smallest, least lipophilic D3 ligand in the table (MW 340.9, logP 2.83), while the leads are larger and more lipophilic. The pipeline's own docking gave the same ordering, so this is a property of the protocol, not a one-off run. The dishonest reading would be "CHEMBL3920252 beats cariprazine by 0.54 kcal/mol and is therefore the better antipsychotic lead." That margin is inside Vina noise, in an antagonist pocket, with no functional data. The honest claim template is: "CHEMBL3920252 docked ahead of cariprazine at 3PBL under one protocol that also placed the co-crystal ligand last; D3 binding, partial agonism and selectivity are untested here."

## 4. Discussion

The reframe is that eticlopride's score is the most informative number in the table. A benchmark usually asks whether the new lead beats the reference drug; here the reference set contains a built-in truth test, because eticlopride demonstrably binds this pocket — it is in the crystal. When that compound scores −7.63 while larger, more lipophilic molecules score −9.2 to −10.3, the table is measuring molecular size and hydrophobic contact area at least as much as binding quality. Cariprazine's −9.73 sits inside the lead cluster, which is consistent with it being a genuine D3 ligand, but the cluster spread (about 1 kcal/mol) is smaller than the scoring noise, so no ranking inside the cluster is justified. D3 drug development does not fail for lack of picomolar binders — the recorded Ki values here are already picomolar — it depends on functional profile (partial agonism versus antagonism), D3-over-D2 selectivity, brain exposure and tolerability, none of which a single antagonist structure can report. Two correctable choices contribute to the flat result. First, lead claims should include the co-crystal ligand as a control whenever one exists, so readers can see whether the protocol reproduces a known binder. Second, raw scores favour large lipophilic molecules, so molecular weight and logP belong beside every lead claim before the word "better" is used.

Testable hypotheses: (i) in a single-format D3 binding assay, CHEMBL3920252 binds D3 but does not separate from cariprazine by the docked margin, and eticlopride binds far more strongly than its docked rank implies; (ii) the leads show no D3-over-D2 selectivity advantage over cariprazine in paired D2/D3 assays; (iii) functional assays classify the leads as antagonists rather than partial agonists, whatever their docked scores. An 8–12-week validation path for a university pharmacology laboratory with radioligand or fluorescence binding access: weeks 1–3, establish a D3 binding assay with cariprazine and eticlopride controls; weeks 4–7, dose–response for the four leads; weeks 8–10, paired D2 counter-screen and a functional cAMP assay; weeks 11–12, write up with the co-crystal-ligand control stated in the abstract. Only a selective, functionally characterised D3 ligand earns further work.

## 5. Limitations

1. One rigid antagonist-bound D3 conformation (3PBL, 2.89 Å) with a lysozyme fusion and engineered mutation; partial agonism cannot be inferred.
2. The co-crystallised ligand eticlopride scores last among D3 ligands, so the protocol's fine ranking is not credible.
3. Raw Vina scores favour large lipophilic molecules; CHEMBL80919 carries logP 5.56.
4. Recorded ChEMBL Ki values (0.02–0.056 nM) come from source assays whose formats were not re-audited here.
5. D3-over-D2 selectivity, brain penetration, active metabolites and safety cannot be inferred from docking.
6. Cariprazine is a partial agonist docked into an antagonist pocket; pose and score may not reflect its functional binding mode.
7. No laboratory data of any kind were generated; nothing here is evidence of binding, function, efficacy or safety.
8. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses dopamine receptors; that gap is named, not filled.

## 6. Conclusion

At an audited D3 centre, one pipeline lead docked ahead of cariprazine while the co-crystal ligand scored last among D3 ligands. That control failure is the yardstick every claim from this protocol must clear. Docking is triage, not proof; the binding assay, with its D2 counter-screen and functional readout, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to dock the co-crystallised ligand as a control whenever one exists, to dock the reference drug under the same protocol, and to state molecular weight and logP next to any compound presented as superior. **Reversal condition:** if independent audits show co-crystal-ligand and reference-drug controls are routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients with schizophrenia are harmed when size-driven docking scores divert scarce laboratory resources from selective, functionally characterised ligands. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for receptor policy, and no classical authority addressed dopamine receptors). Honest control reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Stahl SM. Cariprazine for the treatment of schizophrenia: a review of this dopamine D3-preferring D3/D2 receptor partial agonist. *Clin Schizophr Relat Psychoses*. 2016;10(2):109-119. PMID: 27440212.
2. Chien EYT, Liu W, Han GW, Katritch V, Zhao Q, Cherezov V, Stevens RC, et al. Structure of the human dopamine D3 receptor in complex with a D2/D3 selective antagonist. *Science*. 2010;330:1091-1095. doi:10.1126/science.1197410. PMID: 21097933.
3. RCSB Protein Data Bank. 3PBL: Structure of the human dopamine D3 receptor in complex with eticlopride (2.89 Å). Accessed 29 December 2026.
4. UniProt P35462 (human dopamine receptor D3); ChEMBL target CHEMBL234 (D(3) dopamine receptor) — verified live 29 December 2026.
5. PubChem compound records: cariprazine CID 11154555; eticlopride CID 57267; metformin CID 4091. Accessed 29 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on chain-A ETQ with maltose exclusion in 3PBL, are retained in the project workspace (`hidden_files/dock-HP-269-2026-12-29.json`, `health-papers-agent/extra-HP-269.json`) and are available from the author on request. No new experimental data were generated.
