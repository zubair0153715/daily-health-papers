# Docking at a Sugar, Not the Enzyme: A Glycan-Centre Audit Failure and Zn-Centred Re-Dock at Carbonic Anhydrase IX (6Y74)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 26 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Carbonic anhydrase IX (CA9/CAIX) is a hypoxia-induced, membrane-associated zinc metalloenzyme that helps tumour cells regulate pH; its selective small-molecule inhibitor SLC-0111 has completed a first-in-human phase 1 study, but no CA9 inhibitor is approved. We asked whether a standard automated docking pipeline can benchmark CA9 ligands against SLC-0111 and acetazolamide. Identity audit passed for the target — UniProt Q16790 (human CA9), ChEMBL CHEMBL3594 (single-protein component Q16790) — but failed for the docking site: the pipeline selected PDB 6Y74 (1.53 Å), an apo CA9 catalytic-domain structure containing no drug ligand, and its centre-selection fallback placed the grid on an N-acetylglucosamine (NAG) glycan centroid, 20.7 Å from the catalytic zinc. Every pipeline score therefore describes binding to a sugar-decorated surface patch, not the active site (acetazolamide −4.20 kcal/mol). A corrective re-dock of the identical compound set into a zinc-centred box gave SLC-0111 −7.50, pipeline lead CHEMBL4579465 −7.62, dorzolamide (a CA2 glaucoma drug, wrong-isoform control) −6.94, leads CHEMBL4567746 −6.55 and CHEMBL4160627 −6.54, acetazolamide −6.27/−6.29, and metformin −5.23 kcal/mol as negative control. The corrected table is internally sensible — the phase 1 CA9 inhibitor and the largest lead top it, the negative control trails — but all sulfonamide scores sit within or near Vina's ±1–2 kcal/mol noise, Vina does not model the sulfonamide–zinc coordination bond that dominates real CA9 affinity, and the wrong-isoform control scores mid-table, so no potency or isoform-selectivity ranking is supported. The claim would be refuted if a stopped-flow CA9 inhibition assay, with a CA2 counter-screen, reproduced the docked order with dorzolamide clearly weakest among the sulfonamides.

**Keywords:** carbonic anhydrase IX; CA9; SLC-0111; acetazolamide; dorzolamide; molecular docking; AutoDock Vina; centre audit; glycan; benchmark

---

## 1. Introduction

Carbonic anhydrases catalyse the reversible hydration of carbon dioxide. The membrane-associated isoform CA9 is strongly induced by hypoxia in many solid tumours, where it contributes to extracellular acidification and intracellular pH control, and it is largely absent from most normal tissues — the combination that makes it an oncology target. SLC-0111, a ureido-substituted benzenesulfonamide selective for CA9/CA12, was the first selective small-molecule CA9 inhibitor tested in patients: in a first-in-human phase 1 study in advanced solid tumours, no dose-limiting toxicities were reported and 1,000 mg/day was taken forward as the recommended phase 2 dose; it remains investigational and unapproved [1]. Acetazolamide, the classical pan-carbonic-anhydrase inhibitor, and dorzolamide, a CA2-directed glaucoma drug, are the natural comparators: one non-selective, one aimed at the wrong isoform. A docking pipeline that reports a new CA9 lead owes a comparison against these compounds under one protocol — and, as this paper shows, an audit that the grid was placed on the enzyme's active site at all.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark CA9 ligands against SLC-0111 well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, enzyme inhibition, isoform selectivity, efficacy, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 26 December 2026 plus the computation below. Every reference was verified against its Europe PMC, PubMed or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing carbonic anhydrases or tumour pH regulation; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 26 December 2026 with query compound acetazolamide (PubChem CID 1986). A first run with target text "Carbonic anhydrase 9" resolved UniProt to P23280, carbonic anhydrase 6 — the wrong isoform — and was discarded; the run reported here used "Carbonic anhydrase IX" and resolved correctly to Q16790, human carbonic anhydrase 9 (gene CA9, 459 residues). ChEMBL target CHEMBL3594 was verified live as the single-protein target "Carbonic anhydrase 9", *Homo sapiens*, sole component Q16790. Sixty bioactivities were retrieved and 26 leads ranked; excluding the query itself (which reappears as CHEMBL20, acetazolamide), the top distinct leads were CHEMBL4567746 (similarity 0.196), CHEMBL4160627 (0.175) and CHEMBL4579465 (0.169), all ChEMBL-recorded CA9 actives whose recorded assay values were not relied upon here. Pipeline docking selected PDB 6Y74 and reported success for every ligand.

### 2.3 Centre audit — the failure

Structure 6Y74 is the human CA9 catalytic domain at 1.53 Å [2]. HETATM audit of the PDB file shows it is an **apo** structure: the only hetero groups are the catalytic zinc ions (chains A and B), chloride ions, acetate, waters, and N-linked glycans (NAG/BMA, chains C and D). There is no co-crystallised drug ligand. The pipeline's centre selector excludes glycans, cofactors and ions, but when nothing survives the exclusions it falls back to the largest remaining HETATM group — here an NAG glycan (chain C, residue 1), centroid (−2.55, −4.65, 13.93), which matches the pipeline's reported centre exactly. The catalytic zinc of chain A sits at (1.44, 5.34, 31.62): the grid centre was **20.7 Å from the active site**, and the 22.5 Å box barely reached the zinc. All pipeline affinities (acetazolamide −4.20; leads −5.16, −5.06, −3.94 kcal/mol) are therefore measurements at a glycan surface patch and are reported only as an audit artefact.

### 2.4 Corrective Zn-centred re-dock

The identical compound set was re-docked with the box centred on the chain A catalytic zinc (1.44, 5.34, 31.62): acetazolamide (query, twice, once via its ChEMBL identity CHEMBL20); the three pipeline leads; SLC-0111 (CID 310360), the phase 1 CA9 inhibitor [1]; dorzolamide (CID 5284549), a CA2 glaucoma drug included deliberately as a wrong-isoform control; and metformin (CID 4091) as negative control. Protocol unchanged: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.5 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. More importantly for this target, Vina's scoring function does not model metal coordination: the deprotonated sulfonamide nitrogen–zinc bond is the dominant interaction in real carbonic anhydrase inhibition, and it is absent from every score below. The receptor is one rigid apo conformation, so pocket side-chains are not in an inhibitor-bound arrangement. Isoform selectivity (CA9 vs CA2/CA12), membrane context, tumour pH effects and cellular activity are all unmodelled. No binding, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Glycan-centre Vina | Zn-centre Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|---|
| CHEMBL4579465 | pipeline lead, similarity 0.169 | −5.06 | −7.62 | 439.0 | 1.47 | none |
| SLC-0111 | phase 1 CA9 inhibitor [1] | −5.69 | −7.50 | 309.3 | 2.12 | none |
| Dorzolamide | CA2 drug (wrong isoform) | −5.21 | −6.94 | 324.5 | 0.61 | none |
| CHEMBL4567746 | pipeline lead, similarity 0.196 | −5.16 | −6.55 | 298.3 | −0.14 | none |
| CHEMBL4160627 | pipeline lead, similarity 0.175 | −3.94 | −6.54 | 360.9 | 3.21 | none |
| Acetazolamide | query / pan-CA inhibitor (twice) | −4.20 / −4.17 | −6.27 / −6.29 | 222.3 | −0.86 | none |
| Metformin | negative control | −3.43 | −5.23 | 129.2 | −1.24 | none |

Two findings. First, the audit finding: moving the box 20.7 Å from a glycan to the catalytic zinc improves every sulfonamide score by roughly 1.7–2.6 kcal/mol and reorders the table — at the glycan site the negative-control gap was small and the lead order was meaningless; at the zinc site the phase 1 inhibitor and the largest lead top the table and metformin trails, as pharmacology would predict. A pipeline that reports "docking succeeded" without naming what defined its centre can produce a clean-looking, entirely wrong benchmark, and only a HETATM audit catches it. Second, the benchmark finding: even corrected, the table cannot rank. CHEMBL4579465 (−7.62) is the largest molecule docked (MW 439.0) and Vina rewards buried surface; its margin over SLC-0111 (−7.50) is 0.12 kcal/mol, far inside noise. Dorzolamide, aimed at CA2, scores −6.94 — ahead of two pipeline leads and acetazolamide — so this protocol demonstrates no isoform specificity, exactly as expected when the zinc-coordination bond common to all sulfonamides is unmodelled and selectivity is decided by pocket-rim residues the rigid apo structure may not present correctly. The honest claim template is: "CHEMBL4579465 docked within noise of SLC-0111 at the 6Y74 zinc site; CA9 inhibition and isoform selectivity are untested, and the first pipeline table for this target was docked at a glycan."

## 4. Discussion

The reframe is that this benchmark's most useful output is its audit trail, not its lead. Two independent identity failures occurred in one run — the target text first resolved to CA6, and the docking centre then landed on a glycan — and both were caught only because accession and HETATM checks were run before the numbers were believed. Either failure alone would have produced a plausible manuscript about the wrong protein or the wrong site. The fix is mechanical and cheap: reject apo structures for ligand-site docking unless the centre is defined from a named catalytic residue or metal; print the centre-defining HETATM group in every report; and fail loudly, rather than fall back silently, when no drug-like ligand survives the exclusions. On the science, the corrected table supports only triage: CHEMBL4579465 and CHEMBL4567746 are reasonable candidates for a stopped-flow CA9 assay precisely because they are ChEMBL-recorded actives that dock sensibly at the zinc site — not because −7.62 beats −7.50.

Testable hypotheses: (i) in a stopped-flow CO2 hydration assay, SLC-0111 and CHEMBL4579465 inhibit CA9 more potently than acetazolamide, while dorzolamide is the weakest sulfonamide at CA9 and the strongest at CA2, reversing its mid-table docked position; (ii) re-docking into a ligand-bound CA9 structure, rather than apo 6Y74, separates dorzolamide from the CA9-directed compounds; (iii) a centre-audit rule (named HETATM group printed, apo fallback disabled) eliminates glycan/cofactor-centre tables across the series. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish stopped-flow or colorimetric CA9/CA2 assays with acetazolamide and dorzolamide controls; weeks 4–7, dose–response for SLC-0111 and the two top leads; weeks 8–10, CA2/CA12 counter-screens; weeks 11–12, write up with the centre audit stated in the abstract. Only a CA9-selective inhibitor earns further work.

## 5. Limitations

1. The pipeline's first table was docked at an NAG glycan 20.7 Å from the catalytic zinc in an apo structure; those scores are an audit artefact, not evidence.
2. The corrective table uses one rigid apo conformation (6Y74, 1.53 Å); inhibitor-bound pocket geometry is not represented.
3. Vina does not model sulfonamide–zinc coordination, the dominant interaction in carbonic anhydrase inhibition; absolute scores are not comparable to measured affinities.
4. A CA2 drug scored mid-table at CA9; isoform specificity of this protocol is not demonstrated.
5. Raw Vina scores favour large molecules; the top-scoring lead is the largest compound docked, and no size normalisation was applied.
6. SLC-0111 is investigational; no approved CA9 inhibitor exists to anchor the scale [1].
7. Pipeline leads are ChEMBL-recorded actives of unverified purity and prior art; their recorded assay values were not relied upon.
8. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, selectivity, efficacy or safety.
9. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses carbonic anhydrases; that gap is named, not filled.

## 6. Conclusion

At an audited zinc centre, a phase 1 CA9 inhibitor, three pipeline leads, a wrong-isoform drug and acetazolamide all dock within or near noise of each other — and the pipeline's first attempt docked all of them at a sugar. The memorable number is 20.7 Å: the distance between a reported docking centre and the enzyme it claimed to measure. Docking is triage, not proof; the centre audit comes first, and the enzyme assay, with its counter-screen, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to name the HETATM group or catalytic residue that defined every docking centre, to state whether the structure was apo or ligand-bound, and to include a wrong-isoform or off-target control drug docked under the same protocol, so that a benchmark docked at a glycan — or unable to separate a drug aimed at a different isoform — cannot be presented as target evidence. **Reversal condition:** if independent audits show centre reporting and off-target controls are routine, the requirement can be retired. The principle is *hifz al-'aql* (protection of intellect) alongside *hifz al-nafs* (protection of life): patients with hypoxic solid tumours, for whom SLC-0111's phase 1 safety was real but efficacy unproven [1], are harmed by inflated computational claims that divert scarce laboratory and trial resources. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for oncology policy, and no classical authority addressed carbonic anhydrases). Naming what your grid was centred on is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. McDonald PC, Chia S, Bedard PL, et al. A phase 1 study of SLC-0111, a novel inhibitor of carbonic anhydrase IX, in patients with advanced solid tumors. *American Journal of Clinical Oncology*. 2020;43(7):484–490. doi:10.1097/COC.0000000000000691. PMID: 32251122.
2. RCSB Protein Data Bank. 6Y74: X-ray crystal structure of human carbonic anhydrase IX catalytic domain (1.53 Å), carbonic anhydrase 9, UniProt Q16790; apo structure — hetero groups limited to Zn, Cl, acetate, waters and NAG/BMA glycans. Accessed 26 December 2026.
3. UniProt Q16790 (human carbonic anhydrase 9, CA9); ChEMBL target CHEMBL3594 (single-protein component Q16790) — verified live 26 December 2026.
4. PubChem compound records: acetazolamide CID 1986; SLC-0111 CID 310360; dorzolamide CID 5284549; metformin CID 4091. Accessed 26 December 2026.

## Data availability

Pipeline, supplementary and corrective re-dock raw outputs (JSON), including the glycan-centre audit, are retained in the project workspace (`hidden_files/dock-CA9-2026-12-26.json`, `dock-CA9-2026-12-26-CORRECTED.json`, `dock-CA9-2026-12-26-ZN-REDOCK.json`) and are available from the author on request. No new experimental data were generated.
