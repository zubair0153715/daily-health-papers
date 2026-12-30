# The Top Lead Was the Query Drug Itself: BAY 1217389 and Pipeline Leads at TTK/MPS1 Kinase (5NAD)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 30 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

TTK/MPS1 is the spindle assembly checkpoint kinase that delays anaphase until chromosomes are correctly attached; inhibiting it is a strategy against chromosomally unstable cancers, and BAY 1217389 is an investigational TTK inhibitor developed through target residence time-guided optimisation. We asked whether a standard automated docking pipeline can benchmark TTK ligands against BAY 1217389. Identity audit passed: UniProt P33981 (human dual specificity protein kinase TTK), ChEMBL CHEMBL3983 (dual specificity protein kinase TTK, single protein). The benchmark used PDB 5NAD, the 2.80 Å TTK kinase domain complex with BAY 1217389, centred on the co-crystallised ligand (8RH, chain A), with the phosphothreonine modified residue excluded from centre selection. Docking gave pipeline leads CHEMBL4456085 −10.94, CHEMBL4642174 −10.79, CHEMBL4634949 −10.46 and CHEMBL4645348 −10.22 kcal/mol, BAY 1217389 itself −10.87, and metformin −4.46 as negative control. CHEMBL4456085 has similarity 1.0 to the query: it is BAY 1217389 retrieved again, so the "top lead" is a duplicate, and the genuine analogues tie with the reference inside Vina's ±1–2 kcal/mol noise. The claim would be refuted if a single-format TTK kinase assay separated the analogues from BAY 1217389 in the docked order by margins matching the score gaps.

**Keywords:** TTK; MPS1; BAY 1217389; spindle checkpoint; chromosomal instability; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

TTK, also called MPS1, is a dual specificity kinase at the heart of the mitotic spindle assembly checkpoint: it signals to delay anaphase until every chromosome is bioriented on the spindle, and it helps correct faulty kinetochore–microtubule attachments [1]. Cancer cells with chromosomal instability depend heavily on this checkpoint machinery, which has made TTK an oncology target: inhibit the checkpoint, force lethal missegregation, and in principle spare cells that divide faithfully [1,2]. BAY 1217389 is an investigational TTK inhibitor from a programme that explicitly optimised target residence time — how long the drug stays bound — alongside potency, producing inhibitors with potent anti-proliferative activity [2]. That history matters for benchmarking. A docking score is a static, equilibrium-flavoured number; residence time is a kinetic property that no single docked pose can see. A pipeline that ranks TTK leads by Vina score alone is therefore answering a narrower question than the one the reference drug was designed around, and this paper states that limit up front rather than discovering it afterwards.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark TTK ligands against BAY 1217389 well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one kinase-domain conformation; they cannot establish kinase inhibition, residence time, checkpoint override, anti-proliferative effect, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 30 December 2026 plus the computation below. Every reference was verified against its PubMed or RCSB record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing TTK or spindle checkpoint kinases; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 30 December 2026 with target "TTK protein kinase (TTK)" and query compound BAY 1217389 (PubChem CID 78320750). Identity audit passed. UniProt resolved to P33981, human dual specificity protein kinase TTK (857 amino acids). ChEMBL target CHEMBL3983 was verified live as the single-protein target "Dual specificity protein kinase TTK", *Homo sapiens*. Fifty-four bioactivities were retrieved and 25 leads ranked. The top distinct leads were CHEMBL4645348 (similarity to BAY 1217389 0.547, ChEMBL-recorded IC50 0.3 nM), CHEMBL4634949 (0.549, IC50 0.5 nM) and CHEMBL4642174 (0.522, IC50 0.2 nM). A fourth entry, CHEMBL4456085, has similarity 1.0 and the same molecular weight and logP as BAY 1217389 (561.5, 6.04): it is the query drug itself, retrieved from ChEMBL as its own lead, with a recorded IC50 of 0.25 nM. Those recorded values are ChEMBL assay records, not measurements made here, and their assay formats were not re-audited. The pipeline's own docking at PDB 4JS8 (1.94 Å) gave CHEMBL4456085 −10.64, BAY 1217389 −10.47, CHEMBL4642174 −10.40, CHEMBL4634949 −10.25 and CHEMBL4645348 −10.22 kcal/mol — the same ordering pattern.

### 2.3 Benchmark re-dock with controls

Structure 5NAD is the TTK kinase domain in complex with BAY 1217389 at 2.80 Å [2]. HETATM audit: the file contains BAY 1217389 (8RH, chain A, 40 atoms) and a phosphothreonine modified residue (TPO, chain A); TPO was excluded from centre selection. The grid centre (−1.18, 35.94, 44.39) is the chain-A 8RH centroid. Compounds: the four pipeline entries above, including the duplicate; BAY 1217389 (CID 78320750) as the co-crystallised reference; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid kinase-domain conformation crystallised with BAY 1217389, so the ATP pocket shape may favour BAY-like poses. Residence time, ATP competition at cellular ATP concentrations, kinome selectivity, checkpoint override and toxicity are all unmodelled. No kinase, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL4456085 | pipeline entry, similarity 1.0 — BAY 1217389 itself, recorded IC50 0.25 nM | −10.94 | 561.5 | 6.04 | none |
| BAY 1217389 | investigational reference (co-crystal ligand) | −10.87 | 561.5 | 6.04 | none |
| CHEMBL4642174 | pipeline lead, similarity 0.522, recorded IC50 0.2 nM | −10.79 | 493.5 | 5.55 | none |
| CHEMBL4634949 | pipeline lead, similarity 0.549, recorded IC50 0.5 nM | −10.46 | 495.5 | 5.75 | none |
| CHEMBL4645348 | pipeline lead, similarity 0.547, recorded IC50 0.3 nM | −10.22 | 498.6 | 4.36 | none |
| Metformin | negative control | −4.46 | 129.2 | −1.24 | none |

Three readings are honest and one is not. First, the duplicate is a built-in reproducibility check and it passes: the same molecule entered twice, once from ChEMBL and once from PubChem, scored −10.94 and −10.87, a 0.07 kcal/mol difference that reflects input preparation, not chemistry. Second, the three genuine analogues dock between −10.79 and −10.22, all well clear of metformin at −4.46, consistent with their recorded sub-nanomolar IC50 values. Third, every margin among the five TTK compounds (maximum 0.72 kcal/mol) is inside Vina noise, and the recorded IC50 values (0.2–0.5 nM) are already at the floor where assay format matters more than docking. The dishonest reading would be "CHEMBL4456085 beats BAY 1217389 and is a new TTK lead." The honest claim template is: "Three recorded TTK analogues docked near BAY 1217389 at 5NAD, the top pipeline entry was BAY 1217389 itself, and docking cannot rank compounds this close or measure the residence time the series was optimised for."

## 4. Discussion

The reframe is that this benchmark succeeds as a sanity check and fails as a ranking tool, and both halves are useful. The sanity half: correct target, correct site, reference and analogues near −10.5, negative control near −4.5, duplicate within 0.07. A pipeline that could not reproduce that pattern would not be trusted on an unknown target. The ranking half: TTK drug discovery does not fail for lack of sub-nanomolar enzyme inhibitors — the recorded values here are already 0.2–0.5 nM — it is limited by selectivity across the kinome, by the therapeutic window of checkpoint inhibition in normal dividing tissue, and by kinetic properties such as residence time that the BAY programme optimised deliberately [2]. None of those is visible in this table. Two correctable choices contribute to the flat result. First, duplicate-query entries (similarity 1.0) should be flagged and removed from lead lists before reporting, or every benchmark will "discover" its own reference drug. Second, where the reference series was optimised on residence time, the benchmark report should say plainly that docking addresses equilibrium pose plausibility only, so readers do not mistake a tie in scores for a tie in drug quality.

Testable hypotheses: (i) in a single-format TTK kinase assay, the three analogues and BAY 1217389 inhibit within a few-fold of each other, with no separation matching the docked order; (ii) jump-dilution or surface plasmon resonance measurements separate the compounds by residence time in an order docking does not predict; (iii) cellular checkpoint-override potency tracks residence time and selectivity better than Vina score. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish a TTK kinase activity assay with BAY 1217389 control; weeks 4–7, dose–response for the three analogues; weeks 8–10, a residence-time proxy such as jump dilution; weeks 11–12, write up with the duplicate-entry audit stated. Only an analogue with a selectivity or kinetic argument earns further work.

## 5. Limitations

1. One rigid TTK kinase-domain conformation (5NAD, 2.80 Å) crystallised with BAY 1217389; pocket bias toward BAY-like poses is possible.
2. The top pipeline entry is the query drug itself (similarity 1.0); it is a duplicate, not a lead.
3. All margins among TTK compounds (≤0.72 kcal/mol) are inside Vina ±1–2 kcal/mol noise.
4. Residence time, the property this series was optimised for, is invisible to docking [2].
5. Recorded ChEMBL IC50 values (0.2–0.5 nM) come from source assays whose formats were not re-audited here.
6. ATP competition, kinome selectivity and normal-tissue checkpoint toxicity cannot be inferred from docking.
7. No laboratory data of any kind were generated; nothing here is evidence of kinase inhibition, efficacy or safety.
8. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses TTK; that gap is named, not filled.

## 6. Conclusion

At an audited TTK centre, three recorded analogues docked near BAY 1217389, the top entry was BAY 1217389 itself, and nothing separated beyond noise. The benchmark validates the pipeline's aim, not a new lead. Docking is triage, not proof; the kinase assay, with its residence-time measurement, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to flag and remove duplicate-query entries (similarity 1.0 to the reference drug) from lead lists, and to state which drug properties the chosen method cannot measure. **Reversal condition:** if independent audits show duplicate removal and method-limit statements are routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients with chromosomally unstable cancers are harmed when duplicate entries and unrankable ties divert scarce laboratory resources from genuine candidates. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for oncology policy, and no classical authority addressed TTK). Honest lead reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Bolanos-Garcia VM. Mps1 kinase functions in mitotic spindle assembly and error correction. *Trends Biochem Sci*. 2025;50:438-453. doi:10.1016/j.tibs.2025.02.005. PMID: 40082122.
2. Uitdehaag JCM, de Man J, Willemsen-Seegers N, Prinsen MBW, Libouban MAA, Sterrenburg JG, de Wit JJP, de Vetter JRF, et al. Target residence time-guided optimization on TTK kinase results in inhibitors with potent anti-proliferative activity. *J Mol Biol*. 2017;429:2211-2230. doi:10.1016/j.jmb.2017.05.014. PMID: 28539250.
3. RCSB Protein Data Bank. 5NAD: TTK kinase domain in complex with BAY 1217389 (2.80 Å); 4JS8: TTK kinase domain with inhibitor (1.94 Å). Accessed 30 December 2026.
4. UniProt P33981 (human dual specificity protein kinase TTK); ChEMBL target CHEMBL3983 (dual specificity protein kinase TTK) — verified live 30 December 2026.
5. PubChem compound records: BAY 1217389 CID 78320750; metformin CID 4091. Accessed 30 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the duplicate-query audit (CHEMBL4456085, similarity 1.0) and the centre audit on chain-A 8RH with TPO exclusion in 5NAD, are retained in the project workspace (`hidden_files/dock-HP-283-2026-12-30.json`, `health-papers-agent/extra-HP-283.json`) and are available from the author on request. No new experimental data were generated.
