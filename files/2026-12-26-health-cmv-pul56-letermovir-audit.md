# No Structure, Wrong Enzyme, Zero Activities: An Identity Audit of Cytomegalovirus Terminase pUL56 and Letermovir

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 26 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Human cytomegalovirus (HCMV) terminase subunit pUL56 is the target of letermovir, approved for CMV prophylaxis after haematopoietic-cell transplantation. We asked whether a standard automated docking pipeline can benchmark pUL56 ligands against letermovir. It cannot, and this paper documents why. Identity audit half-passed: UniProt resolved correctly to F5HC79, tripartite terminase subunit 1 (TRM1/UL56, 850 residues, HCMV strain Merlin), but the pipeline's ChEMBL target was CHEMBL2074, human maltase-glucoamylase — a gut carbohydrate enzyme with no relation to CMV — so all 26 ranked leads are maltase-glucoamylase actives and were discarded. The correct ChEMBL target, CHEMBL3991482 (HCMV DNA terminase complex, strain AD169 subunits P16724, P16792 and P16732), carries zero bioactivities, so no similarity screen against terminase actives is possible. An RCSB accession search for both F5HC79 and P16724 returned no experimental structure, so docking was skipped rather than performed against a surrogate. Descriptors are reported for letermovir (MW 572.6, logP 5.71) and the mechanistically distinct CMV drugs ganciclovir, maribavir and foscarnet; none triggered a PAINS alert. Any docking score for letermovir at pUL56 produced by this pipeline today would describe binding to the wrong protein or to an invented structure. The claim would be refuted if an experimental pUL56 or terminase-complex structure with a defined letermovir site were deposited and a re-dock at that site separated letermovir from polymerase and kinase controls.

**Keywords:** cytomegalovirus; pUL56; UL56; terminase; letermovir; ganciclovir; maribavir; identity audit; molecular docking

---

## 1. Introduction

Cytomegalovirus reactivation is a major cause of morbidity after allogeneic haematopoietic-cell transplantation, and prophylaxis has historically relied on ganciclovir or its oral prodrug valganciclovir, nucleoside analogues that target the viral DNA polymerase (UL54) after phosphorylation initiated by the viral UL97 kinase, at the cost of myelosuppression. Letermovir changed the target: it inhibits the viral terminase complex, principally through pUL56, blocking cleavage and packaging of viral DNA genomes into capsids. In a phase III trial in haematopoietic-cell transplant recipients, letermovir prophylaxis significantly reduced clinically significant CMV infection versus placebo [1]. Resistance mutations map to UL56 and, less commonly, to the other terminase subunits UL51 and UL89, confirming the complex as the drug's site of action [2]. Maribavir, a UL97 kinase inhibitor, and foscarnet, a direct polymerase inhibitor, represent the other mechanistic classes on the CMV shelf. A docking pipeline that reports a new pUL56 lead owes a comparison against letermovir under one protocol — but first it owes proof that the protein it docked into is pUL56, that the leads it ranked were measured against terminase, and that an experimental structure exists. This paper is the audit of those three debts.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at an experimental structure — can benchmark pUL56 ligands against letermovir. **Causal identification: association only.** Even a successful dock would be a computational association; this paper shows the pipeline fails before association is reached, at identity.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 26 December 2026 plus the audit below. Every reference was verified against its Europe PMC, RCSB or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing cytomegalovirus, terminase biology or transplant antiviral prophylaxis; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 26 December 2026 in pipeline-only mode (steps 1–6) with target "Cytomegalovirus terminase subunit pUL56" and query compound letermovir (PubChem CID 45138674). UniProt resolution was correct: F5HC79, tripartite terminase subunit 1 (gene TRM1, ordered locus UL56, 850 residues), human cytomegalovirus strain Merlin. ChEMBL resolution then failed in the pipeline's known fallback mode: bioactivities were retrieved for CHEMBL2074, human maltase-glucoamylase, an intestinal alpha-glucosidase. Fifty-five maltase-glucoamylase bioactivities were screened and 26 leads ranked by similarity to letermovir; every one of those leads is a carbohydrate-enzyme active, none has any measured relationship to terminase, and all were discarded. A direct ChEMBL search shows the correct target exists — CHEMBL3991482, "DNA terminase", human cytomegalovirus strain AD169, a protein-complex target with subunits P16724 (terminase subunit 1/UL56), P16792 (subunit 2) and P16732 (subunit 3) — but it carries zero bioactivities, so even a corrected pipeline could not similarity-screen against terminase actives from ChEMBL today. The pipeline did not find this target; a human-directed search did.

### 2.3 Structure search: docking skipped honestly

An RCSB PDB search by reference-sequence accession for F5HC79 (Merlin UL56) and for P16724 (AD169 UL56) returned no experimental entries on 26 December 2026. Without an experimental pUL56 or terminase-complex structure, there is no audited binding site, no grid centre, and no defensible dock. Consistent with this series' rule — if no experimental structure exists, docking is skipped and the paper says so — no surrogate was substituted: not a herpesvirus homologue terminase, not an AlphaFold model presented as experimental, and not the maltase-glucoamylase structure the pipeline's wrong target would have supplied. Instead, RDKit descriptors and PAINS (A/B/C) screening were computed for letermovir and the three mechanistically distinct comparator drugs, ganciclovir (CID 135398740, polymerase substrate analogue), maribavir (CID 471161, UL97 kinase inhibitor) and foscarnet (CID 3415, polymerase pyrophosphate analogue), plus metformin (CID 4091) as the series negative control. No compound triggered a PAINS alert.

### 2.4 Honesty limits

This paper generates no docking scores, and that absence is the result. The structure search was by UniProt accession in RCSB on one date; a structure deposited under a different strain accession, or released after 26 December 2026, would change the conclusion, and the falsifier in the abstract says so. ChEMBL bioactivity counts likewise change over time. Descriptor calculations describe the named compounds only; letermovir's size and lipophilicity (MW 572.6, logP 5.71, one Lipinski violation) are properties of an approved drug, not evidence about any pocket. No antiviral, cellular, animal or human data were generated.

## 3. Results

| Compound | Mechanism | MW | logP | HBD/HBA | PAINS | Docking |
|---|---|---|---|---|---|---|
| Letermovir | terminase pUL56 inhibitor (approved prophylaxis) | 572.6 | 5.71 | 1/7 | none | skipped — no structure |
| Ganciclovir | UL54 polymerase substrate analogue | 255.2 | −1.97 | 4/7 | none | skipped — wrong target |
| Maribavir | UL97 kinase inhibitor | 376.2 | 1.77 | 4/6 | none | skipped — wrong target |
| Foscarnet | UL54 polymerase pyrophosphate analogue | 126.0 | −0.16 | 3/2 | none | skipped — wrong target |
| Metformin | negative control | 129.2 | −1.24 | 3/1 | none | skipped |

The audit has three findings, each sufficient alone to stop a benchmark. First, identity: the pipeline paired the correct viral UniProt entry with a human gut enzyme in ChEMBL, and ranked 26 leads against that enzyme's actives; a workflow without a component-level identity check would have docked maltase-glucoamylase ligands, called the best one a terminase lead, and been wrong in a way no score could reveal. This is the same CHEMBL2074 fallback seen repeatedly in this series when ChEMBL target resolution fails, which makes it a systematic hazard, not bad luck. Second, data: the correct terminase-complex target exists in ChEMBL but with zero bioactivities, so the similarity-screen step has nothing legitimate to screen against; letermovir's own activity data live in the clinical and resistance literature [1,2], not in the database the pipeline reads. Third, structure: no experimental pUL56 structure was found by accession search, so the docking step has no site. The descriptor table underlines why letermovir is a hard benchmark query even when a structure arrives: at MW 572.6 and logP 5.71 it is far larger and greasier than the polymerase and kinase comparators, so raw Vina scores would reward its size in almost any pocket, including the wrong enzyme's.

## 4. Discussion

The reframe is that for pUL56, the honest computational paper in December 2026 is an audit, not a benchmark. Terminase is a multi-subunit DNA-packaging motor; letermovir's site is defined genetically by UL56 resistance mutations [2] and pharmacologically by prophylaxis efficacy [1], but not yet, on the evidence searchable here, by an experimental ligand-bound structure. Until that structure exists, every "letermovir docking" claim should be asked three questions: which protein, which site, and which measured actives defined the lead list? This run's answers — maltase-glucoamylase, none, and gut-enzyme actives — are the kind that only an identity audit catches, because each pipeline step reported success: target identified, 55 bioactivities retrieved, 26 leads ranked. Success messages are not identity. Two correctable pipeline choices follow. ChEMBL target resolution must verify that the target's components include the resolved UniProt accession, and must fail loudly, not fall back to an unrelated human enzyme, when they do not. And a zero-bioactivity correct target must be reported as a data gap, not silently replaced by a data-rich wrong one. What would make this target benchmarkable is equally concrete: an experimental terminase-complex structure, ideally with letermovir or a resistance-mapped site, and curated terminase bioactivities in ChEMBL.

Testable hypotheses: (i) when an experimental pUL56/terminase structure is deposited, letermovir will occupy a site consistent with UL56 resistance mutations, and re-docking there will separate it from ganciclovir, maribavir and foscarnet controls; (ii) re-running this pipeline with component-verified ChEMBL resolution will return CHEMBL3991482 and stop at zero bioactivities instead of ranking maltase-glucoamylase leads; (iii) curated terminase bioactivities, once deposited, will be dominated by letermovir-class chemotypes dissimilar to the discarded gut-enzyme leads. An 8–12-week validation path for a university virology laboratory is not a docking exercise but a data one: weeks 1–3, curate published UL56 resistance and letermovir potency data into a structured table; weeks 4–7, map resistance residues onto sequence alignments across herpesvirus terminases; weeks 8–10, deposit the curated dataset openly with provenance; weeks 11–12, write up the audit trail. Only a structure earns a benchmark.

## 5. Limitations

1. No experimental pUL56 structure was found by RCSB accession search (F5HC79, P16724) on 26 December 2026; a structure under another accession or released later would supersede this finding.
2. The pipeline's ChEMBL target was human maltase-glucoamylase (CHEMBL2074); all 26 ranked leads were discarded as wrong-protein actives.
3. The correct ChEMBL terminase target (CHEMBL3991482) has zero bioactivities, so no legitimate similarity screen is currently possible from ChEMBL.
4. Docking was skipped by design; this paper contains no affinity estimates and must not be cited as evidence for or against any compound's binding.
5. Descriptors are computed properties of approved drugs, not pocket evidence; letermovir's size and lipophilicity would bias raw docking scores in any site.
6. Mizoribine-style species issues also apply here in reverse: ganciclovir acts as its triphosphate, which was not modelled.
7. No laboratory data of any kind were generated; nothing here is evidence of antiviral activity, resistance, efficacy or safety.
8. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses cytomegalovirus; that gap is named, not filled.

## 6. Conclusion

For CMV terminase pUL56, the pipeline resolved the right virus, the wrong enzyme, and no structure, while reporting success at every step. The audit, not a score table, is the deliverable. Docking is triage, not proof; here it is not even triage until an experimental structure and curated actives exist.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to print, for every target, the UniProt accession, the ChEMBL target ID with its component accessions, the bioactivity count actually screened, and the experimental structure ID — and to fail the report, not silently substitute, when components do not match or no structure exists. **Reversal condition:** if independent audits show component-verified identity reporting is routine, the requirement can be retired. The principle is *hifz al-'aql* (protection of intellect) alongside *hifz al-nafs* (protection of life): transplant recipients, for whom letermovir prophylaxis prevents real CMV disease [1], are harmed when scarce laboratory resources chase leads ranked against a gut enzyme. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for transplant policy, and no classical authority addressed cytomegalovirus). Honest identity reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the audit described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Marty FM, Ljungman P, Chemaly RF, Maertens J, Dadwal SS, Duarte RF, et al. Letermovir prophylaxis for cytomegalovirus in hematopoietic-cell transplantation. *New England Journal of Medicine*. 2017. doi:10.1056/NEJMoa1706640. PMID: 29211658.
2. Muller C, Tilloy V, Frobert E, Feghoul L, Garrigue I, Lepiller Q, et al. First clinical description of letermovir resistance mutation in cytomegalovirus UL51 gene and potential impact on the terminase complex structure. *Antiviral Research*. 2022. doi:10.1016/j.antiviral.2022.105361. PMID: 35690130.
3. UniProt F5HC79 (HCMV strain Merlin tripartite terminase subunit 1, TRM1/UL56, 850 residues); ChEMBL CHEMBL2074 (human maltase-glucoamylase, pipeline's wrong target) and CHEMBL3991482 (HCMV DNA terminase complex, AD169 P16724/P16792/P16732, zero bioactivities) — verified live 26 December 2026.
4. RCSB Protein Data Bank accession search for F5HC79 and P16724: no experimental entries returned, 26 December 2026.
5. PubChem compound records: letermovir CID 45138674; ganciclovir CID 135398740; maribavir CID 471161; foscarnet CID 3415; metformin CID 4091. Accessed 26 December 2026.

## Data availability

Pipeline and audit raw outputs (JSON), including the wrong-target lead list that was discarded and the descriptor table, are retained in the project workspace (`hidden_files/dock-HP-291-2026-12-26.json`, `dock-HP-291-2026-12-26-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
