# The Leads Lose, and That Is the Honest Result: Upadacitinib and Filgotinib Ahead of Pipeline Leads at JAK1 (6GGH), With Family Selectivity Unseen

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 23 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Janus kinase 1 (JAK1) transduces cytokine signals in rheumatoid arthritis and other immune diseases; upadacitinib is an approved JAK1-preferential inhibitor. We asked whether a standard automated docking pipeline can benchmark JAK1 ligands against upadacitinib. Identity audit passed: UniProt P23458 (human JAK1), ChEMBL CHEMBL2835 (component P23458), and PDB 6GGH (1.70 Å), whose co-crystallised inhibitor is EYQ, not upadacitinib; the centre was audited on EYQ with phosphotyrosine residues excluded. Docking gave upadacitinib −9.05/−8.99 kcal/mol in duplicate, filgotinib −9.78, baricitinib −8.15, ruxolitinib −7.85, tofacitinib −7.57, the pipeline's top leads −7.15 and −7.05, and metformin −4.62. The leads lose to every approved JAK inhibitor tested, by about 2 kcal/mol to upadacitinib — a negative result that should be reported, not buried. Within the approved drugs, gaps sit inside Vina's ±1–2 kcal/mol noise, and a single JAK1 structure cannot show the JAK-family selectivity or cardiovascular safety that decide this class's use. The next step is a JAK-family enzyme panel, not a larger screen. The claim would be refuted if a single-format JAK1 enzyme assay showed the top pipeline lead inhibiting JAK1 as potently as upadacitinib, reversing the docked gap.

**Keywords:** Janus kinase 1; JAK1; upadacitinib; filgotinib; tofacitinib; rheumatoid arthritis; selectivity; kinase inhibitor; molecular docking; AutoDock Vina

---

## 1. Introduction

Four Janus kinases (JAK1, JAK2, JAK3, TYK2) pair with cytokine receptors, and their ATP pockets are homologous enough that selectivity claims require family-wide data. Upadacitinib was engineered for JAK1 preference and is approved across rheumatoid arthritis, psoriatic arthritis, atopic dermatitis and inflammatory bowel disease. Its class neighbours — tofacitinib (JAK1/JAK3), baricitinib and ruxolitinib (JAK1/JAK2), filgotinib (JAK1-preferential) — differ in the selectivity and safety profile that regulators weigh, including the cardiovascular-event question that follows the whole class [1]. A docking pipeline that reports a new "JAK1 lead" therefore owes two things: a comparison against the approved drugs under one protocol, and honesty when its leads lose.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark JAK1 ligands against upadacitinib well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, kinase inhibition, JAK-family selectivity, efficacy, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 23 December 2026 plus the computation below. Every reference was verified against its Europe PMC or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing kinases or cytokine signalling; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 23 December 2026 with target "Janus kinase 1 (JAK1)" and query compound upadacitinib (PubChem CID 58557659). Identity audit passed: UniProt P23458 (human JAK1), ChEMBL CHEMBL2835 verified live with component P23458, 58 bioactivities retrieved, 26 leads ranked, with low similarity to the query (top leads 0.21–0.24) — these are distant chemotypes, not upadacitinib analogues, and are labelled as such. Pipeline docking was not used for the reported numbers; the benchmark below was run at an audited centre, following the precedent of earlier papers in this series.

### 2.3 Benchmark re-dock with class controls

Structure 6GGH is the human JAK1 kinase domain in complex with an inhibitor (1.70 Å) — but the inhibitor is EYQ, a different compound, not upadacitinib; a paper that assumed the co-crystallised ligand was the reference drug would misstate its own benchmark. HETATM audit: EYQ (34 atoms, chains A and B) and four phosphotyrosine residues (PTR 1034/1035 in each chain), modified amino acids that a largest-HETATM centre rule must exclude. The grid centre (14.14, 7.11, 1.03) is the EYQ chain-A centroid recomputed from the HETATM records. Compounds: upadacitinib (query, docked twice); the pipeline's top two leads; tofacitinib (CID 9926791), baricitinib (CID 44205240), ruxolitinib (CID 25126798) and filgotinib (CID 49831257), approved or late-stage JAK inhibitors; and metformin (CID 4091), an approved antidiabetic with no JAK activity, as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid, phosphorylated kinase-domain conformation; the pseudokinase domain, cytokine-receptor context, ATP competition at cellular concentrations, and JAK2/JAK3/TYK2 counter-targets are unmodelled. Cardiovascular and infection safety, the class-defining clinical questions [1], are invisible to docking. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| Filgotinib | JAK1-preferential inhibitor | −9.78 | 425.5 | 1.98 | none |
| Upadacitinib | approved JAK1-preferential (query, twice) | −9.05 / −8.99 | 380.4 | 2.91 | none |
| Baricitinib | approved JAK1/JAK2 inhibitor | −8.15 | 371.4 | 1.10 | none |
| Ruxolitinib | approved JAK1/JAK2 inhibitor | −7.85 | 306.4 | 3.47 | none |
| Tofacitinib | approved JAK1/JAK3 inhibitor | −7.57 | 312.4 | 1.54 | none |
| CHEMBL5933670 | pipeline lead | −7.15 | 372.4 | 2.63 | none |
| CHEMBL5777563 | pipeline lead | −7.05 | 352.5 | 1.36 | none |
| Metformin | negative control (antidiabetic) | −4.62 | 129.2 | −1.24 | none |

The headline is a negative result, reported at full size. The pipeline's top two leads (−7.15, −7.05) score worse than every approved JAK inhibitor in the table and about 2 kcal/mol worse than upadacitinib (−9.05/−8.99 in duplicate) — at the edge of, or beyond, Vina's noise band, in the wrong direction. There is no lead here, and a pipeline that only publishes its wins would have hidden this run. What docking does show: JAK inhibitors (−7.57 to −9.78) separate cleanly from the non-ligand control (metformin −4.62), the query reproduces in duplicate, and the two JAK1-preferential drugs (filgotinib −9.78, upadacitinib −9.05) top the table — consistent with, but not proof of, their design intent, since filgotinib's 0.73 kcal/mol edge is inside noise and a single JAK1 structure cannot demonstrate preference over JAK2/JAK3/TYK2. The honest claim template is: "pipeline leads scored ~2 kcal/mol worse than upadacitinib at 6GGH; no compound is prioritised."

## 4. Discussion

The reframe is that a benchmark series earns trust on its losing days. Three points follow. First, low similarity is a warning the pipeline already knew: top leads at 0.21–0.24 similarity to upadacitinib are distant chemotypes, and their poor scores confirm that similarity ranking against known actives, at this distance, is not lead generation. Second, the class controls prevent a common misreading: had only upadacitinib and the leads been docked, a −7.15 lead might have been spun as "within 2 kcal/mol of an approved drug"; with tofacitinib (−7.57) in the table, the lead is seen to sit below the weakest approved comparator as well. Third, even the winning end of the table overclaims if read as selectivity: filgotinib ahead of upadacitinib at JAK1 says nothing about JAK2, and nothing in this table touches the cardiovascular safety question that dominates JAK-inhibitor prescribing [1]. Selectivity and safety are family-panel and clinical-trial properties; docking contributes neither.

Testable hypotheses: (i) in a single-format JAK1 enzyme assay, CHEMBL5933670 and CHEMBL5777563 inhibit weakly or not at all at concentrations where upadacitinib and filgotinib are potent, matching the docked gap; (ii) filgotinib and upadacitinib show JAK1 preference only when JAK2/JAK3/TYK2 counter-screens are added, not from JAK1 potency alone; (iii) raising the similarity floor for lead ranking removes distant chemotypes of this kind from JAK1 reports. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish a JAK1 kinase assay with upadacitinib/tofacitinib controls; weeks 4–7, dose–response for the two leads (expecting weak activity — a publishable negative); weeks 8–10, JAK2/JAK3 counter-screening of the approved comparators to demonstrate the selectivity the docking could not; weeks 11–12, write up with the negative lead result in the abstract. A benchmark that cannot report losing leads is marketing, not measurement.

## 5. Limitations

1. One rigid phosphorylated kinase-domain conformation (6GGH, 1.70 Å); pseudokinase domain, receptor context and dynamics are absent.
2. The co-crystallised inhibitor is EYQ, not upadacitinib; the benchmark centre is EYQ's site, stated openly.
3. Vina noise (±1–2 kcal/mol) covers gaps among the approved drugs; filgotinib's edge over upadacitinib is not evidence.
4. JAK-family selectivity (JAK2/JAK3/TYK2) and cardiovascular/infection safety are unmodelled and cannot be inferred.
5. Pipeline leads are distant chemotypes (similarity ≤0.24) of unverified purity and prior art; their poor scores may reflect chemotype distance, not a general pipeline verdict.
6. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, selectivity, efficacy or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses JAK1; that gap is named, not filled.

## 6. Conclusion

At an audited centre, with class controls in the table, the pipeline's JAK1 leads lose to every approved JAK inhibitor tested — and reporting that loss is the result. Docking is triage, not proof; at JAK1 it triaged these leads out. The family enzyme panel decides what, if anything, comes next.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to include approved class comparators under the same protocol and to report negative lead results in the abstract, so a lead that loses to existing drugs cannot be presented as a candidate. **Reversal condition:** if independent audits show negative results and class comparators are routinely reported, the requirement can be retired. The principle is *hifz al-'aql* (protection of intellect) alongside *hifz al-nafs* (protection of life): patients with immune diseases, who already carry class safety warnings [1], are harmed twice by inflated claims — once by diverted research money, once by false hope. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for rheumatology policy, and no classical authority addressed JAK1). Honest claim limits are how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Radić M, Bečić T, Prižmić PŠ, et al. JAK inhibitors and adverse cardiovascular events: class effect or molecule-specific risk? *Front Pharmacol*. 2026. doi:10.3389/fphar.2026.1896980. PMID: 42774336.
2. RCSB Protein Data Bank. 6GGH: Human JAK1 kinase domain in complex with inhibitor EYQ (1.70 Å). Accessed 23 December 2026.
3. UniProt P23458 (human tyrosine-protein kinase JAK1); ChEMBL target CHEMBL2835 (component P23458) — verified live 23 December 2026.
4. PubChem compound records: upadacitinib CID 58557659; tofacitinib CID 9926791; baricitinib CID 44205240; ruxolitinib CID 25126798; filgotinib CID 49831257; metformin CID 4091. Accessed 23 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on EYQ chain A with phosphotyrosine exclusion, are retained in the project workspace (`hidden_files/dock-HP-243-2026-12-23.json`, `dock-HP-243-2026-12-23-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
