# Genuine Analogues, a Duplicate Query, and an Invisible Nitrile Warhead: Odanacatib, Balicatib and Pipeline Leads at Cathepsin K (4X6H)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 27 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Cathepsin K is the osteoclast cysteine protease that degrades type I collagen in bone resorption, and its inhibitor odanacatib reduced fractures in a large trial before development was discontinued; it is used here as a reference compound only. We asked whether a standard automated docking pipeline can benchmark cathepsin K ligands against odanacatib. Identity audit passed: UniProt P43235 (human cathepsin K), ChEMBL CHEMBL268 (single-protein component P43235). The benchmark used PDB 4X6H, the 1.0 Å cathepsin K structure with a benzoyl-homocycloleucyl-glycinonitrile inhibitor, centred on the co-crystallised inhibitor (3XT, chain A). Docking gave pipeline leads CHEMBL598502 −7.87 kcal/mol, CHEMBL437501 −7.25 and CHEMBL597426 −7.24, odanacatib −7.39, −7.72 and −7.47 across three docks, balicatib −6.11, alendronate −4.82 as a wrong-mechanism control, and metformin −4.07 as negative control. The second-ranked lead, CHEMBL481611, proved on audit to be odanacatib itself at similarity 1.0. Unlike most targets in this series the genuine leads are close odanacatib analogues (similarity 0.56–0.74), yet all scores sit within Vina's ±1–2 kcal/mol noise and the nitrile warhead's reversible covalent bond to the catalytic cysteine is invisible to the score. The claim would be refuted if a single-format cathepsin K assay reproduced the docked order with balicatib equipotent to odanacatib.

**Keywords:** cathepsin K; odanacatib; balicatib; osteoporosis; molecular docking; AutoDock Vina; benchmark; nitrile warhead

---

## 1. Introduction

Cathepsin K is a lysosomal cysteine protease highly expressed in osteoclasts, where it degrades type I collagen — the main organic component of bone — in the acidic resorption lacuna. Inhibiting it should reduce bone resorption without suppressing osteoclast numbers, a profile distinct from bisphosphonates such as alendronate, which act on osteoclast function through farnesyl pyrophosphate synthase and mineral binding, not through cathepsin K. Odanacatib, a selective cathepsin K inhibitor, reduced fracture risk in postmenopausal osteoporosis in the LOFT trial and its extension [1], but development was discontinued after an increased stroke risk emerged; it is a reference compound here, not a recommended therapy. Balicatib, an earlier cathepsin K inhibitor, was limited by skin and off-target cathepsin effects. Osteoporosis treatment development since then has had to reckon with exactly this gap between target potency and long-term safety [2]. Chemically, odanacatib-class inhibitors carry a nitrile warhead that forms a reversible covalent thioimidate with the catalytic cysteine — the interaction that delivers much of their potency and selectivity. A non-covalent docking score cannot represent that bond. A pipeline that reports new cathepsin K leads therefore owes a benchmark against odanacatib, against balicatib, and against alendronate as the wrong-mechanism control, plus an identity check on its own lead list.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark cathepsin K ligands against odanacatib well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, enzyme inhibition, cathepsin selectivity, bone-resorption suppression, fracture reduction, or stroke risk.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 27 December 2026 plus the computation below. Every reference was verified against its Europe PMC, RCSB or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing cathepsin K, odanacatib or modern osteoporosis pharmacology; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 27 December 2026 with target "Cathepsin K (CTSK)" and query compound odanacatib (PubChem CID 10152654). Identity audit passed. UniProt resolved to P43235, human cathepsin K. ChEMBL target CHEMBL268 was verified live as the single-protein target "Cathepsin K", *Homo sapiens*, with sole component P43235. Forty-seven bioactivities were retrieved and 26 leads ranked. The audit finding: the second-ranked lead, CHEMBL481611, at similarity 1.0 to the query and identical molecular weight (525.6), was verified live in ChEMBL as ODANACATIB itself, carrying a recorded Ki of 0.18 nM in the retrieved bioactivity set. As in the MAO-A benchmark in this series, the pipeline returned the query drug as its own lead. The genuine distinct leads were CHEMBL597426 (similarity 0.742, recorded IC50 0.2 nM), CHEMBL598502 (0.719, recorded IC50 0.2 nM) and CHEMBL437501 (0.561, recorded IC50 0.2 nM). Unlike most targets in this series, where lead similarity to the query is 0.13–0.28, these are close structural analogues of odanacatib — similarity ranking worked as advertised here, which makes the flat scores below more informative, not less. Recorded values are ChEMBL assay records, not measurements made here.

### 2.3 Benchmark re-dock with class and wrong-mechanism controls

Structure 4X6H is cathepsin K with an N-(functionalized benzoyl)-homocycloleucyl-glycinonitrile inhibitor at 1.0 Å [3]. HETATM audit: the file contains two overlapping inhibitor copies (3XT and I37, chain A, centroids within about 0.3 Å of each other, consistent with alternate occupancy), sulfate ions and waters. The grid centre (16.97, 8.02, −19.08) is the 3XT centroid; sulfates are crystallisation additives and were excluded from centre selection. Compounds: odanacatib (query, docked three times across pipeline and benchmark runs, including its duplicate return as CHEMBL481611); the three distinct pipeline leads above; balicatib (CID 10201696), earlier cathepsin K inhibitor; alendronate (CID 2088), bisphosphonate included deliberately as wrong-mechanism control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert. All leads and odanacatib exceed 480 Da with logP 4.0–4.8.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise; odanacatib's three scores (−7.39, −7.72, −7.47) span 0.33 kcal/mol, so reproducibility is good and ranking resolution is still poor. The decisive limit is mechanism: odanacatib-class nitrile inhibitors form a reversible covalent bond with the catalytic cysteine, and a non-covalent score measures pocket fit around that chemistry without representing it. Selectivity against cathepsins B, L and S — the failure mode that limited balicatib — osteoclast collagen degradation, bone mineral density, fracture outcomes and the stroke signal that ended odanacatib [1] are all unmodelled. No binding, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL598502 | pipeline lead, similarity 0.719, recorded IC50 0.2 nM | −7.87 | 530.6 | 4.74 | none |
| Odanacatib | cathepsin K inhibitor, discontinued (query, three docks incl. duplicate CHEMBL481611) | −7.39 / −7.72 / −7.47 | 525.6 | 4.63 | none |
| CHEMBL437501 | pipeline lead, similarity 0.561, recorded IC50 0.2 nM | −7.25 | 481.5 | 4.00 | none |
| CHEMBL597426 | pipeline lead, similarity 0.742, recorded IC50 0.2 nM | −7.24 | 518.6 | 4.81 | none |
| Balicatib | earlier cathepsin K inhibitor | −6.11 | 411.6 | 2.29 | none |
| Alendronate | bisphosphonate (wrong mechanism) | −4.82 | 249.1 | −1.27 | none |
| Metformin | negative control | −4.07 | 129.2 | −1.24 | none |

This is the flattest table in the series, and the most honest about why. The genuine leads are close odanacatib analogues with recorded IC50 values of 0.2 nM, odanacatib itself carries a recorded Ki of 0.18 nM, and their docked scores span only −7.24 to −7.87 — a 0.63 kcal/mol band inside Vina's ±1–2 kcal/mol noise and barely wider than odanacatib's own duplicate spread. Similarity ranking retrieved the right chemotype; docking then cannot order it. Balicatib (−6.11) scores behind the odanacatib class, consistent with its less selective profile, but the margin is again within noise and the score cannot say whether the gap reflects pocket fit, the warhead chemistry it cannot see, or size (balicatib MW 411.6 versus about 525). The controls behave: alendronate (−4.82), an effective osteoporosis drug by a completely different mechanism, scores near metformin (−4.07), correctly showing that this pocket is not its site of action. And the duplicate matters as much here as in the MAO-A paper: without the audit, "lead CHEMBL481611, Ki 0.18 nM, docks at −7.72" would have been odanacatib describing itself as a discovery. The honest claim template is: "CHEMBL598502 docked within noise of odanacatib and two other recorded cathepsin K actives at 4X6H; cathepsin K inhibition, cathepsin-family selectivity and bone effects are untested here."

## 4. Discussion

The reframe is that this benchmark separates two pipeline skills that are usually conflated. Retrieval worked: high-similarity analogues of a validated inhibitor were found, which is what similarity ranking is for. Ranking did not: once compounds share a scaffold, a warhead and a pocket, a non-covalent score has nothing left to discriminate with, and the recorded sub-nanomolar potencies come from covalent chemistry plus subsite interactions the score flattens. That distinction should change how lead lists are reported — "retrieved analogues of odanacatib" is a true and useful claim; "lead beats odanacatib by 0.48 kcal/mol" is noise dressed as progress. The clinical history reinforces the limit from the safety side. Odanacatib did everything a docking table could ask — potent, selective, fracture reduction in LOFT [1] — and still failed on stroke risk that no enzyme assay predicted, while osteoporosis development more broadly has struggled to convert antiresorptive potency into safe long-term therapy [2]. A new cathepsin K lead therefore needs cathepsin-family selectivity, osteoclast collagen-degradation data and cardiovascular safety thinking before its docked score means anything. Two correctable choices follow. First, deduplicate the query from the lead list by structure before ranking, as the MAO-A benchmark also required. Second, label warhead chemistry in every report: nitrile, aldehyde and epoxide inhibitors cannot be potency-ranked by non-covalent docking against non-covalent comparators.

Testable hypotheses: (i) in a single-format cathepsin K assay, odanacatib and the three leads inhibit at sub-nanomolar concentrations while balicatib is weaker and less selective against cathepsins B, L and S; (ii) alendronate shows no cathepsin K inhibition at concentrations where it suppresses osteoclasts, confirming the wrong-mechanism control; (iii) removing the nitrile warhead from a lead collapses its measured potency far more than its docked score. An 8–12-week validation path for a university pharmacology laboratory: weeks 1–3, establish a cathepsin K activity assay with odanacatib and balicatib controls; weeks 4–7, dose–response for the three leads; weeks 8–10, cathepsin B/L/S counter-screens; weeks 11–12, write up with the duplicate-lead audit and warhead limitation stated in the abstract. Only a selective cathepsin K inhibitor earns further work.

## 5. Limitations

1. One rigid cathepsin K conformation (4X6H, 1.0 Å) with alternate-occupancy inhibitor copies; pocket bias toward glycinonitrile ligands is possible.
2. The pipeline returned odanacatib itself as lead CHEMBL481611; without the identity audit this paper would have reported a circular lead.
3. Nitrile warhead covalent chemistry is invisible to non-covalent docking; potency ranking within the class is not demonstrated.
4. All lead and odanacatib scores span 0.63 kcal/mol, inside Vina's ±1–2 kcal/mol noise.
5. Recorded ChEMBL Ki/IC50 values (0.18–0.2 nM) come from source assays whose formats were not re-audited here.
6. Cathepsin B/L/S selectivity, osteoclast function, fracture outcomes and stroke risk cannot be inferred from docking.
7. Odanacatib development was discontinued; it is a reference compound only and nothing here supports its clinical use.
8. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, selectivity, efficacy or safety.
9. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses cathepsin K; that gap is named, not filled.

## 6. Conclusion

At an audited cathepsin K centre, genuine odanacatib analogues dock within noise of odanacatib, balicatib scores behind them, the wrong-mechanism control scores near the negative control, and the second lead was odanacatib itself. Retrieval worked; ranking and warhead chemistry are the yardsticks every claim from this protocol must clear. Docking is triage, not proof; the enzyme assay, with its counter-screens, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to deduplicate the query compound from lead lists by structure, to label covalent warhead chemistry wherever non-covalent scores are reported, and to distinguish analogue retrieval from potency ranking in lead claims. **Reversal condition:** if independent audits show structural deduplication and warhead labelling are routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients with osteoporosis, for whom odanacatib reduced fractures before discontinuation [1], are harmed when circular or warhead-blind lead claims divert scarce laboratory resources from real candidates. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for osteoporosis policy, and no classical authority addressed cathepsin K). Honest audit reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. McClung MR, O'Donoghue ML, Papapoulos SE, Bone H, Langdahl B, Saag KG, et al. Odanacatib for the treatment of postmenopausal osteoporosis: results of the LOFT multicentre, randomised, double-blind, placebo-controlled trial and LOFT Extension study. *The Lancet Diabetes & Endocrinology*. 2019. doi:10.1016/S2213-8587(19)30346-8. PMID: 31676222.
2. Khosla S, Hofbauer LC. Osteoporosis treatment: recent developments and ongoing challenges. *The Lancet Diabetes & Endocrinology*. 2017. doi:10.1016/S2213-8587(17)30188-2. PMID: 28689769.
3. RCSB Protein Data Bank. 4X6H: Development of N-(functionalized benzoyl)-homocycloleucyl-glycinonitriles as potent cathepsin K inhibitors (1.0 Å). Accessed 27 December 2026.
4. UniProt P43235 (human cathepsin K); ChEMBL target CHEMBL268 (single-protein component P43235); ChEMBL molecule CHEMBL481611 verified as odanacatib — verified live 27 December 2026.
5. PubChem compound records: odanacatib CID 10152654; balicatib CID 10201696; alendronate CID 2088; metformin CID 4091. Accessed 27 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on 3XT in 4X6H and the CHEMBL481611 duplicate identification, are retained in the project workspace (`hidden_files/dock-HP-266-2026-12-27.json`, `health-papers-agent/extra-HP-266.json`) and are available from the author on request. No new experimental data were generated.
