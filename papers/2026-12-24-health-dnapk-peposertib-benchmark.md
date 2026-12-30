# The Pipeline Found No Structure Because It Only Looks at X-Rays: Peposertib and Pipeline Leads at DNA-PKcs by Cryo-EM (7OTY)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 24 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

DNA-dependent protein kinase catalytic subunit (DNA-PKcs, PRKDC) drives non-homologous end joining of DNA double-strand breaks; peposertib (M3814) is an investigational DNA-PK inhibitor developed as a radiosensitiser, not an approved drug. We asked whether a standard automated docking pipeline can benchmark DNA-PK ligands against peposertib. Identity audit passed: UniProt P78527 (human PRKDC) and ChEMBL CHEMBL3142 (component P78527). Structure search failed: the pipeline picker accepts only X-ray structures below 3.0 Å, and DNA-PKcs, a 4,128-residue kinase, has no such structure, so it reported no PDB found. The benchmark was rebuilt on PDB 7OTY, cryo-EM at 2.96 Å of DNA-PKcs in complex with M3814, centre audited on the co-crystallised peposertib; the full 29,000-atom receptor failed parsing, so complete residues within 28 Å of the ligand centre (440 residues) were retained for docking, box unchanged. Docking gave peposertib −10.54 and −10.48 kcal/mol in duplicate, AZD7648 −8.57, NU7441 −8.37, the pipeline lead CHEMBL3646768 −8.30, wortmannin −7.11 and metformin −4.89. The lead ties known DNA-PK inhibitors but trails peposertib by about 2.2 kcal/mol, at the edge of Vina's ±1–2 kcal/mol noise, and a cropped cryo-EM receptor without DNA ends or Ku cannot show radiosensitisation or PIKK-family selectivity. The next step is a DNA-PK kinase assay, not a larger screen. The claim would be refuted if a single-format DNA-PK assay showed CHEMBL3646768 inhibiting as potently as peposertib, reversing the docked gap.

**Keywords:** DNA-PKcs; PRKDC; peposertib; M3814; AZD7648; non-homologous end joining; radiosensitiser; molecular docking; AutoDock Vina

---

## 1. Introduction

Cells repair DNA double-strand breaks by non-homologous end joining, in which the Ku heterodimer recruits DNA-PKcs, a 4,128-residue phosphatidylinositol 3-kinase-related kinase (PIKK), to DNA ends. Blocking DNA-PKcs prevents that repair, which is why DNA-PK inhibitors are developed as radiosensitisers and combination partners for DNA-damaging cancer therapy [1,2]. Peposertib (M3814) is such an investigational inhibitor; it is not approved. AZD7648 is another investigational DNA-PK inhibitor, NU7441 a long-standing tool compound, and wortmannin a non-selective PIKK-family inhibitor. Selectivity within the PIKK family — DNA-PK versus ATM, ATR and mTOR — and normal-tissue radiosensitisation decide whether any of these compounds is useful, and neither property is visible in a single-pocket dock. A pipeline benchmark therefore owes class controls and an honest structure audit.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark DNA-PK ligands against peposertib well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, kinase inhibition, radiosensitisation, selectivity, efficacy, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 24 December 2026 plus the computation below. Every reference was verified against its Europe PMC or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing DNA repair kinases; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 24 December 2026 with target "DNA-dependent protein kinase catalytic subunit (PRKDC)" and query compound peposertib (PubChem CID 86292849; the same record as nedisertib). Identity audit passed: UniProt P78527 (human PRKDC, 4,128 residues), ChEMBL CHEMBL3142 verified live with component P78527, 57 bioactivities retrieved, 26 leads ranked. The top non-query entry, CHEMBL4297629 at similarity 1.0, is peposertib itself; the next lead, CHEMBL3646768, has similarity 0.234. Structure search then failed with "no_pdb_found": the pipeline picker accepts only X-ray structures below 3.0 Å from UniProt cross-references, and DNA-PKcs has no X-ray structure. Its experimental structures are cryo-EM, which the picker discards by design.

### 2.3 Benchmark re-dock with class controls

Structure 7OTY is DNA-PKcs in complex with M3814 (peposertib), electron microscopy at 2.96 Å. HETATM audit: M3814 (1IX, 34 atoms, chain A) is the only heteroatom ligand; its centroid (153.94, 172.92, 213.98) is the grid centre. The full receptor file contains 29,000 ATOM records and failed RDKit parsing (explicit-valence error), so for receptor preparation complete residues with any atom within 28 Å of the ligand centre were retained — 440 residues, sequence-discontinuous, spanning the kinase region and spatially adjacent segments — and all other atoms discarded. The docking box (22.5 Å cube at the ligand centre) lies entirely inside the retained region, so no atom that could contact a docked pose was removed; the crop is disclosed here and in the raw file. Compounds: peposertib (query, docked twice, plus CHEMBL4297629 as the same molecule under its ChEMBL identifier); pipeline lead CHEMBL3646768; AZD7648 (CID 135151360), investigational DNA-PK inhibitor; NU7441 (CID 11327430), DNA-PK tool compound; wortmannin (CID 312145), non-selective PIKK inhibitor; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is a cropped, rigid cryo-EM conformation at 2.96 Å without DNA ends, Ku70/80, or the activation state changes that DNA binding drives; ATP competition at cellular concentrations is unmodelled. Peposertib is investigational, not approved. PIKK-family selectivity (ATM, ATR, mTOR) and radiosensitisation of tumour versus normal tissue [1,2] cannot be inferred. No kinase, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| Peposertib | investigational DNA-PK inhibitor (query, twice) | −10.54 / −10.48 | 481.9 | 3.81 | none |
| CHEMBL4297629 | peposertib itself, ChEMBL identifier | −10.20 | 481.9 | 3.81 | none |
| AZD7648 | investigational DNA-PK inhibitor | −8.57 | 380.4 | 1.58 | none |
| NU7441 | DNA-PK inhibitor tool | −8.37 | 413.5 | 5.66 | none |
| CHEMBL3646768 | pipeline lead, similarity 0.234 | −8.30 | 431.5 | 3.95 | none |
| Wortmannin | non-selective PIKK inhibitor | −7.11 | 428.4 | 2.54 | none |
| Metformin | negative control | −4.89 | 129.2 | −1.24 | none |

Two results stand. First, the structure failure was a picker rule, not a missing structure: an experimental peposertib-bound DNA-PKcs structure exists (7OTY), and an X-ray-only filter discarded it, exactly as series precedent found for ATR. Any pipeline that reports "no structure" for large PIKK-family kinases without checking cryo-EM is reporting its own filter. Second, on the corrected receptor, peposertib reproduces tightly (−10.54/−10.48 in duplicate; −10.20 as CHEMBL4297629, a 0.34 kcal/mol self-spread under the second identifier) and leads the table, while the genuine pipeline lead CHEMBL3646768 (−8.30) ties AZD7648 (−8.57) and NU7441 (−8.37) and trails peposertib by about 2.2 kcal/mol — at or just beyond the edge of Vina's noise band, in the wrong direction for a lead claim. Wortmannin (−7.11), the non-selective PIKK inhibitor, scores behind the selective compounds, and metformin (−4.89) separates cleanly. That ordering is consistent with pharmacology but does not prove it: peposertib is also the largest compound in the table, and score tracks size in this pocket. The honest claim template is: "pipeline lead CHEMBL3646768 docked with AZD7648 and NU7441, about 2.2 kcal/mol behind peposertib at cropped 7OTY; no compound is prioritised over the reference."

## 4. Discussion

The reframe is that structure availability is now a methods choice, not a fact of nature. DNA-PKcs at 4,128 residues was never going to crystallise as a full-length kinase; cryo-EM is its structural record, and a picker written when X-ray was the only route silently converts "cryo-EM only" into "no structure, docking skipped". The fix is mechanical: accept cryo-EM entries with a bound ligand, audit the ligand centre from HETATM records, and crop the receptor to the docking region when the full assembly breaks preparation tools, disclosing the crop radius and residue count. None of that makes the resulting scores stronger evidence — a 2.96 Å cropped receptor without DNA or Ku is a weaker model than a ligand-bound crystal structure — but it converts a silent skip into a stated, testable benchmark. The lead result itself is a near-negative: CHEMBL3646768 behaves like existing tool compounds and loses to the reference, which is useful triage information precisely because it argues against spending assay capacity on it ahead of peposertib-class chemistry.

Testable hypotheses: (i) in a DNA-PK kinase assay with DNA ends and Ku present, peposertib inhibits more potently than CHEMBL3646768, AZD7648 and NU7441 at matched concentrations, matching the docked gap; (ii) CHEMBL3646768 shows ATM/ATR activity similar to its DNA-PK activity, unlike selective inhibitors; (iii) accepting cryo-EM structures in the picker removes "no_pdb_found" outcomes for PIKK-family targets without degrading centre accuracy. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish a DNA-PK kinase assay with peposertib and NU7441 controls; weeks 4–7, dose–response for the lead and comparators; weeks 8–10, ATM/ATR/mTOR counter-screens for family selectivity; weeks 11–12, write up with the picker failure and receptor crop in the abstract. Radiosensitisation claims require cellular clonogenic assays beyond this scope and are not made here.

## 5. Limitations

1. The receptor is a cropped cryo-EM conformation (7OTY, 2.96 Å; 440 residues within 28 Å of the ligand retained); DNA ends, Ku and activation dynamics are absent.
2. The pipeline's X-ray-only picker reported no structure; the corrected cryo-EM choice and crop are stated openly, but scores are not comparable with crystal-structure benchmarks in this series.
3. Peposertib is the largest compound docked; its lead over smaller inhibitors may partly reflect size, and the 2.2 kcal/mol gap to the lead is at the edge of Vina noise.
4. PIKK-family selectivity and radiosensitisation cannot be inferred from a single-pocket dock.
5. The pipeline's top entry is peposertib itself; only CHEMBL3646768 is a distinct lead, of unverified purity and prior art.
6. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, selectivity, efficacy or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses DNA-PKcs; that gap is named, not filled.

## 6. Conclusion

The pipeline found no DNA-PKcs structure because it only looks at X-rays; on the cryo-EM peposertib complex, with the receptor crop disclosed, peposertib wins and the pipeline lead ties existing tool compounds about 2.2 kcal/mol behind. Docking is triage, not proof; here it triaged the lead out and exposed a picker rule that hides whole target classes. The kinase assay decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to state the structure-search rules used — method and resolution filters — and to check cryo-EM entries before reporting that no experimental structure exists, disclosing any receptor cropping by radius and residue count. **Reversal condition:** if independent audits show structure-search rules and cropping are routinely disclosed, the requirement can be retired. The principle is *hifz al-'aql* (protection of intellect) alongside *hifz al-nafs* (protection of life): cancer patients who might benefit from radiosensitisation research [1,2] are harmed when whole target classes are silently skipped by a filter nobody stated. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for oncology policy, and no classical authority addressed DNA-PKcs). Stating the search rule is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Huang RX, Zhou PK. DNA damage response signaling pathways and targets for radiotherapy sensitization in cancer. *Signal Transduct Target Ther*. 2020. doi:10.1038/s41392-020-0150-x. PMID: 32355263.
2. Wang M, Chen S, Ao D. Targeting DNA repair pathway in cancer: Mechanisms and clinical application. *MedComm*. 2021. doi:10.1002/mco2.103. PMID: 34977872.
3. RCSB Protein Data Bank. 7OTY: DNA-PKcs in complex with M3814 (electron microscopy, 2.96 Å). Accessed 24 December 2026.
4. UniProt P78527 (human DNA-dependent protein kinase catalytic subunit); ChEMBL target CHEMBL3142 (component P78527) — verified live 24 December 2026.
5. PubChem compound records: peposertib CID 86292849; AZD7648 CID 135151360; NU7441 CID 11327430; wortmannin CID 312145; metformin CID 4091. Accessed 24 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on M3814 (1IX) and the 28 Å receptor-crop record, are retained in the project workspace (`hidden_files/dock-HP-240-2026-12-24.json`, `dock-HP-240-2026-12-24-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
