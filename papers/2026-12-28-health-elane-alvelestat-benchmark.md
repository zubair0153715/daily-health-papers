# A Three-Kilocalorie Pose Gap: Alvelestat, Sivelestat and Pipeline Leads at Neutrophil Elastase (5A0B)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 28 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Neutrophil elastase (ELANE) is a serine protease released by activated neutrophils that degrades elastin and other matrix proteins in bronchiectasis and chronic obstructive pulmonary disease; alvelestat is an investigational, reversible elastase inhibitor and is not an approved therapy for these diseases. We asked whether a standard automated docking pipeline can benchmark elastase ligands against alvelestat. Identity audit passed: UniProt P08246 (human neutrophil elastase), ChEMBL CHEMBL248 (single-protein component P08246). The benchmark used PDB 5A0B, the 2.23 Å human neutrophil elastase complex with the dihydropyrimidone inhibitor BAY 85-8501, centred on the co-crystallised ligand (JJX, chain A), with glycan residues excluded from centre selection. Docking gave pipeline leads CHEMBL5661917 −10.24 and CHEMBL3617973 −10.11 kcal/mol, but their second poses fell to −7.24 and −7.40, a gap of about 3 kcal/mol within one run; alvelestat scored −8.56, sivelestat −7.59, a small recorded lead CHEMBL79428 −5.86, and metformin −4.62 as negative control, while CHEMBL543416 could not be docked because its structure has two fragments. The leads carry ChEMBL-recorded IC50 values of 0.024–0.065 nM, yet the pose discontinuity and Vina's ±1–2 kcal/mol noise mean the table cannot rank potency. The claim would be refuted if a single-format elastase assay reproduced the docked order, including the two top leads ahead of alvelestat, with sivelestat and metformin inactive at matched concentrations.

**Keywords:** neutrophil elastase; ELANE; alvelestat; sivelestat; bronchiectasis; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

Neutrophil elastase is stored in azurophil granules and released during neutrophil activation, where it cleaves elastin, collagen and other extracellular matrix proteins and can injure airway epithelium when antiprotease defences are overwhelmed. That biology makes it a long-standing target in bronchiectasis, chronic obstructive pulmonary disease and alpha-1 antitrypsin deficiency, and also a difficult one: the enzyme acts extracellularly, in protease-rich sputum, alongside proteinase 3 and cathepsin G, so selectivity and lung exposure matter as much as enzyme potency. Alvelestat (AZD9668, MPH966) is a reversible, selective small-molecule neutrophil elastase inhibitor developed for these indications; it remains investigational and no elastase inhibitor is an established approved therapy for bronchiectasis or COPD in most jurisdictions. Sivelestat is an earlier elastase inhibitor used in some settings for acute lung injury, with a different, reversible covalent mechanism. BAY 85-8501 is a potent dihydropyrimidone elastase inhibitor whose complex with human neutrophil elastase defines the structure used here [1]. A docking pipeline that reports new elastase leads therefore owes a benchmark against alvelestat, against sivelestat, and against a negative control that should score poorly if the protocol carries any specificity.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark neutrophil elastase ligands against alvelestat well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, enzyme inhibition, selectivity over proteinase 3 or cathepsin G, sputum stability, clinical benefit, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 28 December 2026 plus the computation below. Every reference was verified against its RCSB or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing neutrophil elastase or protease inhibition; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 28 December 2026 with target "Neutrophil elastase (ELANE)" and query compound alvelestat (PubChem CID 46861623). Identity audit passed. UniProt resolved to P08246, human neutrophil elastase. ChEMBL target CHEMBL248 was verified live as the single-protein target "Neutrophil elastase", *Homo sapiens*, with sole component P08246. Forty-six bioactivities were retrieved and 26 leads ranked. The top distinct leads were CHEMBL3617973 (similarity to alvelestat 0.278, ChEMBL-recorded IC50 0.065 nM), CHEMBL5661917 (0.235, IC50 0.024 nM), CHEMBL543416 (0.187, Ki 0.014 nM) and CHEMBL79428 (0.144, Ki 0.04266 nM). Those recorded values are ChEMBL assay records, not measurements made here, and their assay formats were not re-audited; picomolar recorded values in particular should be read as source-assay claims, not as facts established by this paper. The pipeline's own docking at PDB 8VK5 (1.56 Å) gave alvelestat −7.17, CHEMBL5661917 −6.11, CHEMBL3617973 −6.03 and CHEMBL79428 −5.46 kcal/mol, with CHEMBL543416 failing because its RDKit structure has two fragments.

### 2.3 Benchmark re-dock with controls

Structure 5A0B is human neutrophil elastase complexed with a dihydropyrimidone inhibitor (BAY 85-8501) at 2.23 Å [1]. HETATM audit: the file contains the co-crystallised ligand JJX (chain A, 40 atoms), a dimethyl sulfoxide molecule, and N-acetylglucosamine and fucose glycan residues on separate chains. The grid centre (−8.90, −3.35, 23.18) is the chain-A JJX centroid; the glycan residues and solvent were excluded from centre selection — centring on a glycan would have benchmarked a glycosylation site, not the catalytic pocket. Compounds: the four pipeline leads above; alvelestat (CID 46861623), the investigational query drug; sivelestat (CID 107706), an earlier elastase inhibitor; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert. CHEMBL5661917 carries logP 6.01, above the usual drug-like range, which matters for interpretation below.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid conformation crystallised with BAY 85-8501 itself, so the pocket shape may favour BAY 85-8501-like poses. Selectivity over proteinase 3 and cathepsin G — the distinction that decides whether an elastase inhibitor is usable in neutrophil-rich sputum — covalent versus reversible mechanism, oxidative inactivation in inflamed airways, and lung exposure are all unmodelled. No binding, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL5661917 | pipeline lead, similarity 0.235, recorded IC50 0.024 nM | −10.24 (2nd pose −7.24) | 464.4 | 6.01 | none |
| CHEMBL3617973 | pipeline lead, similarity 0.278, recorded IC50 0.065 nM | −10.11 (2nd pose −7.40) | 474.5 | 4.39 | none |
| Alvelestat | investigational elastase inhibitor (query) | −8.56 | 545.5 | 3.29 | none |
| Sivelestat | earlier elastase inhibitor | −7.59 | 434.5 | 2.25 | none |
| CHEMBL79428 | pipeline lead, similarity 0.144, recorded Ki 0.04266 nM | −5.86 | 219.2 | 2.15 | none |
| Metformin | negative control | −4.62 | 129.2 | −1.24 | none |
| CHEMBL543416 | pipeline lead, recorded Ki 0.014 nM | not docked (two fragments) | 458.0 | 0.81 | none |

Three readings are honest and one is not. First, the coarse separation works: every elastase inhibitor docked scores between −7.59 and −10.24, while the negative control metformin scores −4.62. Second, the headline lead scores are not stable. CHEMBL5661917 and CHEMBL3617973 each produce one pose near −10.2 and then fall about 3 kcal/mol to −7.24 and −7.40; a single outlier pose separated from the rest of its own pose set is not a potency ranking, and on the second poses both leads sit behind alvelestat and near sivelestat. Third, size and lipophilicity are doing quiet work: CHEMBL79428, the smallest lead (MW 219.2) with a recorded Ki in the same picomolar range as the others, docks last among inhibitors at −5.86, while the top lead carries logP 6.01. The pipeline's own docking at a different structure (8VK5) reversed the order entirely, with alvelestat ahead of every lead. The dishonest reading would be "CHEMBL5661917 beats alvelestat by 1.68 kcal/mol and is therefore the better elastase drug." The recorded picomolar IC50 is a reason to test that compound in an enzyme assay; an unstable docked margin is not evidence of superiority, selectivity, or safety. The honest claim template is: "CHEMBL5661917 and CHEMBL3617973 produced single outlier poses ahead of alvelestat at 5A0B and ordinary poses behind it; elastase inhibition and selectivity are untested here."

## 4. Discussion

The reframe is that this benchmark's most useful numbers are its second poses. A best-pose table hides them, and a reader shown only −10.24 and −10.11 would reasonably conclude the pipeline had found leads better than alvelestat. The pose sets say otherwise: two compounds found one favourable arrangement each that the sampler did not reproduce, in a pocket shaped by a different inhibitor, while alvelestat's three poses (−8.56, −8.25, −8.14) are tight. Reproducibility within a run is not accuracy, but irreproducibility is a warning that costs nothing to report. The structure dependence is equally plain: at 8VK5 the same compounds in the same protocol put alvelestat first. Elastase drug development does not fail for lack of picomolar enzyme inhibitors — the recorded values in this table are already picomolar — it struggles with selectivity over the other neutrophil serine proteases, with exposure in infected, protease-rich airways, and with showing clinical benefit in bronchiectasis and COPD. No row in this table speaks to any of those. Two correctable choices contribute to the flat result. First, lead claims should report the full pose set, or at least the second pose, beside the best pose. Second, raw scores favour large lipophilic molecules, so molecular weight and logP belong beside every lead claim before the word "better" is used.

Testable hypotheses: (i) in a single-format neutrophil elastase assay, CHEMBL5661917 and CHEMBL3617973 inhibit elastase at low nanomolar or better concentrations but do not separate from alvelestat by the docked margin; (ii) both leads lose potency against proteinase 3 or cathepsin G counter-screens, or in sputum-like conditions, in ways docking cannot see; (iii) re-docking with higher exhaustiveness or a second elastase structure removes the −10.2 outlier poses. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish a fluorogenic elastase assay with alvelestat and sivelestat controls; weeks 4–7, dose–response for the dockable leads; weeks 8–10, proteinase 3 and cathepsin G counter-screens; weeks 11–12, write up with pose sets and counter-screens stated in the abstract. Only a selective elastase inhibitor earns further work.

## 5. Limitations

1. One rigid elastase conformation (5A0B, 2.23 Å) crystallised with BAY 85-8501; pocket bias toward BAY 85-8501-like poses is possible and unquantified.
2. The two headline lead scores are single outlier poses about 3 kcal/mol ahead of their own second poses; best-pose reporting alone would mislead.
3. The same protocol at a second structure (8VK5) reversed the lead-versus-alvelestat order.
4. Raw Vina scores favour large lipophilic molecules; the top lead carries logP 6.01 and the smallest recorded lead docks last.
5. Recorded ChEMBL values (0.014–0.065 nM) come from source assays whose formats were not re-audited here; picomolar claims need source verification.
6. CHEMBL543416 could not be docked because its structure has two fragments; it is reported, not silently dropped.
7. Selectivity over proteinase 3 and cathepsin G, sputum stability and lung exposure cannot be inferred from docking.
8. Alvelestat is investigational; no approved elastase therapy for bronchiectasis or COPD anchors the scale.
9. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, selectivity, efficacy or safety.
10. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses neutrophil elastase; that gap is named, not filled.

## 6. Conclusion

At an audited elastase centre, two pipeline leads produced single outlier poses ahead of alvelestat and ordinary poses behind it, and a second structure reversed the order. Those pose sets are the yardstick every claim from this protocol must clear. Docking is triage, not proof; the enzyme assay, with its counter-screens, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to publish the full docked pose set (or at minimum the second pose) beside every best-pose lead claim, to dock the reference drug under the same protocol, and to state molecular weight and logP next to any compound presented as superior. **Reversal condition:** if independent audits show pose-set and control reporting are routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients with bronchiectasis and COPD, whose airways are injured by the protease studied here, are harmed when unstable docking poses divert scarce laboratory resources from selective, testable inhibitors. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for protease policy, and no classical authority addressed neutrophil elastase). Honest pose reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. von Nussbaum F, Li VM, Allerheiligen S, Anlauf S, Baerfacker L, Bechem M, et al. Freezing the bioactive conformation to boost potency: the identification of BAY 85-8501, a selective and potent inhibitor of human neutrophil elastase for pulmonary diseases. *ChemMedChem*. 2015. doi:10.1002/cmdc.201500131. PMID: 26083237.
2. RCSB Protein Data Bank. 5A0B: Crystal structure of human neutrophil elastase in complex with a dihydropyrimidone inhibitor (2.23 Å). Accessed 28 December 2026.
3. UniProt P08246 (human neutrophil elastase); ChEMBL target CHEMBL248 (single-protein component P08246) — verified live 28 December 2026.
4. PubChem compound records: alvelestat CID 46861623; sivelestat CID 107706; metformin CID 4091. Accessed 28 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on chain-A JJX with glycan exclusion in 5A0B, are retained in the project workspace (`hidden_files/dock-HP-279-2026-12-28.json`, `health-papers-agent/extra-HP-279.json`) and are available from the author on request. No new experimental data were generated.
