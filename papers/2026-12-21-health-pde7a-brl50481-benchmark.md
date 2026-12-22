# Rolipram, Which PDE7 Ignores, Outscores the Selective PDE7 Inhibitor BRL-50481 by 1.46 kcal/mol (1ZKL): A Centre-Audited Vina Benchmark

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 21 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Phosphodiesterase 7A (PDE7A), a high-affinity cAMP-specific phosphodiesterase expressed in T lymphocytes, monocytes and lung macrophages, has no approved inhibitor; its standard research tool is BRL-50481, the first selective PDE7 inhibitor (Ki 180 nmol/L, 38–238-fold selective over PDE4). We asked whether a standard automated docking pipeline can benchmark PDE7A ligands against BRL-50481. Identity audit passed cleanly: human PDE7A (UniProt Q13946), ChEMBL target CHEMBL3012 verified live as human PDE7A, and PDB 1ZKL, the human PDE7A catalytic domain (residues 130–482, 1.67 Å) with the non-selective inhibitor IBMX bound, grid centre exactly on the IBMX centroid. A benchmark at the identical centre and protocol gave BRL-50481 −7.05 kcal/mol, IBMX −6.75, theophylline −6.49, four pipeline leads −8.20 to −9.87 — and rolipram, the PDE4-selective inhibitor to which PDE7 is famously insensitive, −8.51, beating the selective PDE7 inhibitor by 1.46 kcal/mol. Single-target rigid docking therefore cannot see the isoform selectivity that is the entire therapeutic rationale for PDE7. The next step is a PDE7A/PDE4/PDE3 enzyme panel, not a larger screen. The claim would be refuted if a single-format enzyme panel showed rolipram inhibiting PDE7A within 10-fold of BRL-50481, or any pipeline lead inhibiting PDE7A below 100 nmol/L with at least 30-fold selectivity over PDE4, or BRL-50481 proving weaker than 1 µmol/L against PDE7A1.

**Keywords:** phosphodiesterase 7A; PDE7A; BRL-50481; rolipram; cAMP; asthma; COPD; molecular docking; AutoDock Vina; selectivity

## 1. Introduction

Cyclic AMP is one of the body's main anti-inflammatory signals in the airways: raising it relaxes airway smooth muscle and suppresses inflammatory-cell activation, which is why phosphodiesterase (PDE) inhibitors — the enzymes that destroy cAMP — have been pursued for asthma and chronic obstructive pulmonary disease (COPD) for decades. The burden justifying that pursuit is large and under-counted in Pakistan: a community survey of 1,629 adults in Karachi (2014–2015) found asthma in 6.6% by symptoms plus spirometric reversibility, against only 1.8% self-reported, indicating substantial undiagnosed disease [1]. The approved PDE4 inhibitor roflumilast proves the mechanism can work in COPD but is limited by gastrointestinal and psychiatric tolerability, which is precisely why isoform-selective alternatives are sought.

PDE7A is one such alternative. It is a high-affinity, cAMP-specific PDE, insensitive to rolipram (the defining PDE4 inhibitor), expressed in CD8+ T-lymphocytes, monocytes and lung macrophages — cell types implicated in COPD pathogenesis. Smith and colleagues reported BRL-50481 in 2004 as the first fully documented selective PDE7 inhibitor: competitive against recombinant human PDE7A1 with Ki 180 nmol/L, 416- and 1,884-fold less potent against PDE3 and 38- and 238-fold less potent against PDE4 (at 1 µmol/L and 50 nmol/L cAMP respectively) [2]. The same study carried the field's central caution: BRL-50481 alone barely suppressed TNF-α generation or T-cell proliferation, but it additively enhanced rolipram and other cAMP-elevating drugs, especially when PDE7A1 was up-regulated [2]. Two decades on, no PDE7 inhibitor is approved for any indication, and the therapeutic hypothesis has shifted toward dual PDE4/7 inhibition or combination therapy. Selectivity — hitting PDE7A while sparing PDE4 and PDE3 — is not a refinement of this rationale; it is the rationale.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark PDE7A ligands against BRL-50481 well enough to prioritise compounds for enzyme testing. **Causal identification: association only.** Docking scores are computational associations with a crystal structure; they cannot establish binding, inhibition, selectivity, or clinical benefit.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted PubMed, RCSB PDB, ChEMBL and PubChem checks performed on 21 December 2026 plus the computation below. Every reference was verified against its PubMed or publisher record on that date; no citation, PMID or DOI is invented.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 21 December 2026 with target "Phosphodiesterase 7A (PDE7A)" and query compound BRL-50481 (PubChem CID 2921148; there is no approved PDE7A reference drug, so BRL-50481 serves as the literature comparator). It resolved UniProt Q13946, human high-affinity cAMP-specific phosphodiesterase 7A — correct — and ChEMBL target CHEMBL3012, verified live the same day as human PDE7A with component accession Q13946. It retrieved 58 bioactivities and ranked 26 leads; the four highest-ranked non-query leads (similarity to BRL-50481 only 0.07–0.08, i.e. structurally unrelated) were taken forward. The pipeline auto-selected PDB 1ZKL and docked there (BRL-50481 −6.95 kcal/mol; leads −8.23 to −9.86). Header audit confirms 1ZKL is the human PDE7A catalytic domain (residues 130–482, DBREF Q13946) in complex with 3-isobutyl-1-methylxanthine (IBMX) at 1.67 Å [3]. No correction was needed — a useful contrast with the wrong-protein structure the same pipeline selected for a polyprotein target earlier today.

### 2.3 Benchmark re-dock

All compounds were re-docked at 1ZKL with grid centre (−0.56, 51.75, 22.29), exactly the centroid of the 16-atom IBMX ligand recomputed from the PDB HETATM records. The set comprised the four pipeline leads, BRL-50481, IBMX itself (CID 3758; the co-crystallised, non-selective inhibitor), rolipram (CID 5092) as the PDE4-selective selectivity control, and theophylline (CID 2153) as a weak non-selective control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid catalytic-domain conformation with IBMX and waters removed; the catalytic Zn²⁺/Mg²⁺ pair, present in 1ZKL and essential to PDE chemistry, is stripped by the preparation protocol and not modelled, so metal-coordinating interactions are invisible to the score. Only PDE7A was docked: a single-target score contains no selectivity information by construction. No enzyme, cell, animal or human data were generated for this paper.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL3354171 | pipeline lead | −9.87 | 364.5 | 3.63 | none |
| CHEMBL3403373 | pipeline lead | −8.92 | 425.6 | 3.63 | none |
| Rolipram | PDE4-selective control | −8.51 | 275.4 | 2.62 | none |
| CHEMBL3650254 | pipeline lead | −8.44 | 457.7 | 4.64 | none |
| CHEMBL3403361 | pipeline lead | −8.20 | 344.4 | 3.37 | none |
| BRL-50481 | selective PDE7 inhibitor (query) | −7.05 | 244.3 | 1.15 | none |
| IBMX | co-crystallised, non-selective | −6.75 | 222.3 | 0.08 | none |
| Theophylline | weak non-selective control | −6.49 | 180.2 | −1.04 | none |

The hypothesis fails on its selectivity control. Rolipram — the compound whose failure to inhibit PDE7 is part of the family's definition, and which Smith et al. used as the PDE4 comparator against which BRL-50481 showed 38–238-fold selectivity [2] — scores −8.51 kcal/mol at PDE7A, 1.46 kcal/mol better than BRL-50481 itself (−7.05) and better than two of the four pipeline leads. A screen ranked by this score would promote a PDE4 inhibitor as a PDE7A hit. The remaining controls behave as size predicts: IBMX, which demonstrably binds this pocket in the crystal [3], scores only −6.75, and theophylline −6.49; BRL-50481's modest score reflects its small size (MW 244) and polarity, not its measured 180 nmol/L Ki. The four leads (−8.20 to −9.87) are all larger and more lipophilic (MW 344–458, logP 3.4–4.6) than every control, and their similarity to BRL-50481 is negligible (0.07–0.08): the pipeline's ranking, driven substantially by docking score, has selected for bulk and grease in a hydrophobic pocket, exactly the pattern seen across this benchmark series. Pipeline-versus-benchmark wobble for identical compounds was ≤0.15 kcal/mol, so the rolipram result is not numerical noise in the re-dock; it is the scoring function working as designed, on a question it cannot answer.

## 4. Discussion

The reframe is that PDE7A is a selectivity problem wearing a potency costume. The published pharmacology already warns that selective PDE7 inhibition alone does little in human inflammatory cells and earns its keep mainly by potentiating PDE4 inhibition [2]; the modern version of the hypothesis is dual PDE4/7 blockade with a tolerability advantage over PDE4 alone. Either version lives or dies on isoform ratios — PDE7A versus PDE4 versus PDE3 — and a single-target docking score contains none of that information. Worse, as rolipram's score shows, the score is actively misleading: the PDE catalytic pocket is conserved enough that a PDE4-optimised chemotype fits PDE7A's crystal structure comfortably in silico, while the real enzyme rejects it for reasons (pocket dynamics, water networks, metal coordination, conformational selection) that rigid, metal-free docking does not represent.

What would settle the narrower computational claim is a small enzyme panel, not a bigger screen. Testable hypotheses: (i) rolipram shows no PDE7A1 inhibition below 10 µmol/L while BRL-50481 reproduces Ki ≈ 180 nmol/L [2]; (ii) the four leads, if active at PDE7A at all, inhibit PDE4 within 10-fold, i.e. they are not selective; (iii) IBMX inhibits PDE7A only in the micromolar range typical of xanthines. An 8–12-week validation path for a university pharmacology laboratory: weeks 1–3, procure or express PDE7A1, PDE4B and PDE3A catalytic domains and reproduce the BRL-50481/rolipram selectivity window as the assay control; weeks 4–7, single-format dose–response for all eight compounds across the three enzymes; weeks 8–10, cAMP accumulation and TNF-α release in human monocytes for any compound with a genuine selectivity window, alone and combined with a sub-threshold rolipram concentration to test the additivity Smith et al. reported [2]; weeks 11–12, counter-screen against PDE5 and a cytotoxicity check. Only a compound selective in the panel and additive in cells earns animal work.

## 5. Limitations

1. One rigid catalytic-domain structure (1ZKL), one centre, one protocol; catalytic Zn²⁺/Mg²⁺ stripped and unmodelled; no waters, dynamics or induced fit.
2. Only PDE7A was docked. Selectivity claims require at minimum PDE4 and PDE3 counter-docking, and preferably enzyme data; none is presented.
3. Vina noise (±1–2 kcal/mol) is comparable to the rolipram–BRL-50481 gap (1.46); the direction, not the exact magnitude, is the finding, and it aligns with the known pharmacology.
4. Pipeline leads are essentially dissimilar to BRL-50481 (similarity 0.07–0.08); their ChEMBL provenance is PDE7A-annotated, but no potency values are asserted for them here.
5. BRL-50481 is a research tool, not a drug; its nitroaromatic group is a developability flag no score here captures.
6. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, selectivity or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled.

## 6. Conclusion

At the correct structure, with the centre audited onto the co-crystallised ligand, rigid docking ranks a PDE4 inhibitor above the selective PDE7 inhibitor it was meant to benchmark against, and rewards four unrelated leads mainly for size and lipophilicity. Docking is triage, not proof; for PDE7A, where selectivity is the whole rationale, single-target docking is not even triage. The enzyme panel decides.

## 7. Policy implications

**Decision-maker:** the Drug Regulatory Authority of Pakistan (DRAP) leadership, with the Pakistan Chest Society guideline committees. **Exact change:** before any future PDE-inhibitor product (selective or dual PDE4/7) is registered or guideline-endorsed for asthma or COPD in Pakistan, require the isoform selectivity panel (PDE7A/PDE4/PDE3 at minimum) and the human-cell additivity data to be part of the submitted dossier summary, rather than potency against a single isoform; and direct public research funders to apply the same panel requirement to grant proposals claiming PDE7 selectivity from computation alone. **Reversal condition:** if a registered PDE7-targeting product accumulates post-marketing evidence that single-isoform potency predicted its clinical tolerability, the panel requirement can be relaxed. The principle is *hifz al-nafs* (protection of life) with *'adl* (justice) in access: patients with under-diagnosed asthma [1] should not bear the cost and side-effects of a "selective" drug whose selectivity was never measured. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for phosphodiesterase policy, and no classical authority addressed isoform selectivity). A selectivity claim without a selectivity measurement safeguards none of the five.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Razzaq S, Nafees AA, Rabbani U, et al. Epidemiology of asthma and associated factors in an urban Pakistani population: Adult Asthma Study-Karachi. *BMC Pulm Med*. 2018;18:184. doi:10.1186/s12890-018-0753-y.
2. Smith SJ, Cieslinski LB, Newton R, et al. Discovery of BRL 50481 [3-(N,N-dimethylsulfonamido)-4-methyl-nitrobenzene], a selective inhibitor of phosphodiesterase 7: in vitro studies in human monocytes, lung macrophages, and CD8+ T-lymphocytes. *Mol Pharmacol*. 2004;66(6):1679–1689. doi:10.1124/mol.104.002246. PMID: 15371556.
3. RCSB Protein Data Bank. 1ZKL: High-affinity cAMP-specific phosphodiesterase 7A catalytic domain (residues 130–482) with 3-isobutyl-1-methylxanthine (1.67 Å). Accessed 21 December 2026.
4. ChEMBL target CHEMBL3012 (human PDE7A, component Q13946), verified live 21 December 2026. UniProt Q13946 (PDE7A_HUMAN).
5. PubChem compound records: BRL-50481 CID 2921148; IBMX CID 3758; rolipram CID 5092; theophylline CID 2153. Accessed 21 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON and logs), including the centre audit, are retained in the project workspace (`hidden_files/dock-HP-257-2026-12-21.json`, `dock-HP-257-2026-12-21-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
