# The Top "Lead" Is the Drug Itself, and Docking Cannot See the Covalent Bond: Selinexor, Eltanexor and Verdinexor Within Noise at Human Exportin-1 (9OGA)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 23 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Exportin-1 (XPO1/CRM1) carries tumour-suppressor and growth-regulatory proteins out of the nucleus; selinexor, a covalent XPO1 inhibitor, is approved in multiple myeloma. We asked whether a standard automated docking pipeline can benchmark XPO1 ligands against selinexor. Identity audit passed: UniProt O14980 (human XPO1), ChEMBL CHEMBL5661 (component O14980), and PDB 9OGA, the cryo-EM structure of human full-length XPO1 conjugated with selinexor (3.37 Å), centre audited on the bound selinexor (V6A). Docking gave selinexor −8.09 kcal/mol in duplicate, verdinexor −8.41, eltanexor −8.20, leptomycin B −6.82 and the negative control metformin −4.04. The pipeline's top-ranked "lead", CHEMBL3545185 (similarity 1.00, −8.07), is selinexor itself, and its second lead is verdinexor (−8.36, vs −8.41 for the named compound): the screen rediscovered known drugs and labelled them leads. All three SINE compounds sit within Vina's ±1–2 kcal/mol noise, and the score cannot represent the covalent bond to Cys528 that defines this drug class, so it cannot rank potency, residence time or safety. The next step is a covalent-occupancy and nuclear-export assay, not a larger screen. The claim would be refuted if a single-format XPO1 occupancy assay showed verdinexor occupying Cys528 at concentrations an order of magnitude below selinexor, matching a potency gap the docking scores do not show.

**Keywords:** exportin-1; XPO1; CRM1; selinexor; eltanexor; verdinexor; covalent inhibitor; multiple myeloma; molecular docking; AutoDock Vina

---

## 1. Introduction

XPO1 is the main nuclear export receptor for proteins carrying a leucine-rich nuclear export signal, including p53, p21, FOXO and IκB. Many cancers overexpress XPO1, exporting tumour suppressors to the cytoplasm where they cannot act. Selinexor, the first selective inhibitor of nuclear export (SINE), binds covalently to Cys528 in the NES-binding groove and is approved, with dexamethasone, for triple-class refractory multiple myeloma [1]. Its class successors eltanexor and verdinexor were designed around the same groove; leptomycin B, a natural product, is the historical tool inhibitor of the same site. The practical question for a computational pipeline is not whether these compounds bind — that is established — but whether an automated docking ranking adds information beyond rediscovering them.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark XPO1 ligands against selinexor well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, covalent occupancy, nuclear-export inhibition, anticancer activity, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 23 December 2026 plus the computation below. Every reference was verified against its Europe PMC or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing nuclear export or XPO1; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 23 December 2026 with target "Exportin-1 (XPO1)" and query compound selinexor (PubChem CID 71481097). Identity audit passed: UniProt O14980 (human exportin-1, 1,071 residues), ChEMBL CHEMBL5661 verified live as human exportin-1 with component O14980, 54 bioactivities retrieved, 26 leads ranked. The top lead, CHEMBL3545185, has similarity 1.00 to the query and the identical molecular formula (C17H11F6N7O): it is selinexor itself, returned as a "lead". The second lead, CHEMBL3545187 (similarity 0.76, C18H12F6N6O), matches verdinexor's formula and descriptors exactly. Pipeline docking was not used for the reported numbers; the benchmark below was run at an audited centre, following the precedent of earlier papers in this series where the auto-picked structure or centre failed audit.

### 2.3 Benchmark re-dock with class controls

Structure choice was audited by UniProt accession, not by text search: a text search for selinexor structures returns yeast CRM1 entries first (e.g. 7L5E, *Saccharomyces cerevisiae* exportin-1, P30822, with a humanised groove), whereas accession O14980 returns 19 human entries, including 9OGA, the cryo-EM structure of human full-length XPO1 conjugated with selinexor (3.37 Å). The grid centre (116.48, 78.60, 123.30) is the centroid of the bound selinexor (V6A, 43 atoms) recomputed from the HETATM records; V6A is the only non-water HETATM group in the entry. Compounds: selinexor (query, docked twice); the pipeline's top two leads; eltanexor (CID 86345880) and verdinexor (CID 71492799), investigational SINE compounds; leptomycin B (CID 6917907), natural-product XPO1 inhibitor; and metformin (CID 4091), an approved antidiabetic with no XPO1 activity, as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. Vina is a non-covalent scoring function: it cannot form or score the covalent bond between selinexor-class compounds and Cys528, so the defining interaction of this drug class is absent from every number below. The receptor is one cryo-EM conformation (3.37 Å) of selinexor-conjugated, full-length XPO1, without RanGTP, cargo, or membrane context; side-chain geometry at this resolution is model-built, not observed. No binding, occupancy, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| Verdinexor | investigational SINE | −8.41 | 442.3 | 3.99 | none |
| CHEMBL3545187 | pipeline lead (= verdinexor) | −8.36 | 442.3 | 3.99 | none |
| Eltanexor | investigational SINE | −8.20 | 428.3 | 3.26 | none |
| Selinexor | approved XPO1 inhibitor (query, twice) | −8.09 / −8.09 | 443.3 | 3.39 | none |
| CHEMBL3545185 | pipeline lead (= selinexor) | −8.07 | 443.3 | 3.39 | none |
| Leptomycin B | natural-product tool inhibitor | −6.82 | 540.7 | 6.78 | none |
| Metformin | negative control (antidiabetic) | −4.04 | 129.2 | −1.24 | none |

Three findings, in order of importance. First, the pipeline's two top "leads" are known drugs: CHEMBL3545185 is selinexor (similarity 1.00; −8.07 vs −8.09 for the query itself, a 0.02 kcal/mol repeatability check the pipeline ran on itself without knowing), and CHEMBL3545187 is verdinexor (−8.36 vs −8.41 named). A similarity screen against a target's known actives will always return the query and its nearest analogues at the top; calling them leads without a deduplication step against known drugs manufactures novelty. Second, with provenance correct, docking separates XPO1 ligands (−6.82 to −8.41) from the non-ligand control (metformin −4.04), and the co-crystallised drug reproduces exactly in duplicate (−8.09/−8.09). Third, it cannot rank within the class: selinexor, eltanexor and verdinexor span 0.32 kcal/mol, far inside noise, although their clinical profiles differ, and leptomycin B — a potent covalent inhibitor in cells — scores worst of the ligands (−6.82) because a large flexible macrolide is penalised by a non-covalent score that also cannot credit its covalent bond. The honest claim template is: "scores within noise of selinexor at 9OGA; covalent occupancy and export assays required."

## 4. Discussion

The reframe is that XPO1 exposes two distinct failure modes that a single docking table hides. The first is provenance of compounds, not of the target: identity audit is usually applied to the protein (right species, right structure, right centre), but here the protein was right and the "leads" were wrong — already-known drugs wearing ChEMBL identifiers. Any pipeline that ranks by similarity to known actives must deduplicate against the query and against named drugs before the word "lead" is used, and must report the similarity values that make the rediscovery obvious (1.00 and 0.76 here). The second failure is mechanistic: for a covalent drug class, a non-covalent score is not an approximation of potency with noise; it is missing the term that matters. Occupancy depends on the reaction rate with Cys528 and on residence time, neither of which a Vina score contains. Ranking selinexor against verdinexor by −8.09 vs −8.41 is therefore not a weak claim but a category error, and leptomycin B's poor score is the tell.

Testable hypotheses: (i) in a Cys528 occupancy assay (e.g. probe competition), selinexor, eltanexor and verdinexor occupy XPO1 at concentrations whose order does not match their docking order; (ii) leptomycin B shows occupancy at lower concentrations than its −6.82 score implies, confirming the covalent term dominates; (iii) a deduplication step against named drugs removes the top two pipeline leads for any target whose query is a known drug. An 8–12-week validation path for a university laboratory with cell-culture access: weeks 1–3, establish a nuclear-export reporter (NES-GFP localisation) with selinexor and leptomycin B controls; weeks 4–7, dose–response for eltanexor, verdinexor and any genuinely novel lead, with washout to measure residence; weeks 8–10, Cys528 occupancy by probe competition where reagents allow; weeks 11–12, write up with occupancy stated before docking score. A lead that is a renamed known drug is not a lead.

## 5. Limitations

1. One cryo-EM conformation (9OGA, 3.37 Å) of selinexor-conjugated XPO1; no RanGTP, cargo, dynamics, or apo state. Side-chain placement at this resolution is uncertain.
2. Vina is non-covalent; the Cys528 covalent bond defining this class is unmodelled, so within-class ranking is not evidence.
3. Vina noise (±1–2 kcal/mol) covers every gap among selinexor, eltanexor and verdinexor; their order is meaningless.
4. Pipeline leads were not deduplicated against named drugs by the pipeline; the identifications here rest on similarity, formula and descriptor identity, stated openly.
5. Leptomycin B's score reflects size/flexibility penalties and the missing covalent term, not its cellular potency.
6. No laboratory data of any kind were generated; nothing here is evidence of binding, occupancy, export inhibition, anticancer activity or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses XPO1; that gap is named, not filled.

## 6. Conclusion

With the right target, structure and centre, docking separates XPO1 ligands from a non-ligand and reproduces selinexor exactly — and still returns the drug itself as its top lead and cannot see the covalent bond that makes the class work. Docking is triage, not proof; at XPO1 it triages groove fit only. The occupancy and export assays decide.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to (a) deduplicate ranked "leads" against the query compound and named drugs, reporting similarity values, and (b) state in the abstract when the drug class is covalent and the scoring function is not, so rediscovery and category errors cannot be presented as novel leads. **Reversal condition:** if independent audits show such rediscovery claims have disappeared from funded reports, the requirement can be retired. The principle is *hifz al-'aql* (protection of intellect) alongside *hifz al-nafs* (protection of life): patients with refractory myeloma [1] are harmed twice by inflated claims — once by diverted research money, once by false hope. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for oncology policy, and no classical authority addressed XPO1). Honest claim limits are how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Chari A, Vogl DT, Gavriatopoulou M, et al. Oral selinexor-dexamethasone for triple-class refractory multiple myeloma. *N Engl J Med*. 2019. doi:10.1056/NEJMoa1903455. PMID: 31433920.
2. RCSB Protein Data Bank. 9OGA: Cryo-EM structure of human full-length XPO1 conjugated with selinexor (3.37 Å). Accessed 23 December 2026.
3. RCSB Protein Data Bank. 7L5E: Crystal structure of KPT-330 bound to CRM1 (537-DLTVK-541 to GLCEQ) — *Saccharomyces cerevisiae* exportin-1, not used for docking. Accessed 23 December 2026.
4. UniProt O14980 (human exportin-1); ChEMBL target CHEMBL5661 (human exportin-1, component O14980) — verified live 23 December 2026.
5. PubChem compound records: selinexor CID 71481097; eltanexor CID 86345880; verdinexor CID 71492799; leptomycin B CID 6917907; metformin CID 4091. Accessed 23 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on V6A, are retained in the project workspace (`hidden_files/dock-HP-209-2026-12-23.json`, `dock-HP-209-2026-12-23-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
