# An Inverse Agonist in an Antagonist Pocket: Pitolisant and Pipeline Leads at the Histamine H3 Receptor (7F61)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 30 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

The histamine H3 receptor is a presynaptic autoreceptor that restrains histamine release; blocking it promotes wakefulness, and pitolisant, an H3 antagonist/inverse agonist, is approved for narcolepsy. We asked whether a standard automated docking pipeline can benchmark H3 ligands against pitolisant. Identity audit passed: UniProt Q9Y5N1 (human histamine H3 receptor), ChEMBL CHEMBL264 (histamine H3 receptor, single protein). The benchmark used PDB 7F61, the 2.60 Å human H3 receptor crystal structure with the antagonist PF-03654746, centred on that ligand (1IB, chain A), with the cholesterol molecule excluded from centre selection. Docking gave pipeline leads CHEMBL129542 −9.63, CHEMBL513193 −9.12, CHEMBL470609 −9.04 and CHEMBL2413837 −8.47 kcal/mol, pitolisant −8.54, and metformin −5.59 as negative control. The leads' margins over pitolisant are inside Vina's ±1–2 kcal/mol noise, their recorded Ki values (0.045–0.093 nM) are already beyond what docking can rank, and a score in an antagonist pocket cannot distinguish antagonism from inverse agonism. The claim would be refuted if a single-format H3 binding and functional assay separated the leads from pitolisant in the docked order and showed the docked order predicted inverse-agonist efficacy.

**Keywords:** histamine H3 receptor; HRH3; pitolisant; narcolepsy; inverse agonist; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

The histamine H3 receptor is a Gi/o-coupled presynaptic receptor that acts as an autoreceptor on histaminergic neurons and as a heteroreceptor on other terminals, restraining neurotransmitter release; because histamine is a wake-promoting transmitter, blocking H3 increases histamine release and promotes wakefulness [1]. Pitolisant is an H3 receptor antagonist/inverse agonist approved for the treatment of narcolepsy, a disorder of excessive daytime sleepiness [1]. The distinction between antagonist and inverse agonist is functional, not structural in any simple sense: an antagonist blocks histamine, while an inverse agonist also suppresses the receptor's constitutive activity, and only a functional assay can tell them apart. The human H3 receptor crystal structure with the antagonist PF-03654746, determined at 2.60 Å, shows how antihistamine drugs are recognised by this receptor and gives docking a real, audited pocket [1]. That makes H3 a clean test of what a docking benchmark can and cannot say: binding-site plausibility, yes; wake-promoting efficacy, no.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark histamine H3 receptor ligands against pitolisant well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one antagonist-bound conformation; they cannot establish binding affinity, antagonism, inverse agonism, wake promotion, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 30 December 2026 plus the computation below. Every reference was verified against its PubMed or RCSB record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing histamine receptors or narcolepsy pharmacology; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 30 December 2026 with target "Histamine H3 receptor (HRH3)" and query compound pitolisant (PubChem CID 9948102). Identity audit passed. UniProt resolved to Q9Y5N1, human histamine H3 receptor. ChEMBL target CHEMBL264 was verified live as the single-protein target "Histamine H3 receptor", *Homo sapiens*. Fifty-one bioactivities were retrieved and 25 leads ranked. The top leads were CHEMBL129542 (similarity to pitolisant 0.537, ChEMBL-recorded Ki 0.060 nM), CHEMBL513193 (0.489, Ki 0.093 nM), CHEMBL470609 (0.489, Ki 0.068 nM) and CHEMBL2413837 (0.365, Ki 0.045 nM). Those recorded values are ChEMBL assay records, not measurements made here; their sub-0.1 nM precision should be read as assay-floor values from source experiments whose formats were not re-audited, not as exact affinities. The pipeline's own docking at the same structure (7F61) gave CHEMBL129542 −9.67, CHEMBL513193 −9.16, CHEMBL470609 −8.99, pitolisant −8.47 and CHEMBL2413837 −8.38 kcal/mol, closely matching the benchmark below.

### 2.3 Benchmark re-dock with controls

Structure 7F61 is the human histamine H3 receptor in complex with the antagonist PF-03654746 at 2.60 Å [1]. HETATM audit: the file contains PF-03654746 (1IB, chain A, 23 atoms) and a cholesterol molecule (CLR, chain A); cholesterol was excluded from centre selection. The grid centre (−19.58, 51.35, −0.05) is the chain-A 1IB centroid. Compounds: the four pipeline leads above; pitolisant (CID 9948102) as the approved reference; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid antagonist-bound conformation in a crystal environment, without membrane, G protein, or the constitutive-activity equilibrium that defines inverse agonism. Brain penetration, H3 versus H4 selectivity, QT and other safety pharmacology, and clinical wake promotion are all unmodelled. No binding, functional, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL129542 | pipeline lead, similarity 0.537, recorded Ki 0.060 nM | −9.63 | 316.5 | 3.93 | none |
| CHEMBL513193 | pipeline lead, similarity 0.489, recorded Ki 0.093 nM | −9.12 | 334.5 | 3.88 | none |
| CHEMBL470609 | pipeline lead, similarity 0.489, recorded Ki 0.068 nM | −9.04 | 350.9 | 4.14 | none |
| Pitolisant | approved H3 antagonist/inverse agonist reference | −8.54 | 295.9 | 4.17 | none |
| CHEMBL2413837 | pipeline lead, similarity 0.365, recorded Ki 0.045 nM | −8.47 | 392.6 | 5.59 | none |
| Metformin | negative control | −5.59 | 129.2 | −1.24 | none |

Three readings are honest and one is not. First, the separation from the negative control works: all H3 compounds dock between −8.47 and −9.63, well clear of metformin at −5.59. Second, three leads score ahead of pitolisant by 0.50–1.09 kcal/mol, but every margin is inside Vina noise, and the lead with the strongest recorded Ki (CHEMBL2413837, 0.045 nM) scores last among the H3 compounds, so docked order and recorded order do not agree. Third, nothing in this table addresses the property that makes pitolisant a drug: inverse agonism at a constitutively active receptor, plus brain exposure and an acceptable safety profile. The dishonest reading would be "CHEMBL129542 is a better narcolepsy drug than pitolisant because it docks 1.09 kcal/mol stronger." The honest claim template is: "Four recorded H3 ligands docked near pitolisant at 7F61 and clear of the negative control; affinity ranking and inverse-agonist efficacy are untested here."

## 4. Discussion

The reframe is that H3 docking benchmarks answer a binding-pocket question while narcolepsy drug quality is a functional and exposure question. Pitolisant was not selected because it had the strongest possible docking score; it is an approved drug because its inverse agonism, pharmacokinetics and safety were acceptable in patients. The recorded Ki values in this table illustrate the same point from the other side: at 0.045–0.093 nM they sit at or below the reliable floor of typical binding assays, so quoting them to three significant figures, or ranking leads by them, manufactures precision the source experiments do not contain. Two correctable choices follow. First, benchmark tables should round recorded affinities to the precision the assay can support and flag assay-floor values, instead of copying database decimals. Second, for GPCR targets where the reference drug's value is functional (inverse agonism, bias, residence time), the report should name the functional property docking cannot measure, in the abstract, before any score is quoted. H3 development is limited by selectivity, brain penetration and safety pharmacology, none of which is visible here.

Testable hypotheses: (i) in a single-format H3 binding assay, the four leads and pitolisant bind within a few-fold of each other, with no separation matching the docked order; (ii) in a functional assay of constitutive activity, inverse-agonist efficacy does not track Vina score; (iii) brain exposure, not docking score, separates the compounds in any subsequent in vivo wakefulness model. An 8–12-week validation path for a university pharmacology laboratory: weeks 1–3, establish H3 binding with pitolisant control; weeks 4–7, binding dose–response for the leads; weeks 8–10, a functional constitutive-activity assay; weeks 11–12, write up with the functional limit stated. Only a lead with a selectivity, exposure or safety argument earns further work.

## 5. Limitations

1. One rigid antagonist-bound H3 conformation (7F61, 2.60 Å) without membrane or G protein; pocket bias toward antagonist poses is possible.
2. Docking cannot distinguish antagonism from inverse agonism, the reference drug's defining property.
3. Lead margins over pitolisant (0.50–1.09 kcal/mol) are inside Vina ±1–2 kcal/mol noise.
4. Recorded Ki values (0.045–0.093 nM) are assay-floor database records whose formats were not re-audited here.
5. Docked order and recorded affinity order disagree; neither ranks these compounds reliably.
6. Brain penetration, H4 selectivity and safety pharmacology cannot be inferred from docking.
7. No laboratory data of any kind were generated; nothing here is evidence of binding, efficacy or safety.
8. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses histamine receptors; that gap is named, not filled.

## 6. Conclusion

At an audited H3 centre, four recorded ligands docked near pitolisant and clear of the negative control, with margins inside noise and no information about inverse agonism. The benchmark confirms pocket plausibility, not a better narcolepsy drug. Docking is triage, not proof; the binding and functional assays decide.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports on GPCR targets to name, in the abstract, the functional property of the reference drug that docking cannot measure, and to round recorded affinities to assay-supported precision. **Reversal condition:** if independent audits show functional-limit statements are routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients with narcolepsy are harmed when score-only rankings divert scarce laboratory resources from compounds with real functional and safety profiles. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for sleep-medicine policy, and no classical authority addressed histamine receptors). Honest functional reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Peng X, Yang L, Liu Z, Lou S, Mei S, Li M, et al. Structural basis for recognition of antihistamine drug by human histamine receptor. *Nat Commun*. 2022;13:6105. doi:10.1038/s41467-022-33880-y. PMID: 36243875.
2. RCSB Protein Data Bank. 7F61: Crystal structure of human histamine receptor H3R in complex with antagonist PF-03654746 (2.60 Å). Accessed 30 December 2026.
3. UniProt Q9Y5N1 (human histamine H3 receptor); ChEMBL target CHEMBL264 (histamine H3 receptor) — verified live 30 December 2026.
4. PubChem compound records: pitolisant CID 9948102; metformin CID 4091. Accessed 30 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on chain-A 1IB with cholesterol exclusion in 7F61, are retained in the project workspace (`hidden_files/dock-HP-271-2026-12-30.json`, `health-papers-agent/extra-HP-271.json`) and are available from the author on request. No new experimental data were generated.
