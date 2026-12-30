# Sub-Nanomolar Leads, a Weaker Co-Crystal Ligand: Amlexanox, BX-795 and Pipeline Leads at TBK1 (4EUU)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 27 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

TANK-binding kinase 1 (TBK1) sits at the junction of innate immunity, autophagy and metabolic inflammation, and its inhibitor amlexanox improved obesity-related metabolic dysfunction in mice; no selective TBK1 inhibitor is approved. We asked whether a standard automated docking pipeline can benchmark TBK1 ligands against amlexanox. Identity audit passed: UniProt Q9UHD2 (human TBK1), ChEMBL CHEMBL5408 (single-protein component Q9UHD2). The benchmark used PDB 4EUU, the 1.8 Å human TBK1 kinase domain complexed with BX-795, centred on the co-crystallised BX-795 (BX7, chain A). Docking gave pipeline lead CHEMBL5955330 −11.99 kcal/mol, CHEMBL5413962 −11.37, CHEMBL5914403 −11.34, CHEMBL6017702 −10.57, BX-795 −10.19, the casein kinase 2 inhibitor silmitasertib −9.33 as a wrong-kinase control, amlexanox −9.06 and −9.05 in duplicate, and metformin −4.78 as negative control. The four leads carry ChEMBL-recorded TBK1 IC50 values of 0.558–0.9 nM, yet their docked spread and their margin over BX-795 sit inside Vina's ±1–2 kcal/mol noise, so the table cannot rank potency or selectivity. The claim would be refuted if a single-format TBK1 kinase assay, with IKKε and CK2 counter-screens, reproduced the docked order with silmitasertib inactive at TBK1.

**Keywords:** TBK1; amlexanox; BX-795; innate immunity; molecular docking; AutoDock Vina; benchmark; kinase selectivity

---

## 1. Introduction

TBK1 is a serine/threonine kinase activated downstream of Toll-like receptors and cytosolic nucleic-acid sensors; it phosphorylates interferon regulatory factors IRF3 and IRF7 and thereby drives type I interferon production, and it also regulates autophagy adaptors and metabolic inflammatory signalling. That breadth makes it attractive and dangerous in equal measure: the same kinase that might be dampened in chronic inflammation is required for antiviral defence, and human TBK1 loss-of-function variants are associated with neurodegeneration. Reilly and colleagues showed that amlexanox, a drug long used for aphthous ulcers and asthma in some markets, inhibits TBK1 and the related kinase IKKε and improves obesity-related metabolic dysfunction in mice [1]. Amlexanox is therefore a dual TBK1/IKKε inhibitor with a metabolic phenotype in animals, not a selective TBK1 probe and not an approved TBK1 therapy. BX-795 is an earlier experimental TBK1/IKKε inhibitor whose complex with the human TBK1 kinase domain defines the structure used here [2]. Reviews of TBK1 in cancer and anticancer immunity underline the same tension: inhibiting TBK1 may help a tumour evade interferon signalling even as it suppresses inflammatory pathways [3]. A docking pipeline that reports new TBK1 leads owes a benchmark against amlexanox, against the co-crystallised ligand BX-795, and against a wrong-kinase control that should score poorly if the protocol carries any kinase specificity.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark TBK1 ligands against amlexanox well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, kinase inhibition, selectivity, interferon suppression, metabolic benefit, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 27 December 2026 plus the computation below. Every reference was verified against its Europe PMC, RCSB or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing TBK1, interferon signalling or kinase inhibition; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 27 December 2026 with target "Serine/threonine-protein kinase TBK1 (TBK1)" and query compound amlexanox (PubChem CID 2161). Identity audit passed. UniProt resolved to Q9UHD2, human TBK1, 729 residues. ChEMBL target CHEMBL5408 was verified live as the single-protein target "Serine/threonine-protein kinase TBK1", *Homo sapiens*, with sole component Q9UHD2. Forty-six bioactivities were retrieved and 26 leads ranked. The top distinct leads were CHEMBL5914403 (similarity to amlexanox 0.143, ChEMBL-recorded IC50 0.9 nM), CHEMBL5413962 (0.132, 0.8 nM), CHEMBL6017702 (0.130, 0.821 nM) and CHEMBL5955330 (0.131, 0.558 nM). Those recorded values are ChEMBL assay records, not measurements made here, and their assay formats were not re-audited. Their low similarity to amlexanox is itself a finding: the ranked list is dominated by larger, dissimilar chemotypes, so "amlexanox-like lead" would be a false description of any of them.

### 2.3 Benchmark re-dock with class and wrong-kinase controls

Structure 4EUU is the human TBK1 kinase domain, phosphorylated on Ser172, complexed with BX-795 at 1.8 Å [2]. HETATM audit: the file contains two chains, each with co-crystallised BX-795 (residue BX7), glycerol, sulfate, iodide and waters, and a phosphoserine SEP 172 in each chain. The grid centre (−0.45, −9.90, 9.00) is the chain-A BX7 centroid; SEP is a modified residue and glycerol/sulfate are crystallisation additives, so all were excluded from centre selection — centring on SEP would have benchmarked the activation segment, not the ATP pocket. Compounds: amlexanox (query, docked twice across the pipeline and benchmark runs); the four pipeline leads above; BX-795 (CID 10077147), the co-crystallised TBK1/IKKε inhibitor; silmitasertib (CID 24748573), a casein kinase 2 inhibitor included deliberately as wrong-kinase control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert. Three leads exceed 500 Da (CHEMBL5914403, 568.6; CHEMBL5955330, 591.6) or carry logP above 4.7, which matters for interpretation below.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise; amlexanox's duplicate scores (−9.06, −9.05) show tight reproducibility, which is not the same as accuracy. The receptor is one rigid, Ser172-phosphorylated kinase-domain conformation crystallised with BX-795 itself, so the pocket shape may favour BX-795-like poses. ATP competition at cellular ATP concentrations, IKKε selectivity — the distinction amlexanox itself does not make [1] — kinome-wide off-targets, interferon-pathway consequences, and the neurodegeneration risk implied by TBK1 loss of function are all unmodelled. No binding, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL5955330 | pipeline lead, similarity 0.131, recorded IC50 0.558 nM | −11.99 | 591.6 | 4.77 | none |
| CHEMBL5413962 | pipeline lead, similarity 0.132, recorded IC50 0.8 nM | −11.37 | 463.5 | 5.07 | none |
| CHEMBL5914403 | pipeline lead, similarity 0.143, recorded IC50 0.9 nM | −11.34 | 568.6 | 3.37 | none |
| CHEMBL6017702 | pipeline lead, similarity 0.130, recorded IC50 0.821 nM | −10.57 | 454.5 | 4.95 | none |
| BX-795 | co-crystallised TBK1/IKKε inhibitor | −10.19 | 591.5 | 4.75 | none |
| Silmitasertib | CK2 inhibitor (wrong kinase) | −9.33 | 349.8 | 4.88 | none |
| Amlexanox | TBK1/IKKε inhibitor (query, two docks) | −9.06 / −9.05 | 298.3 | 2.75 | none |
| Metformin | negative control | −4.78 | 129.2 | −1.24 | none |

Three readings are honest and one is not. First, the coarse separation works: every kinase inhibitor docked, including the wrong-kinase control, scores between −9.05 and −11.99, while the small negative control metformin scores −4.78. Second, the fine order does not work. The four leads carry recorded IC50 values within a factor of two of each other (0.558–0.9 nM) yet spread across 1.42 kcal/mol in docking, and BX-795 — the ligand whose experimental complex defines the grid — finishes behind all four. On the ±1–2 kcal/mol yardstick the leads, BX-795 and silmitasertib are indistinguishable as a ranking. Third, size is doing quiet work: amlexanox (MW 298.3) is the smallest inhibitor docked and finishes last among inhibitors, while the top lead is nearly twice its mass; Vina rewards buried hydrophobic surface, so a small rigid query starts with a structural handicap in this pocket. The dishonest reading would be "CHEMBL5955330 beats amlexanox by 2.93 kcal/mol and is therefore the better TBK1 drug." The recorded sub-nanomolar IC50 is a reason to test that compound in a kinase assay; the docked margin over a much smaller dual inhibitor is not evidence of superiority, selectivity, or safety. The honest claim template is: "CHEMBL5955330 docked within noise of BX-795 and of three other recorded TBK1 actives at 4EUU; TBK1 inhibition, IKKε selectivity and interferon consequences are untested here."

## 4. Discussion

The reframe is that this benchmark's most useful rows are its controls. BX-795 anchors the pocket experimentally, and a protocol that ranks four dissimilar leads ahead of the co-crystallised ligand has shown pocket compatibility, not improved binding. Silmitasertib, developed against CK2, docks at −9.33 — ahead of amlexanox — so the protocol also cannot separate a wrong-kinase inhibitor from the query drug at this pocket. Kinase ATP pockets are homologous by design, and TBK1 drug development struggles precisely with the selectivity this table cannot measure: TBK1 versus IKKε, and both versus the wider kinome [1,3]. That struggle is the real pharmacology. A metabolic or anti-inflammatory TBK1 therapy must suppress chronic signalling without disabling antiviral interferon responses, in tissues where TBK1 also supports autophagy and neuronal survival. No row in this table speaks to that window. Two correctable choices contribute to the flat result. First, raw scores favour large lipophilic molecules, so lead claims should be reported with molecular weight, or as size-normalised efficiency, before the word "better" is used; by that measure amlexanox is among the most efficient compounds in the table, not the weakest. Second, the pipeline leads have low similarity to the query (0.130–0.143), so similarity ranking retrieved unrelated larger actives, whose scores cannot be read as scaffold improvements on amlexanox.

Testable hypotheses: (i) in a single-format TBK1 kinase assay, the four leads inhibit TBK1 at low nanomolar concentrations while silmitasertib is substantially weaker, reversing the docked specificity order; (ii) BX-795 and amlexanox inhibit IKKε comparably to TBK1, confirming that neither is a selective anchor; (iii) the leads suppress IRF3 phosphorylation in cells only at concentrations that also blunt interferon induction, defining the therapeutic window docking cannot see. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish a TBK1 kinase assay with BX-795 and amlexanox controls; weeks 4–7, dose–response for the four leads; weeks 8–10, IKKε and CK2 counter-screens including silmitasertib; weeks 11–12, write up with the wrong-kinase control stated in the abstract. Only a selective TBK1 inhibitor earns further work.

## 5. Limitations

1. One rigid, Ser172-phosphorylated TBK1 conformation (4EUU, 1.8 Å) crystallised with BX-795; pocket bias toward BX-795-like poses is possible and unquantified.
2. A CK2 inhibitor outscored amlexanox at TBK1; kinase specificity of this protocol is not demonstrated.
3. Raw Vina scores favour large molecules; amlexanox (MW 298.3) is the smallest inhibitor docked and finishes last among inhibitors.
4. Pipeline leads have low similarity to amlexanox (0.130–0.143); they are not amlexanox analogues and must not be described as such.
5. Recorded ChEMBL IC50 values (0.558–0.9 nM) come from source assays whose formats were not re-audited here.
6. IKKε selectivity, kinome off-targets, interferon suppression and neurodegeneration risk cannot be inferred from docking.
7. Amlexanox and BX-795 are dual TBK1/IKKε tools; no approved selective TBK1 inhibitor exists to anchor the scale.
8. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, selectivity, efficacy or safety.
9. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses TBK1; that gap is named, not filled.

## 6. Conclusion

At an audited TBK1 centre, four recorded sub-nanomolar leads, the co-crystallised ligand and a CK2 inhibitor all dock within or near noise of each other, and the CK2 inhibitor beats amlexanox. Those control rows are the yardstick every claim from this protocol must clear. Docking is triage, not proof; the kinase assay, with its counter-screens, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports on kinase targets to dock the co-crystallised ligand and a wrong-kinase control inhibitor under the same protocol, to report molecular weight and query similarity beside every lead claim, and to state the controls' scores next to any lead presented as selective. **Reversal condition:** if independent audits show co-crystal and wrong-kinase controls with size/similarity reporting are routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients with obesity-related metabolic disease, for whom TBK1/IKKε inhibition showed benefit in mice [1], and patients who depend on TBK1-driven interferon defence against viruses, are both harmed by inflated selectivity claims that divert scarce laboratory resources. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for kinase policy, and no classical authority addressed TBK1). Honest control reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Reilly SM, Chiang SH, Decker SJ, Chang L, Uhm M, Larsen MJ, et al. An inhibitor of the protein kinases TBK1 and IKK-ε improves obesity-related metabolic dysfunctions in mice. *Nature Medicine*. 2013. doi:10.1038/nm.3082. PMID: 23396211.
2. RCSB Protein Data Bank. 4EUU: Structure of BX-795 complexed with human TBK1 kinase domain phosphorylated on Ser172 (1.8 Å). Accessed 27 December 2026.
3. Runde AP, Mack R, S J PB, Zhang J. The role of TBK1 in cancer pathogenesis and anticancer immunity. *Journal of Experimental & Clinical Cancer Research*. 2022. doi:10.1186/s13046-022-02352-y. PMID: 35395857.
4. UniProt Q9UHD2 (human TBK1); ChEMBL target CHEMBL5408 (single-protein component Q9UHD2) — verified live 27 December 2026.
5. PubChem compound records: amlexanox CID 2161; BX-795 CID 10077147; silmitasertib CID 24748573; metformin CID 4091. Accessed 27 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on chain-A BX7 with SEP exclusion in 4EUU, are retained in the project workspace (`hidden_files/dock-HP-255-2026-12-27.json`, `health-papers-agent/extra-HP-255.json`) and are available from the author on request. No new experimental data were generated.
