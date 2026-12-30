# The Reference Drug Wins, and the MTA That Decides Selectivity Was Removed: GSK3326595 and Pipeline Leads at PRMT5 (9MGL)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 24 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Protein arginine methyltransferase 5 (PRMT5) writes symmetric dimethylarginine marks and is a cancer target, especially in MTAP-deleted tumours where methylthioadenosine (MTA) accumulates. GSK3326595 (pemrametostat) is an investigational PRMT5 inhibitor, not an approved drug. We asked whether a standard automated docking pipeline can benchmark PRMT5 ligands against GSK3326595. Identity audit passed: UniProt O14744 (human PRMT5) and ChEMBL CHEMBL1795116 (component O14744). Pipeline docking chose PDB 6V0P, a covalent-inhibitor complex, and failed on receptor parsing; the benchmark was rebuilt on PDB 9MGL (2.25 Å), PRMT5:MEP50 with MTA and GSK3326595, converted from mmCIF, centre audited on GSK3326595. Docking gave GSK3326595 −11.33 and −11.21 kcal/mol in duplicate, JNJ-64619178 −10.59, the pipeline lead CHEMBL5562803 −10.48, GSK591 −10.32, EPZ015666 −9.78, tazemetostat −9.66, a second lead CHEMBL5423656 −7.46 and metformin −5.10. The reference drug wins, but by margins inside Vina's ±1–2 kcal/mol noise, and receptor preparation removed the MTA molecule that makes MTA-cooperative inhibitors such as JNJ-64619178 selective for MTAP-deleted cells. A single MTA-free dock therefore cannot show the synthetic-lethal selectivity that decides this target's clinical strategy. The next step is a PRMT5 enzyme assay with and without MTA, not a larger screen. The claim would be refuted if a single-format PRMT5 assay showed CHEMBL5562803 inhibiting as potently as GSK3326595, or JNJ-64619178 showing no MTA-dependent potency shift.

**Keywords:** PRMT5; GSK3326595; pemrametostat; MTA; MTAP deletion; arginine methylation; cancer; molecular docking; AutoDock Vina

---

## 1. Introduction

PRMT5, with its partner MEP50, catalyses symmetric dimethylation of arginine residues on histones and spliceosomal proteins. Two therapeutic strategies have grown around it. The first is direct PRMT5 inhibition, represented by GSK3326595 (pemrametostat), an investigational inhibitor that is not approved. The second exploits MTAP deletion, common in several cancers: loss of MTAP causes MTA to accumulate, MTA partially inhibits PRMT5, and MTAP-deleted cells become selectively dependent on residual PRMT5 activity [1]. MTA-cooperative inhibitors, designed to bind the PRMT5–MTA complex preferentially, aim to widen the therapeutic window over normal tissue, with clinical-stage examples reported in MTAP-deleted cancers [2,3]. A docking benchmark at PRMT5 therefore has to state which strategy it is testing, because the presence or absence of MTA in the receptor changes the question.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark PRMT5 ligands against GSK3326595 well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, methyltransferase inhibition, MTAP selectivity, efficacy, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 24 December 2026 plus the computation below. Every reference was verified against its Europe PMC or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing arginine methylation; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 24 December 2026 with target "Protein arginine N-methyltransferase 5 (PRMT5)" and query compound GSK3326595 (PubChem CID 90241742; the same record as pemrametostat). Identity audit passed: UniProt O14744 (human PRMT5), ChEMBL CHEMBL1795116 verified live with component O14744, 54 bioactivities retrieved, 26 leads ranked, top lead CHEMBL5562803 at similarity 0.402. Pipeline docking selected PDB 6V0P, PRMT5 bound to a covalent inhibitor (BRD6711), and every ligand failed with "pdb parse failed". A covalent complex is in any case the wrong benchmark receptor for non-covalent docking, so the benchmark was rebuilt as below.

### 2.3 Benchmark re-dock with class controls

Structure 9MGL is the PRMT5:MEP50 complex with MTA and GSK3326595, X-ray diffraction at 2.25 Å. It is deposited as mmCIF only; the legacy PDB download returns 404, so the mmCIF was converted to PDB format with gemmi 0.7.5 into the pipeline cache, following series precedent. HETATM audit of the converted file: GSK3326595 (A1B, chain A) is the drug site, MTA (chain A) occupies the cofactor site, and the remaining heteroatoms are ethylene glycol, PEG, sulfate and waters. The grid centre (24.50, −47.54, −10.05) is the A1B centroid. Receptor preparation retains protein atoms only, so MTA was removed before docking — a fact with mechanistic consequences, stated in the abstract and discussion rather than hidden. Compounds: GSK3326595 (query, docked twice); pipeline leads CHEMBL5562803 and CHEMBL5423656; EPZ015666 (CID 90241673) and GSK591 (CID 117072552), PRMT5 inhibitor tool compounds; JNJ-64619178 (CID 126637809), an MTA-cooperative PRMT5 inhibitor; tazemetostat (CID 66558664), an approved EZH2 inhibitor, as wrong-target epigenetic control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid PRMT5:MEP50 conformation with MTA, waters and cryoprotectants removed; SAM cofactor competition, substrate peptide, and the MTA-bound state that MTA-cooperative inhibitors require [2,3] are unmodelled. GSK3326595 is investigational, not approved, and its score is a benchmark anchor, not a clinical standard. Haematological toxicity and therapeutic window, the practical limits of PRMT5 inhibition, are invisible to docking. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| GSK3326595 | investigational PRMT5 inhibitor (query, twice) | −11.33 / −11.21 | 452.6 | 1.05 | none |
| JNJ-64619178 | MTA-cooperative PRMT5 inhibitor | −10.59 | 483.4 | 2.82 | none |
| CHEMBL5562803 | pipeline lead, similarity 0.402 | −10.48 | 491.6 | 2.31 | none |
| GSK591 | PRMT5 inhibitor tool | −10.32 | 380.5 | 2.19 | none |
| EPZ015666 | PRMT5 inhibitor tool | −9.78 | 383.5 | 0.44 | none |
| Tazemetostat | approved EZH2 inhibitor, wrong target | −9.66 | 572.8 | 4.73 | none |
| CHEMBL5423656 | pipeline lead, similarity 0.220 | −7.46 | 546.7 | 3.08 | none |
| Metformin | negative control | −5.10 | 129.2 | −1.24 | none |

The reference drug wins this benchmark, and the win is still not a ranking. GSK3326595 (−11.33/−11.21 in duplicate, a tight 0.12 kcal/mol self-spread) sits ahead of JNJ-64619178 (−10.59), the top pipeline lead CHEMBL5562803 (−10.48) and GSK591 (−10.32), but those gaps of 0.6–1.0 kcal/mol are inside Vina's ±1–2 kcal/mol noise band. The second pipeline lead, CHEMBL5423656 (−7.46), loses clearly, showing that similarity rank did not predict docked score even within the pipeline's own list. Two controls define the limits. Tazemetostat, an approved EZH2 inhibitor with no PRMT5 indication, scores −9.66, within 0.12 kcal/mol of the genuine PRMT5 tool EPZ015666 (−9.78): size (MW 572.8) buys score in this pocket without buying target pharmacology. And JNJ-64619178 was docked into a receptor from which MTA had been removed, although MTA-cooperative binding is its design principle [2,3]; its −10.59 therefore prices binding to the wrong molecular state, and its MTAP selectivity cannot be read from this table in either direction. The honest claim template is: "GSK3326595 docked ahead of pipeline leads at 9MGL within noise; MTA-dependent selectivity was not modelled; CHEMBL5562803 is a testable lead, not a candidate."

## 4. Discussion

The reframe is that PRMT5 is two targets wearing one name. Against the MTA-free enzyme, GSK3326595-like direct inhibition is the strategy, and this benchmark is a fair, noise-limited version of that test: the reference wins, one lead is within noise, one lead loses, and a wrong-target epigenetic drug ties a genuine tool compound. Against the PRMT5–MTA complex in MTAP-deleted cells [1], the strategy is cooperative binding, and this benchmark does not test it at all, because standard receptor preparation strips the MTA that the strategy depends on. That stripping is silent in most pipelines: heteroatoms are removed as "ligands and waters" without asking whether one of them is part of the drug target. For PRMT5, MTA, SAM and SAH are not crystallisation junk; they are mechanistic state. A credible PRMT5 pipeline should dock both states — MTA-bound and MTA-free — and report the difference, since that difference is the therapeutic hypothesis [2,3].

Testable hypotheses: (i) in a PRMT5 methyltransferase assay, GSK3326595 and CHEMBL5562803 inhibit with potencies whose order matches or reverses the docked gap; (ii) JNJ-64619178 potency increases in the presence of MTA while GSK3326595 potency does not, demonstrating cooperativity that docking missed; (iii) tazemetostat shows no PRMT5 inhibition at concentrations where EPZ015666 is active, despite their tied scores. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish a PRMT5:MEP50 activity assay with GSK3326595 and EPZ015666 controls; weeks 4–7, dose–response for the lead and comparators with and without MTA; weeks 8–10, counter-screen against PRMT1 and EZH2 for family selectivity; weeks 11–12, write up with both receptor states stated. Only MTA-dependent or clearly potent compounds earn cellular work in MTAP-deleted versus wild-type pairs.

## 5. Limitations

1. One rigid PRMT5:MEP50 conformation (9MGL, 2.25 Å, mmCIF converted with gemmi); SAM, substrate and dynamics are absent.
2. MTA was removed during receptor preparation, so MTA-cooperative binding and MTAP selectivity are unmodelled; JNJ-64619178 was docked against the wrong state.
3. Gaps among GSK3326595, JNJ-64619178, the top lead and GSK591 are inside Vina noise; the reference win is not a proven ranking.
4. Tazemetostat ties a genuine PRMT5 tool compound, showing score here tracks size as well as pharmacology.
5. Pipeline docking originally chose a covalent complex (6V0P) and failed on parsing; the corrected structure choice is stated openly.
6. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, selectivity, efficacy or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses PRMT5; that gap is named, not filled.

## 6. Conclusion

At an audited centre on the reference drug's own structure, GSK3326595 wins within noise, one pipeline lead is testable, one loses, and the MTA molecule that decides the modern PRMT5 strategy was removed by standard preparation. Docking is triage, not proof; at PRMT5 it must triage both receptor states or say plainly that it tested only one. The enzyme assay, with and without MTA, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to list every heteroatom removed during receptor preparation and to justify removal of cofactors or metabolites that are part of the therapeutic hypothesis, docking both states where the mechanism is state-dependent, before any lead is presented as selective. **Reversal condition:** if independent audits show heteroatom-removal disclosure is routine, the requirement can be retired. The principle is *hifz al-'aql* (protection of intellect) alongside *hifz al-nafs* (protection of life): cancer patients in MTAP-deleted subgroups, the intended beneficiaries of cooperative PRMT5 inhibition [1,2], are harmed when selectivity is claimed from a receptor state that cannot show it. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for oncology policy, and no classical authority addressed PRMT5). Disclosing what was removed from the receptor is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Kryukov GV, Wilson FH, Ruth JR, et al. MTAP deletion confers enhanced dependency on the PRMT5 arginine methyltransferase in cancer cells. *Science*. 2016. doi:10.1126/science.aad5214. PMID: 26912360.
2. Engstrom LD, Aranda R, Waters L, et al. MRTX1719 Is an MTA-Cooperative PRMT5 Inhibitor That Exhibits Synthetic Lethality in Preclinical Models and Patients with MTAP-Deleted Cancer. *Cancer Discov*. 2023. doi:10.1158/2159-8290.CD-23-0669. PMID: 37552839.
3. Belmontes B, Slemmons KK, Su C, et al. AMG 193, a Clinical Stage MTA-Cooperative PRMT5 Inhibitor, Drives Antitumor Activity Preclinically and in Patients with MTAP-Deleted Cancers. *Cancer Discov*. 2025. doi:10.1158/2159-8290.CD-24-0887. PMID: 39282709.
4. RCSB Protein Data Bank. 9MGL: Crystal structure of PRMT5:MEP50 in complex with MTA and GSK3326595 (2.25 Å). Accessed 24 December 2026.
5. UniProt O14744 (human protein arginine N-methyltransferase 5); ChEMBL target CHEMBL1795116 (component O14744) — verified live 24 December 2026.
6. PubChem compound records: GSK3326595 CID 90241742; EPZ015666 CID 90241673; GSK591 CID 117072552; JNJ-64619178 CID 126637809; tazemetostat CID 66558664; metformin CID 4091. Accessed 24 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on GSK3326595 (A1B) and the mmCIF conversion note, are retained in the project workspace (`hidden_files/dock-HP-233-2026-12-24.json`, `dock-HP-233-2026-12-24-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
