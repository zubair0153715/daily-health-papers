# The Pipeline Retrieved a Gut Enzyme's Ligands for a Cancer Epigenetic Target, and Acarbose Scores Within Noise of PF-9363 at KAT6A (8DD5): A Centre-Audited Vina Benchmark

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 22 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Lysine acetyltransferase 6A (KAT6A) is a MYST-family histone acetyltransferase pursued in oncology; PF-9363 is an investigational KAT6A inhibitor, not an approved drug. We asked whether a standard automated docking pipeline can benchmark KAT6A ligands against PF-9363. It failed identity audit twice: UniProt resolution returned a 214-residue KAT6A fragment (C9JJY6) instead of the canonical 2,004-residue protein (Q92794), and the ChEMBL target it retrieved ligands from, CHEMBL2074, is human maltase-glucoamylase, an intestinal digestive enzyme. Its 26 "leads" — silicon-bearing iminosugars with similarity ≈0.12 to PF-9363 — are maltase ligands and were discarded as KAT6A claims. The pipeline found no PDB structure for the fragment and skipped docking. Re-docking at the correct structure, the KAT6A–PF-9363 complex 8DD5 (2.58 Å, centre audited on the PF-9363 ligand), gave WM-8014, a published KAT6A inhibitor, −10.42 kcal/mol; PF-9363 −8.47/−8.27 in duplicate; the wrong-KAT control inobrodib (CBP/p300) −7.61; acarbose, the approved drug for the maltase target the pipeline actually retrieved, −7.50; and the discarded pipeline leads −5.69 to −6.86. Docking separated the two real KAT6A inhibitors from the wrong-target leads, but acarbose and inobrodib sit within Vina's ±1–2 kcal/mol noise of PF-9363. The next step is a KAT6A acetyltransferase assay, not a larger screen. The claim would be refuted if a single-format KAT6A assay showed acarbose or inobrodib inhibiting KAT6A below 10 µmol/L, or WM-8014 failing to inhibit it under the same conditions.

**Keywords:** KAT6A; PF-9363; WM-8014; histone acetyltransferase; epigenetics; oncology; molecular docking; AutoDock Vina; negative control; target audit

## 1. Introduction

KAT6A (also called MOZ) acetylates histone H3 lysines and drives transcriptional programmes that are amplified or translocated in several cancers, which has made KAT6A/B inhibition an active oncology strategy [1,2]. No KAT6A inhibitor is approved; PF-9363 and WM-8014 are investigational tool/clinical-stage chemotypes, and any paper implying an approved KAT6A drug exists is wrong [3]. KAT6A is also a hard crystallographic target, with inhibitor co-crystal structures only recently tackled systematically [4] — one of them, 8DD5, is the KAT6A–PF-9363 (CTx-648) complex used here [5].

That difficulty is exactly where automated pipelines earn or lose trust. A 2,004-residue multidomain protein, fragment entries in UniProt, and a ChEMBL fallback that defaults to a digestive enzyme are all traps a name-based workflow can fall into silently.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark KAT6A ligands against PF-9363 well enough to prioritise compounds for enzyme testing. **Causal identification: association only.** Docking scores are computational associations with a crystal structure; they cannot establish binding, inhibition, anticancer activity, or clinical benefit.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 22 December 2026 plus the computation below. Every reference was verified against its Europe PMC or publisher record on that date; no citation, PMID or DOI is invented.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 22 December 2026 with target "Lysine acetyltransferase 6A (KAT6A)" and query compound PF-9363 (PubChem CID 155411202). UniProt resolution returned C9JJY6, a 214-residue human KAT6A fragment with no recommended name, instead of canonical Q92794 (2,004 residues, "Histone acetyltransferase KAT6A"). The ChEMBL step retrieved 55 bioactivities for CHEMBL2074, verified live the same day as **human maltase-glucoamylase** (component O43451) — the same wrong-target fallback this series recorded for MurA on 21 December 2026. The 26 ranked leads are therefore maltase-glucoamylase ligands (top similarities to PF-9363 only ≈0.12–0.14; three of the top four are trimethylsilyl iminosugars), and they are discarded as KAT6A claims. The pipeline then searched for a structure for the fragment accession, found none, and skipped docking — the honest outcome, retained as such.

### 2.3 Benchmark re-dock at the correct structure

To test what docking would have said, a labelled benchmark was run on PDB 8DD5, the KAT6A–CTx-648 (PF-9363) complex (2.58 Å; DBREF Q92794) [5]. HETATM audit: PF-9363 (R7L, 50 atoms), an acetyllysine residue (ALY 604, a modified amino acid, excluded from centre selection) and a zinc ion. The grid centre (13.86, 14.21, 18.16) is the R7L centroid recomputed from the HETATM records. Compounds: PF-9363 (query, docked twice); the pipeline's top four leads; WM-8014 (CID 133053564), a published KAT6A/B inhibitor [3]; inobrodib (CID 134457551), a CBP/p300 bromodomain inhibitor, as wrong-KAT control; and acarbose (CID 9811704), the approved α-glucosidase/maltase-glucoamylase inhibitor — the drug for the target the pipeline actually retrieved — as pipeline-target control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid, PF-9363-bound KAT6A catalytic-domain conformation with waters removed; KAT6A's full-length multidomain biology, its complex partners and acetyl-CoA competition are unmodelled. Acarbose (MW 645.6, 14 H-bond donors, logP −8.72) is far outside drug-like space for this pocket, which makes its score a statement about the scoring function, not about acarbose. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| WM-8014 | published KAT6A/B inhibitor | −10.42 | 384.4 | 3.42 | none |
| PF-9363 | crystallographic KAT6A inhibitor (query, twice) | −8.47 / −8.27 | 444.5 | 2.90 | none |
| Inobrodib | wrong-KAT control (CBP/p300) | −7.61 | 534.6 | 6.97 | none |
| Acarbose | pipeline-target control (maltase drug) | −7.50 | 645.6 | −8.72 | none |
| CHEMBL120226 | pipeline lead (maltase ligand) | −6.86 | 337.5 | −0.54 | none |
| CHEMBL5505787 | pipeline lead (maltase ligand) | −6.50 | 421.9 | 3.61 | none |
| CHEMBL120488 | pipeline lead (maltase ligand) | −6.33 | 339.5 | −0.25 | none |
| CHEMBL332802 | pipeline lead (maltase ligand) | −5.69 | 325.5 | −0.51 | none |

The hypothesis fails at the identity level and half-survives at the scoring level. Identity: a fragment accession plus a digestive-enzyme fallback produced silicon-bearing sugar mimics as "KAT6A leads" — had the audit not been performed, this paper would have presented maltase ligands as epigenetic-cancer leads, the second day running that CHEMBL2074 has appeared in this series. Scoring: at the correct structure, docking does separate the two genuine KAT6A inhibitors (WM-8014 −10.42, PF-9363 −8.47) from the wrong-target leads (−5.69 to −6.86), a gap of roughly 1.6–4.7 kcal/mol. But the controls expose the ceiling: inobrodib, which binds a different acetyltransferase family's bromodomain, scores −7.61, and acarbose — a tetrasaccharide mimic that no medicinal chemist would dock into KAT6A — scores −7.50, both within noise of PF-9363. A screen reporting "hits" at −7.5 kcal/mol at KAT6A would be reporting acarbose-class artefacts. WM-8014 outscoring the co-crystallised PF-9363 by ~2 kcal/mol is at the edge of Vina noise and is not evidence it is the stronger inhibitor.

## 4. Discussion

The reframe is that KAT6A shows both halves of the automation problem in one run. Provenance failure is total and silent: fragment UniProt entry, wrong ChEMBL target, sugar-mimic leads, no structure — every step "succeeded" in the pipeline log. The fix is mechanical and cheap: require the ChEMBL component accession to match the intended UniProt accession (Q92794), and require the resolved UniProt entry to be the canonical reviewed sequence, before any ligand is ranked. Scoring, once the structure is right, is genuinely informative at the extremes — real inhibitors beat wrong-target leads by margins beyond noise — and genuinely misleading in the middle, where a diabetes drug and a wrong-family epigenetic drug tie the reference inhibitor. The practical rule follows: docking at KAT6A can triage out obvious non-binders, but any hit within ~2 kcal/mol of PF-9363 needs an enzyme assay before it is called a hit, and controls like acarbose should be docked in every screen to mark where the artefact floor sits.

Testable hypotheses: (i) WM-8014 and PF-9363 inhibit recombinant KAT6A catalytic domain in an acetyl-CoA-dependent assay at sub-micromolar to low-micromolar potency, while acarbose and inobrodib show no inhibition below 100 µmol/L; (ii) the four pipeline leads show no KAT6A inhibition below 100 µmol/L; (iii) WM-8014's apparent 2 kcal/mol docking advantage does not reproduce as a ≥10-fold potency advantage in the enzyme assay. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, obtain or express KAT6A catalytic domain and reproduce PF-9363/WM-8014 inhibition in a fluorescence or radiometric acetyltransferase assay with acarbose/inobrodib controls; weeks 4–7, single-format dose–response for leads and controls, with KAT6B counter-screening for selectivity; weeks 8–10, cellular H3K23 acetylation readout for any enzyme-active compound; weeks 11–12, write up negatives with positives. Only compounds active on the enzyme earn cellular optimisation.

## 5. Limitations

1. The pipeline's UniProt entry was a fragment (C9JJY6, 214 residues) and its ChEMBL target was wrong (human maltase-glucoamylase, CHEMBL2074/O43451); its leads were discarded, so no pipeline-lead claim is reported.
2. One rigid PF-9363-bound catalytic-domain conformation (8DD5, 2.58 Å), one centre, one protocol; no acetyl-CoA, complex partners, dynamics or waters.
3. Vina noise (±1–2 kcal/mol) covers the PF-9363–inobrodib and PF-9363–acarbose gaps and the WM-8014 advantage; none of those orderings is evidence.
4. Acarbose and the silicon-bearing leads are far outside the pocket's chemical space; their scores diagnose the scoring function, not their pharmacology. Silicon-containing leads also flag database-provenance problems no docking score can fix.
5. No KAT6B selectivity, cellular, or safety data; KAT6A inhibition has known on-target toxicities that docking cannot assess.
6. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, anticancer activity or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled.

## 6. Conclusion

Asked for a cancer epigenetic target, the pipeline retrieved a gut enzyme's sugar-mimic ligands and no structure; corrected to the real KAT6A–PF-9363 complex, docking separates true inhibitors from wrong-target leads but cannot separate PF-9363 from acarbose. Docking is triage, not proof — useful at the extremes, artefact-prone in the middle, and worthless without provenance audit. The KAT6A enzyme assay decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** make target-provenance verification — canonical UniProt accession matched to ChEMBL component accession and PDB DBREF — a condition of public funding for computational drug-discovery reports, and require a known non-binder control (a drug for a different target) in any screening claim, so the artefact floor is visible. **Reversal condition:** if independent audits of funded reports show provenance errors and control-free rankings have disappeared, both requirements can be retired. The principle is *hifz al-nafs* (protection of life): cancer research money spent docking digestive-enzyme ligands against an epigenetic target is money taken from patients. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for oncology policy, and no classical authority addressed KAT6A). Provenance checks and honest controls are how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Simpkins C, Vasan N, Tao J, Toska E. KAT6 acetyltransferases as emerging therapeutic targets in cancer. *NPJ Precis Oncol*. 2026. doi:10.1038/s41698-026-01636-2. PMID: 43078951.
2. Tan Y, Wang J, Ma F. Lysine acetyltransferase 6 in health and disease. *MedComm*. 2025. doi:10.1002/mco2.70520. PMID: 41357671.
3. Suwandi A, Jin J, Zhao Y, et al. Biological activity and structural biology of current KAT6A inhibitor chemotypes. *J Med Chem*. 2026. doi:10.1021/acs.jmedchem.5c01426. PMID: 41611522.
4. Puetter V, Bouché L, Nowak-Reppel K, et al. KAT6A-inhibitor co-crystal structures: tackling a challenging crystallization target via two alternative approaches. *Acta Crystallogr F*. 2026. doi:10.1107/s2059798326008545. PMID: 42657771.
5. RCSB Protein Data Bank. 8DD5: Crystal structure of KAT6A in complex with inhibitor CTx-648 (PF-9363) (2.58 Å). Accessed 22 December 2026.
6. UniProt Q92794 (histone acetyltransferase KAT6A, canonical, 2,004 residues) and C9JJY6 (214-residue KAT6A fragment, resolved in error); ChEMBL target CHEMBL2074 (human maltase-glucoamylase, component O43451) — retrieved in error by the pipeline, verified live 22 December 2026.
7. PubChem compound records: PF-9363 CID 155411202; WM-8014 CID 133053564; inobrodib CID 134457551; acarbose CID 9811704. Accessed 22 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the wrong-target retrieval and the corrected 8DD5 benchmark with HETATM centre audit, are retained in the project workspace (`hidden_files/dock-HP-242-2026-12-22.json`, `dock-HP-242-2026-12-22-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
