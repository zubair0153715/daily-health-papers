# A Covalent WRN Inhibitor Docks Worst and a BLM Inhibitor Docks Well: HRO761, VVD-133214 and ChEMBL Actives at the WRN Helicase Allosteric Site (8PFO)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 25 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

The Werner syndrome helicase WRN is a synthetic-lethal target in microsatellite instability-high (MSI-H) cancers, but no WRN inhibitor is approved; HRO761 and the covalent inhibitor VVD-133214 (RO7589831) are clinical-stage compounds. We asked whether a standard automated docking pipeline can benchmark WRN inhibitors at the HRO761 allosteric site. Identity audit passed: UniProt Q14191 (human WRN), ChEMBL CHEMBL2146312 (component Q14191, 161 activities with pChEMBL at least 5), and PDB 8PFO (1.90 Å), the WRN helicase domain in complex with HRO761, grid centre audited on HRO761 itself (YHC, 61 atoms) with zinc and waters excluded and no ATP, cofactor or lipid present. The pipeline run stalled once and timed out in its docking phase on retry, so the benchmark was run directly at the audited centre. Docking gave HRO761 −15.19 kcal/mol, ChEMBL active CHEMBL6193303 −13.59, CHEMBL6191148 −11.44, the BLM helicase inhibitor ML216 −10.60, VVD-133214 −8.26 and metformin −5.11 as negative control. The order tracks molecular size, the two best scores are pose outliers (second poses −11.76 and −9.81), a related-helicase inhibitor docks well, and the covalent inhibitor docks worst among actives because non-covalent docking cannot capture its Cys727 bond. Docking here cannot rank WRN inhibitors, show MSI selectivity, or substitute for a helicase assay. The claim would be refuted if a WRN helicase unwinding assay with BLM counter-screen showed ML216 inactive on WRN and VVD-133214 weaker than the ChEMBL actives in the docked order, under matched conditions.

**Keywords:** WRN helicase; HRO761; VVD-133214; RO7589831; microsatellite instability; synthetic lethality; ML216; molecular docking; AutoDock Vina

---

## 1. Introduction

Cancers with defective DNA mismatch repair accumulate microsatellite instability, and two independent genetic screens in 2019 showed that such cells depend on the RecQ helicase WRN for survival, while microsatellite-stable cells do not [1,2]. That synthetic lethality made WRN a drug target, but helicases were long considered hard to drug, and **no WRN inhibitor is approved anywhere** — that must be stated plainly before any number in this paper. Two clinical-stage inhibitors define the field. HRO761 is a potent, selective, non-covalent allosteric inhibitor that binds the interface of the D1 and D2 helicase domains and locks WRN in an inactive conformation; it killed MSI but not microsatellite-stable cells and entered a clinical trial in MSI tumours [3]. VVD-133214, also called RO7589831, is a covalent allosteric inhibitor that engages Cys727, binds cooperatively with nucleotide, and caused double-stranded DNA breaks and regression selectively in MSI-H models [4]; a first-in-human phase 1 trial in advanced MSI solid tumours has since reported manageable safety and preliminary activity, with partial responses in a minority of patients [5]. Neither result is a cure claim, and neither drug is available to patients outside trials.

A docking pipeline that screens WRN therefore owes a benchmark against these two compounds under one protocol — and an honest account of two known traps: VVD-133214's potency is partly covalent, which ordinary docking does not model, and WRN's allosteric pocket must be distinguished from related RecQ helicases such as BLM if selectivity is ever to be claimed.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked actives, AutoDock Vina at the co-crystallised ligand site — can benchmark WRN inhibitors against HRO761 well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish helicase inhibition, covalent engagement, MSI selectivity, efficacy, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 25 December 2026 plus the computation below. Every reference was verified against its Europe PMC or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing DNA helicases or microsatellite instability; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 25 December 2026 with target "Werner syndrome ATP-dependent helicase (WRN)" and query compound HRO761 (PubChem CID 166140536). The first attempt stalled for over 30 minutes before docking and was stopped; the retry without the proxy prefix completed pipeline steps 1–6 — target identification, known-ligand retrieval, query verification, similarity screen, ADMET/PAINS panel and lead ranking — but its separate docking phase exceeded the 1,500-second limit imposed on the retry, so the pipeline's own JSON was not saved. That failure is recorded in the run file rather than hidden, and the benchmark below was run directly at the audited centre with the identical Vina protocol. Identity audit passed at every level: UniProt Q14191 (WRN_HUMAN, *Homo sapiens*, 1,432 amino acids); ChEMBL CHEMBL2146312, a single-protein target whose component is Q14191, with 48 bioactivities retrieved by the pipeline and 161 activities at pChEMBL ≥ 5 in the live count — this target is not sparse in ChEMBL; and PDB 8PFO (below).

### 2.3 Benchmark re-dock with class controls

Structure 8PFO is the human WRN helicase domain (residues 517–945, UniProt Q14191, six engineered surface mutations) in complex with HRO761 at 1.90 Å [3,6]. HETATM audit: HRO761 itself (YHC, 61 atoms, chain A) is the drug site at the D1–D2 allosteric interface; the only other heteroatoms are one zinc ion and 216 waters, both excluded from centre selection by the pipeline's junk list. No ATP, nucleotide cofactor, lipid, glycan or modified residue is present, so the centre cannot have landed on a cofactor — the failure mode that invalidated earlier papers in this series. The grid centre (−8.36, −1.18, 25.29) is the YHC centroid from the pipeline's audited centre-picker; no centre was hand-rolled. Compounds: HRO761 (CID 166140536), the co-crystallised reference; VVD-133214/RO7589831 (CID 170717998), the covalent literature inhibitor, docked non-covalently; two top ChEMBL WRN actives, CHEMBL6193303 (helicase unwinding IC50 1.5 nM, assay CHEMBL6181966) and CHEMBL6191148 (full-length WRN unwinding IC50 0.228 nM, assay CHEMBL6187091); ML216 (CID 49852229), a BLM RecQ helicase inhibitor included as a related-helicase control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported, with all three poses retained in the raw file; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise, and this run adds three target-specific limits. First, size bias: HRO761 and CHEMBL6193303 weigh about 702 and 706 Da, so raw scores reward bulk. Second, pose inconsistency: the two best scores are outliers from their own second poses by 3.4 and 3.8 kcal/mol, so the headline numbers are the least reproducible in the table. Third, mechanism blindness: VVD-133214 inhibits by covalent bond formation to Cys727 cooperatively with nucleotide [4]; a non-covalent dock into the HRO761-shaped pocket, without nucleotide, cannot represent that mechanism and its score must not be read as weakness. The receptor is one rigid, surface-mutated helicase-domain conformation; DNA substrate, ATP, the exonuclease domain and the MSI cellular context are absent. No helicase, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina best (kcal/mol) | Other poses | MW | logP | PAINS |
|---|---|---|---|---|---|---|
| HRO761 | literature WRN inhibitor; co-crystallised ligand | −15.19 | −11.76, −11.38 | 702.1 | 3.33 | none |
| CHEMBL6193303 | ChEMBL WRN active, IC50 1.5 nM | −13.59 | −9.81, −8.70 | 705.6 | 3.94 | none |
| CHEMBL6191148 | ChEMBL WRN active, IC50 0.228 nM | −11.44 | −11.12, −10.64 | 648.8 | 2.94 | none |
| ML216 | BLM RecQ helicase inhibitor (control) | −10.60 | −9.83, −9.57 | 383.3 | 4.40 | none |
| VVD-133214 (RO7589831) | literature covalent WRN inhibitor | −8.26 | −8.01, −7.92 | 437.5 | 3.45 | none |
| Metformin | negative control | −5.11 | −5.06, −4.69 | 129.2 | −1.24 | none |

Read naively, the table says HRO761 is the best WRN inhibitor and VVD-133214 the worst active. Both readings are artefacts. The ranking is almost a molecular-weight ranking: the three compounds above 640 Da take the top three places, and HRO761's −15.19 is a single pose 3.43 kcal/mol better than its own second pose in its own co-crystal pocket — a pose-sampling outlier, not measured affinity, especially as its reported biochemical potency is nanomolar, not the picomolar value a literal reading of −15.19 kcal/mol would imply [3]. CHEMBL6193303 shows the same pattern (−13.59, then −9.81). CHEMBL6191148, the most potent compound in the table by measured IC50 (0.228 nM), docks third with the most consistent poses. ML216, an inhibitor of the related BLM helicase with no claim to WRN selectivity, docks at −10.60 with consistent poses at barely half HRO761's weight — by ligand efficiency it is the strongest scorer in the table, which means this pocket and protocol do not demonstrate WRN-over-BLM selectivity at all. VVD-133214's −8.26, with tight pose agreement, is exactly what non-covalent docking should give for a compound whose real potency comes from a covalent bond and nucleotide cooperativity that the model omits [4,5]; its phase 1 activity [5] was achieved by the mechanism docking cannot see. What docking does show is coarse separation from the negative control (metformin −5.11) and that large allosteric-site chemotypes fit the HRO761 pocket. It does not rank these inhibitors, and the honest claim template is: "large WRN actives fit the 8PFO allosteric pocket in silico; potency order, covalent engagement and RecQ selectivity are untested by this method."

## 4. Discussion

The reframe is that WRN is a case where the two best-validated inhibitors defeat the benchmark in opposite directions. HRO761, docked back into its own structure, produces an inflated, pose-unstable score because it is very large; VVD-133214 produces a modest, pose-stable score because its mechanism is covalent. A pipeline that reported either number without the pose spread, the molecular weights and the mechanism note would mislead in both directions — over-promoting HRO761 analogues on size alone and discarding covalent chemotypes that include a compound with human phase 1 activity [5]. The ML216 result is the third warning: a BLM inhibitor fits the WRN allosteric pocket comfortably in silico, so any future WRN lead from this protocol needs a BLM counter-screen before the word "selective" is used, mirroring the selectivity profiling the HRO761 and VVD-133214 programmes themselves reported [3,4]. The ChEMBL actives are genuinely potent in helicase unwinding assays, but their docked order inverts their measured order, which is the clearest single statement of this protocol's ranking limit at this target.

Testable hypotheses: (i) in a WRN helicase unwinding assay, CHEMBL6191148 is more potent than CHEMBL6193303, reversing the docked order; (ii) ML216 inhibits WRN unwinding only weakly or not at all despite its −10.60 dock, showing the pocket fit is not functional inhibition; (iii) VVD-133214 shows time-dependent WRN inhibition that is abolished by a Cys727 mutation, while HRO761 inhibition is not — the mechanistic split docking cannot see. An 8–12-week validation path for a university biochemistry laboratory, using recombinant WRN helicase domain and a fluorescence unwinding assay of the type behind the ChEMBL records: weeks 1–3, establish the assay with HRO761 as positive control; weeks 4–7, dose–response for the two ChEMBL actives, ML216 and VVD-133214 with and without pre-incubation to expose covalent time-dependence; weeks 8–10, BLM counter-screen for every compound; weeks 11–12, write up with pose spreads and molecular weights printed next to every score. Only a compound that inhibits WRN, spares BLM and shows the expected mechanism earns cell work in MSI-H versus microsatellite-stable lines; nothing in this paper supports any clinical use, and no WRN drug is approved.

## 5. Limitations

1. One rigid, surface-mutated WRN helicase-domain conformation (8PFO, 1.90 Å); DNA, ATP, exonuclease domain and cellular MSI context are absent.
2. The two best scores are pose outliers (3.4–3.8 kcal/mol above their second poses) and the ranking tracks molecular weight; raw scores must not be read as affinities.
3. VVD-133214's covalent Cys727 mechanism and nucleotide cooperativity are unmodelled; its docked score understates its real potency by design.
4. ML216, a BLM inhibitor, docks well; WRN-over-BLM selectivity is not demonstrated by this protocol.
5. The pipeline's first run stalled and its retry timed out in the docking phase without saving its JSON; the benchmark was run directly at the audited centre and the failure is recorded in the run file.
6. No laboratory data of any kind were generated; nothing here is evidence of helicase inhibition, selectivity, MSI-specific killing, efficacy or safety. No WRN inhibitor is approved.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses WRN or MSI; that gap is named, not filled.

## 6. Conclusion

At an audited centre, with class controls in the table, docking at the WRN allosteric site rewards size, inflates its own co-crystallised ligand, cannot see the covalent inhibitor's mechanism, and cannot exclude a BLM inhibitor. That is a useful negative benchmark: it tells the next screen exactly which claims this protocol may not make. Docking is triage, not proof; the helicase assay decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to print all retained poses, molecular weight and mechanism class (covalent versus non-covalent) next to every docking score, and to include a related-target control compound where a selectivity claim is implied, so that size-inflated or mechanism-blind scores cannot be presented as rankings. **Reversal condition:** if independent audits show pose-spread, weight and mechanism reporting with related-target controls are routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life) alongside *hifz al-'aql* (protection of intellect): MSI-H cancer patients, for whom WRN inhibition is promising but still unapproved and trial-only [3–5], are harmed by inflated in-silico rankings that steer scarce laboratory budgets toward bulk rather than mechanism. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for oncology policy, and no classical authority addressed WRN). Honest benchmark reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Chan EM, Shibue T, McFarland JM, et al. WRN helicase is a synthetic lethal target in microsatellite unstable cancers. *Nature*. 2019. doi:10.1038/s41586-019-1102-x. PMID: 30971823.
2. Lieb S, Blaha-Ostermann S, Kamper E, et al. Werner syndrome helicase is a selective vulnerability of microsatellite instability-high tumor cells. *eLife*. 2019. doi:10.7554/elife.43333. PMID: 30910006.
3. Ferretti S, Hamon J, de Kanter R, et al. Discovery of WRN inhibitor HRO761 with synthetic lethality in MSI cancers. *Nature*. 2024. doi:10.1038/s41586-024-07350-y. PMID: 38658754.
4. Baltgalvis KA, Lamb KN, Symons KT, et al. Chemoproteomic discovery of a covalent allosteric inhibitor of WRN helicase. *Nature*. 2024. doi:10.1038/s41586-024-07318-y. PMID: 38658751.
5. Yap TA, Fontana E, Cook N, et al. Werner helicase inhibitor for advanced microsatellite instability solid tumors: a phase 1 trial. *Nature Medicine*. 2026. doi:10.1038/s41591-026-04657-3. PMID: 42811189.
6. RCSB Protein Data Bank. 8PFO: Crystal structure of WRN helicase domain in complex with HRO761 (1.90 Å). Accessed 25 December 2026.
7. UniProt Q14191 (human bifunctional 3'-5' exonuclease/ATP-dependent helicase WRN); ChEMBL target CHEMBL2146312 (component Q14191), activities CHEMBL6193303 (assay CHEMBL6181966) and CHEMBL6191148 (assay CHEMBL6187091) — verified live 25 December 2026.
8. PubChem compound records: HRO761 CID 166140536; VVD-133214/RO7589831 CID 170717998; ML216 CID 49852229; metformin CID 4091. Accessed 25 December 2026.

## Data availability

Pipeline run record and benchmark raw outputs (JSON), including the centre audit on HRO761 (YHC) with zinc/water exclusion and all retained poses, are retained in the project workspace (`hidden_files/dock-HP-263-2026-12-25.json`, `dock-HP-263-2026-12-25-CORRECTED.json`, script `hidden_files/supp_dock_hp263.py`) and are available from the author on request. No new experimental data were generated.
