# A Wrong-Target Drug Outscores Every Lead: Brensocatib, Alvelestat and Pipeline Leads at Dipeptidyl Peptidase 1 (6IC6)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 29 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Brensocatib, a reversible dipeptidyl peptidase 1 (DPP1, cathepsin C) inhibitor, was approved by the U.S. Food and Drug Administration in August 2025 as the first treatment for non-cystic fibrosis bronchiectasis. We asked whether a standard automated docking pipeline can benchmark DPP1 ligands against brensocatib. Identity audit passed: UniProt P53634 (human dipeptidyl peptidase 1), ChEMBL CHEMBL2252 (dipeptidyl peptidase 1, single protein). The benchmark used PDB 6IC6, the 1.90 Å human cathepsin C complex with a cyclopropyl peptidyl nitrile inhibitor, centred on that inhibitor (H9B, chain B), with glycan residues excluded from centre selection. Docking gave alvelestat, a neutrophil elastase inhibitor with no DPP1 indication, −8.29 kcal/mol, ahead of pipeline leads CHEMBL3936580 −8.10, CHEMBL3261927 −7.48, CHEMBL3261926 −7.02 and CHEMBL4561264 −6.87, while brensocatib itself scored −5.91 and metformin −5.08 as negative control. A wrong-target drug winning the table, and the approved drug scoring near the negative control, show this protocol cannot rank DPP1 potency; brensocatib's nitrile warhead chemistry is invisible to non-covalent docking. The claim would be refuted if a single-format DPP1 enzyme assay reproduced the docked order, with alvelestat inhibiting DPP1 ahead of the leads and brensocatib weakest.

**Keywords:** dipeptidyl peptidase 1; cathepsin C; CTSC; brensocatib; bronchiectasis; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

Dipeptidyl peptidase 1 (DPP1, cathepsin C) is a lysosomal cysteine protease that activates neutrophil serine proteases — neutrophil elastase, proteinase 3 and cathepsin G — during neutrophil maturation in the bone marrow. Brensocatib is a small-molecule, oral, once-daily, competitive and reversible DPP1 inhibitor; on 12 August 2025 the U.S. Food and Drug Administration approved it (10 mg and 25 mg) for non-cystic fibrosis bronchiectasis in adults and children 12 years and older, the first and only approved treatment for that disease, based on the Phase 3 ASPEN and Phase 2 WILLOW studies [1]. Brensocatib carries a nitrile warhead, a chemotype used in cysteine protease inhibitors to engage the catalytic cysteine reversibly; standard non-covalent docking has no term for that interaction. Alvelestat, by contrast, is an investigational neutrophil elastase inhibitor — a downstream protease that DPP1 activates — with no DPP1 indication; it is included here deliberately as a wrong-target control, the kind of large protease inhibitor that size-driven scoring tends to reward. A pipeline that reports new DPP1 leads therefore owes a benchmark against brensocatib, against a wrong-target protease inhibitor, and against a negative control.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark DPP1 ligands against brensocatib well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one inhibitor-bound structure; they cannot establish DPP1 inhibition, neutrophil serine protease suppression, exacerbation reduction, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 29 December 2026 plus the computation below. Every reference was verified against its RCSB or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing cathepsin C or bronchiectasis pharmacology; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 29 December 2026 with target "Dipeptidyl peptidase 1 (CTSC)" and query compound brensocatib (PubChem CID 118253852). Identity audit passed. UniProt resolved to P53634, human dipeptidyl peptidase 1. ChEMBL target CHEMBL2252 was verified live as the single-protein target "Dipeptidyl peptidase 1", *Homo sapiens*. Thirty bioactivities were retrieved and 25 leads ranked. The top distinct leads were CHEMBL4561264 (similarity to brensocatib 0.402, ChEMBL-recorded IC50 0.3981 nM), CHEMBL3261926 (0.362, IC50 0.7943 nM), CHEMBL3936580 (0.386, IC50 0.2512 nM) and CHEMBL3261927 (0.352, IC50 0.7943 nM). Those recorded values are ChEMBL assay records, not measurements made here, and their assay formats were not re-audited; sub-nanomolar recorded values in particular should be read as source-assay claims. The pipeline's own docking at PDB 4OEL gave CHEMBL3261927 −8.41, CHEMBL3936580 −7.93, CHEMBL3261926 −7.63, CHEMBL4561264 −7.22 and brensocatib −6.05 kcal/mol — brensocatib last among DPP1 ligands there as well. A first pipeline attempt was interrupted by a runtime restart before saving; the run was repeated and completed, and only the completed run is reported.

### 2.3 Benchmark re-dock with controls

Structure 6IC6 is human cathepsin C in complex with a cyclopropyl peptidyl nitrile inhibitor at 1.90 Å [2]. HETATM audit: the file contains the nitrile inhibitor (H9B, chain B, 28 atoms) and glycan residues (NAG, MAN, BMA) on chains A, B and D. The grid centre (11.98, −15.62, −22.41) is the chain-B H9B centroid; the glycans were excluded from centre selection — centring on a glycan would have benchmarked a glycosylation site, not the catalytic pocket. Compounds: the four pipeline leads above; brensocatib (CID 118253852), the approved query drug; alvelestat (CID 46861623), a neutrophil elastase inhibitor as wrong-target control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert. Alvelestat is the largest compound in the table (MW 545.5).

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid conformation crystallised with a nitrile inhibitor, and non-covalent docking cannot score nitrile engagement of the catalytic cysteine, chloride dependence of cathepsin C, lysosomal pH, or the exclusion domain's restriction of substrate access. Selectivity over other cathepsins, neutrophil serine protease suppression in marrow, and clinical exacerbation benefit are unmodelled. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| Alvelestat | wrong-target control (neutrophil elastase inhibitor) | −8.29 | 545.5 | 3.29 | none |
| CHEMBL3936580 | pipeline lead, similarity 0.386, recorded IC50 0.2512 nM | −8.10 | 418.5 | 1.93 | none |
| CHEMBL3261927 | pipeline lead, similarity 0.352, recorded IC50 0.7943 nM | −7.48 | 427.5 | 1.82 | none |
| CHEMBL3261926 | pipeline lead, similarity 0.362, recorded IC50 0.7943 nM | −7.02 | 374.4 | 2.28 | none |
| CHEMBL4561264 | pipeline lead, similarity 0.402, recorded IC50 0.3981 nM | −6.87 | 390.5 | 2.87 | none |
| Brensocatib | approved DPP1 inhibitor (query) | −5.91 | 420.5 | 1.73 | none |
| Metformin | negative control | −5.08 | 129.2 | −1.24 | none |

Three readings are honest and one is not. First, the coarse separation from metformin works for the leads, but only just for the approved drug: brensocatib at −5.91 sits 0.83 kcal/mol from the negative control, inside Vina noise. Second, the internal order is wrong in both directions. Alvelestat, which has no DPP1 indication, wins the table at −8.29, ahead of every recorded sub-nanomolar DPP1 lead; it is also the largest molecule present, consistent with size-driven scoring. Brensocatib, the drug that actually works in patients, scores last among DPP1 ligands at both structures tested (6IC6 and 4OEL). A protocol that ranks a wrong-target drug first and the approved drug last cannot rank the middle rows. Third, the leads' recorded sub-nanomolar values and their mid-table scores cannot both be read at face value without an assay; nitrile-warhead chemistry, which several DPP1 chemotypes share with brensocatib, is exactly what this protocol cannot see. The dishonest reading would be "CHEMBL3936580 beats brensocatib by 2.19 kcal/mol and is therefore the better bronchiectasis drug." The honest claim template is: "Recorded DPP1 ligands docked ahead of brensocatib at 6IC6 under a protocol that also placed a wrong-target elastase inhibitor first; DPP1 inhibition is untested here."

## 4. Discussion

The reframe is that alvelestat's win and brensocatib's loss are the same finding. Non-covalent Vina rewards buried hydrophobic surface, so a large elastase inhibitor fills the cathepsin C pocket on paper, while brensocatib's potency depends in part on nitrile chemistry at the catalytic cysteine that the scoring function does not contain. Neither score is evidence about DPP1 inhibition in a neutrophil precursor. This matters because DPP1 is now a clinically validated target with an approved drug: the bar for a computational claim is no longer "docks better than an investigational reference" but "explains why it would beat a drug that reduced exacerbations in ASPEN." Docking alone cannot clear that bar, and a table where the approved drug trails the negative-control neighbourhood should be read as a protocol failure, not a lead discovery. DPP1 development does not fail for lack of sub-nanomolar enzyme inhibitors — the recorded values here are already sub-nanomolar — it depends on selectivity over other cathepsins, marrow exposure during neutrophil maturation, and long-term safety of suppressing neutrophil serine proteases. Two correctable choices contribute to the flat result. First, every protease benchmark should include a wrong-target protease inhibitor control, so size-driven wins are visible. Second, nitrile-warhead references should be flagged as unscored by non-covalent docking wherever their scores are printed.

Testable hypotheses: (i) in a single-format DPP1 enzyme assay, brensocatib inhibits DPP1 potently while alvelestat shows no meaningful DPP1 inhibition at matched concentrations, reversing the docked order; (ii) the four leads inhibit DPP1 in the nanomolar range or weaker, not at their recorded sub-nanomolar values, once assay format is standardised; (iii) lead potency depends on pre-incubation time, consistent with nitrile engagement docking cannot see. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish a fluorogenic DPP1 assay with brensocatib and alvelestat controls; weeks 4–7, dose–response for the four leads with and without pre-incubation; weeks 8–10, cathepsin B/L/S counter-screens; weeks 11–12, write up with the wrong-target control stated in the abstract. Only a selective DPP1 inhibitor earns further work.

## 5. Limitations

1. A wrong-target elastase inhibitor outscores every DPP1 lead; the protocol's fine ranking is not credible.
2. Brensocatib scores near the negative control at two structures; its nitrile-warhead chemistry is unscored by non-covalent docking.
3. One rigid cathepsin C conformation (6IC6, 1.90 Å) crystallised with a nitrile inhibitor; chloride dependence and lysosomal pH are unmodelled.
4. Raw Vina scores favour large molecules; alvelestat (MW 545.5) is the largest compound in the table.
5. Recorded ChEMBL values (0.2512–0.7943 nM) come from source assays whose formats were not re-audited here.
6. Selectivity over other cathepsins and neutrophil serine protease suppression cannot be inferred from docking.
7. A first pipeline attempt was interrupted by a runtime restart and repeated; only the completed run is reported.
8. No laboratory data of any kind were generated; nothing here is evidence of DPP1 inhibition, efficacy or safety.
9. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses cathepsin C; that gap is named, not filled.

## 6. Conclusion

At an audited DPP1 centre, a wrong-target elastase inhibitor outscored every lead while approved brensocatib scored near the negative control. That double failure is the yardstick every claim from this protocol must clear. Docking is triage, not proof; the DPP1 enzyme assay, with its wrong-target control, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to include a wrong-target control compound from a related target family, and to flag reference drugs whose warhead chemistry is unscored by the docking protocol used. **Reversal condition:** if independent audits show wrong-target controls are routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients with bronchiectasis, who now have one approved therapy, are harmed when size-driven docking tables divert scarce laboratory resources from selective, testable DPP1 inhibitors. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for protease policy, and no classical authority addressed cathepsin C). Honest control reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. U.S. Food and Drug Administration / Insmed. FDA approves BRINSUPRI (brensocatib) as the first and only treatment for non-cystic fibrosis bronchiectasis. Press release, 12 August 2025; prescribing information revised 08/2025 (DPP1 inhibitor, 10 mg or 25 mg once daily, patients 12 years and older).
2. Korkmaz B, Lesner A, Wysocka M, Gieldon A, Hakansson M, Gauthier F, et al. Structure-based design and in vivo anti-arthritic activity evaluation of a potent dipeptidyl cyclopropyl nitrile inhibitor of cathepsin C. *Biochem Pharmacol*. 2019. PDB 6IC6: human cathepsin C in complex with cyclopropyl peptidyl nitrile inhibitor 1 (1.90 Å).
3. RCSB Protein Data Bank. 6IC6: Human cathepsin-C in complex with cyclopropyl peptidyl nitrile inhibitor 1 (1.90 Å). Accessed 29 December 2026.
4. UniProt P53634 (human dipeptidyl peptidase 1); ChEMBL target CHEMBL2252 (dipeptidyl peptidase 1) — verified live 29 December 2026.
5. PubChem compound records: brensocatib CID 118253852; alvelestat CID 46861623; metformin CID 4091. Accessed 29 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on chain-B H9B with glycan exclusion in 6IC6, are retained in the project workspace (`hidden_files/dock-HP-280-2026-12-29.json`, `health-papers-agent/extra-HP-280.json`) and are available from the author on request. No new experimental data were generated.
