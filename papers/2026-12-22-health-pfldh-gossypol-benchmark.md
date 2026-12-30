# The Pipeline Docked Human G6PD Instead of the Malaria Enzyme, and Chloroquine Outscores the Co-Crystallised Inhibitor at PfLDH (1LDG): A Centre-Audited Vina Benchmark

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 22 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

*Plasmodium falciparum* lactate dehydrogenase (PfLDH) regenerates NAD+ for parasite glycolysis and has no approved inhibitor; gossypol and oxamate are literature inhibitors only. We asked whether a standard automated docking pipeline can benchmark PfLDH ligands against gossypol. It failed identity audit completely: UniProt resolution returned human glucose-6-phosphate dehydrogenase (G6PD, P11413), the ChEMBL target was human G6PD (CHEMBL5347), and docking ran into the human G6PD Canton-variant structure 6JYU. Its leads are human G6PD ligands, not PfLDH leads — a dangerous substitution in malaria, where G6PD deficiency governs primaquine safety. Re-docking at the correct structure, the PfLDH–NADH–oxamate complex 1LDG (1.74 Å, centre audited on the oxamate centroid with NADH excluded), inverted pharmacology: the negative control chloroquine scored −6.97 kcal/mol and the best pipeline lead −7.24, while the co-crystallised inhibitor oxamate scored −4.75, the natural substrate pyruvate −4.52, and gossypol −3.44 with a catechol PAINS alert and a clashing third pose (+32.65). Score here tracks molecular size in a small polar pocket, not inhibition. The next step is a PfLDH enzyme assay with human LDH and G6PD counter-screens. The claim would be refuted if a single-format PfLDH assay showed chloroquine inhibiting PfLDH below 10 µmol/L, or oxamate failing to inhibit it under the same conditions.

**Keywords:** PfLDH; gossypol; oxamate; *Plasmodium falciparum*; malaria; G6PD; glycolysis; molecular docking; AutoDock Vina; target audit

## 1. Introduction

Blood-stage *P. falciparum* is an obligate glycolytic organism: it lacks a functional TCA cycle for ATP production in the erythrocyte stage and depends on lactate dehydrogenase to regenerate NAD+ from NADH, excreting lactate as waste. PfLDH differs from human LDH isoforms in its substrate-binding loop and kinetics, which has made it a long-standing antimalarial target and, separately, the antigen in malaria rapid diagnostic tests. No PfLDH inhibitor is approved. Oxamate, a pyruvate analogue, is the classic weak inhibitor co-crystallised in 1LDG [1]; gossypol, a cottonseed polyphenol, is reported active against *P. falciparum* isolates and PfLDH in the older literature but carries toxicity and assay-interference baggage [2].

The identity trap here is unusually consequential. Human G6PD deficiency is common in malaria-endemic populations, including Pakistan, and it determines whether primaquine radical cure for *P. vivax* is safe or haemolytic. A pipeline that silently substitutes human G6PD for a parasite glycolytic enzyme is not making a harmless naming error; it is pointing lead discovery at the one human enzyme malaria pharmacology must not inhibit.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark PfLDH ligands against gossypol well enough to prioritise compounds for enzyme testing. **Causal identification: association only.** Docking scores are computational associations with a crystal structure; they cannot establish binding, inhibition, antiparasitic activity, or clinical benefit.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 22 December 2026 plus the computation below. Every reference was verified against its Europe PMC or publisher record on that date; no citation, PMID or DOI is invented.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 22 December 2026 with target "L-lactate dehydrogenase (*Plasmodium falciparum*)" and query compound gossypol (PubChem CID 3503). UniProt resolution returned P11413 — human glucose-6-phosphate 1-dehydrogenase (G6PD, 515 residues). The ChEMBL step retrieved 35 bioactivities for CHEMBL5347, verified live the same day as human G6PD (component P11413). The 26 ranked leads (similarities to gossypol only 0.07–0.13; gossypol itself ranked 20th) are human G6PD ligands. Docking then ran into PDB 6JYU, verified as the human G6PD Canton-variant crystal structure (1.89 Å), where gossypol scored −8.44 kcal/mol. Every step reported success. The intended target is PfLDH, UniProt Q27743. The pipeline's leads are retained below only as labelled human G6PD ligands.

### 2.3 Benchmark re-dock at the correct structure

The benchmark was re-run on PDB 1LDG, the PfLDH–NADH–oxamate complex (1.74 Å; DBREF Q27743, *P. falciparum*) [1]. HETATM audit: NADH (NAI, 44 atoms) and oxamate (OXM, 6 atoms). The grid centre (24.97, 22.99, 41.92) is the oxamate centroid recomputed from the HETATM records, with the larger NADH cofactor excluded. Compounds: gossypol (query); the pipeline's top five leads; oxamate (CID 974), the co-crystallised substrate-analogue inhibitor; pyruvate (CID 1060), the natural substrate; and chloroquine (CID 2719), an approved antimalarial with a haem-detoxification mechanism, as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid, oxamate-bound PfLDH conformation with NADH and waters removed; the substrate pocket is small and polar, evolved for an 88-Da substrate, so larger hydrophobic ligands score by burial and clash avoidance rather than by the hydrogen-bond network that makes oxamate an inhibitor. Gossypol (MW 518.6, logP 6.38, three Lipinski violations) triggered a catechol PAINS alert. No enzyme, parasite, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL1703503 | pipeline lead (human G6PD ligand) | −7.24 | 252.3 | 2.92 | none |
| Chloroquine | negative control (haem-target drug) | −6.97 | 319.9 | 4.81 | none |
| CHEMBL327502 | pipeline lead (human G6PD ligand) | −6.92 | 257.3 | 3.06 | none |
| CHEMBL1717420 | pipeline lead (human G6PD ligand) | −6.77 | 273.3 | 3.81 | none |
| CHEMBL3359046 | pipeline lead (human G6PD ligand) | −6.36 | 379.2 | 3.61 | none |
| CHEMBL5197333 | pipeline lead (human G6PD ligand) | −6.11 | 329.4 | 3.46 | none |
| Oxamate | co-crystallised PfLDH inhibitor | −4.75 | 89.1 | −1.44 | none |
| Pyruvate | natural substrate | −4.52 | 88.1 | −0.34 | none |
| Gossypol | literature PfLDH inhibitor (query) | −3.44 | 518.6 | 6.38 | catechol_A |

The hypothesis fails at both levels. Identity: the pipeline docked a human red-cell enzyme — the enzyme whose deficiency makes primaquine dangerous — and reported gossypol at −8.44 kcal/mol against it; without the audit, this paper would have presented human G6PD docking as antimalarial discovery, with leads optimised toward a human safety liability. Scoring: at the correct PfLDH structure the ranking inverts pharmacology. Chloroquine, which does not inhibit PfLDH, outscores the co-crystallised inhibitor oxamate by 2.22 kcal/mol; every discarded G6PD lead outscores oxamate and pyruvate; and gossypol, the literature inhibitor, scores worst (−3.44) with a clashing pose (+32.65) showing it cannot fit the oxamate pocket at all — consistent with gossypol acting, if at all, at the NADH site or through promiscuous polyphenol mechanisms, and with its catechol PAINS alert. The substrate and its analogue anchor the bottom of the table because they are small: at PfLDH, Vina score is a size proxy, and a screen ranked by score alone would enrich for chloroquine-like non-inhibitors.

## 4. Discussion

The reframe is that PfLDH exposes the two failure modes this series keeps finding, in their most dangerous combination. Provenance failure here is not a wrong species of the same enzyme (as with PfFabI/*E. coli* FabI in today's companion paper) but a wrong enzyme in the same metabolic neighbourhood — dehydrogenase for dehydrogenase — landing on a human protein with direct malaria-safety relevance. The mechanical fix stands: match ChEMBL component accession to intended UniProt accession (Q27743) before ranking anything, and treat any human-enzyme hit in a pathogen-target run as a stop signal, not a result. Scoring failure is pocket-driven: a small polar substrate site cannot be benchmarked by raw Vina score across chemotypes of different sizes. Ligand-efficiency normalisation, or restricting comparison to substrate-sized analogues, is the minimum correction; oxamate's −4.75 at MW 89 is efficient binding that the raw table buries.

Testable hypotheses: (i) oxamate inhibits recombinant PfLDH in a NADH-oxidation assay at millimolar potency consistent with the literature, while chloroquine shows no inhibition below 100 µmol/L; (ii) gossypol's PfLDH inhibition, if reproduced, is detergent-sensitive and non-competitive with pyruvate, consistent with aggregation/PAINS behaviour rather than oxamate-site binding; (iii) the five pipeline leads inhibit human G6PD or human LDH at concentrations below any PfLDH activity, confirming the safety-liability direction. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, express PfLDH (Q27743) and reproduce oxamate/pyruvate kinetics in a spectrophotometric NADH assay; weeks 4–7, dose–response for chloroquine, gossypol (± detergent) and the five leads, with human LDH-A and G6PD counter-screens run in parallel, not as an afterthought; weeks 8–10, blood-stage *P. falciparum* growth assay only for compounds with selective enzyme activity; weeks 11–12, write up negatives with positives. Selectivity over human G6PD is a gate, not a discussion point.

## 5. Limitations

1. The pipeline's target was human G6PD (P11413/CHEMBL5347/6JYU), not PfLDH (Q27743); its leads are human-enzyme ligands and no PfLDH lead claim is made for them.
2. One rigid oxamate-bound conformation (1LDG, 1.74 Å), one centre, one protocol; NADH removed, so NADH-site binders such as gossypol are docked into the wrong pocket by design and their scores are uninterpretable as affinity.
3. Raw Vina scores across a 6-fold MW range in a small polar pocket track size, not inhibition; no ligand-efficiency correction was applied to the headline ranking, deliberately, to show the failure.
4. Gossypol carries a catechol PAINS alert, three Lipinski violations and known toxicity; it is a literature reference, not a lead.
5. No human LDH/G6PD selectivity, cellular, or safety data were generated; the G6PD counter-screen is proposed, not performed.
6. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, antiparasitic activity or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled.

## 6. Conclusion

Asked for a malaria glycolytic enzyme, the pipeline docked the human enzyme that governs primaquine safety; corrected to real PfLDH, its ranking puts chloroquine above the co-crystallised inhibitor and the literature inhibitor last. Docking is triage, not proof — and unaudited, it is a safety hazard wearing a malaria label. The PfLDH assay, with G6PD counter-screen, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH) malaria programme, with the Higher Education Commission (HEC). **Exact change:** make target-provenance verification — intended UniProt accession matched to ChEMBL component accession and PDB DBREF, with human-enzyme substitution treated as a stop signal — a condition of public funding for computational antimalarial reports, and require G6PD counter-screening in any PfLDH/glycolysis claim, mirroring the G6PD testing discipline primaquine policy already demands. **Reversal condition:** if independent audits show provenance errors have disappeared from funded reports, the provenance condition can be retired; the G6PD counter-screen should not be. The principle is *hifz al-nafs* (protection of life): in a *P. vivax*-endemic country, research that drifts toward inhibiting human G6PD endangers the same patients primaquine policy protects. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for malaria policy, and no classical authority addressed PfLDH). Provenance checks and safety counter-screens are how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. RCSB Protein Data Bank. 1LDG: *Plasmodium falciparum* L-lactate dehydrogenase complexed with NADH and oxamate (1.74 Å); 6JYU: Crystal structure of human G6PD Canton (1.89 Å). Accessed 22 December 2026.
2. Chirawurah JD, Ansah F, Amenga-Etego L, et al. Gossypol, a natural product has good antimalarial activity against *Plasmodium falciparum* clinical isolates. Europe PMC record, accessed 22 December 2026.
3. Mansoor A, Narjis G, Abdelmalek IB, Firasat S, Naz I, Afshan K. Malaria epidemiology and *Plasmodium* species-specific antimalarial treatment patterns among RDT-confirmed cases in Northwestern Pakistan. *Trop Med Infect Dis*. 2026. doi:10.3390/tropicalmed11070194. PMID: 42506764.
4. UniProt Q27743 (PfLDH, *P. falciparum*) and P11413 (human G6PD); ChEMBL target CHEMBL5347 (human G6PD, component P11413) — retrieved in error by the pipeline, verified live 22 December 2026.
5. PubChem compound records: gossypol CID 3503; oxamic acid CID 974; pyruvic acid CID 1060; chloroquine CID 2719. Accessed 22 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the wrong-enzyme retrieval and the corrected 1LDG benchmark with HETATM centre audit, are retained in the project workspace (`hidden_files/dock-HP-252-2026-12-22.json`, `dock-HP-252-2026-12-22-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
