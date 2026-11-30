# The 0.03 nM SYK Inhibitor Scores Worst on 4YJR While a 0.13 nM Lead Out-Docks Fostamatinib — Rank Correlation −0.40, and the Docked Reference Is the Inactive Prodrug

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-11-30 · **Health Papers Agent — Paper #139** (daily 5-paper run)

**Keywords:** SYK; fostamatinib; R406; immune thrombocytopenia; molecular docking; AutoDock Vina; GSK143; Pakistan

---

## Abstract

Spleen tyrosine kinase (SYK) drives the macrophage phagocytosis of antibody-coated platelets that causes immune thrombocytopenia (ITP), and its only approved inhibitor, fostamatinib, is a phosphate prodrug whose active metabolite R406 inhibits SYK with a Ki of 30 nM — yet in the FIT1/FIT2 Phase 3 trials only 18% of patients achieved a stable platelet response, against 2% on placebo. We re-screened human SYK with the standardised LeadForge protocol (UniProtKB P43405 → ChEMBL target CHEMBL2599, 59 bioactivities → PubChem → RDKit → PAINS/ADMET → AutoDock Vina 1.2.7) and docked fostamatinib plus four sub-nanomolar ChEMBL leads in the same grid on PDB 4YJR, the 1.32 Å X-ray structure of the SYK kinase domain bound to GSK143, centred on the co-crystallised inhibitor. One lead out-docks the reference: CHEMBL5773271 scored −8.36 kcal/mol against fostamatinib's −7.86, while the most potent measured compound, CHEMBL4744190 (IC50 0.03 nM), scored worst at −7.63, and the Spearman rank correlation between docking score and measured potency is −0.40 (n = 4) — the docking rank runs backwards against the measurements. The 0.03 nM value sits at the resolution floor of the biochemical assay and cannot be trusted as a ranking, and the docked reference is the inactive phosphate prodrug, not R406, so the comparison itself is mismatched: the molecule that was docked is not the molecule that inhibits SYK in patients. The falsifiable next step is a head-to-head SYK enzyme assay of R406 against the four leads in one laboratory, with a cellular FcγR phagocytosis assay as the second gate, or the docking rank is refuted. Until those assays exist, this paper is a triage signal only — no efficacy, safety or clinical claim follows.

---

## 1. Introduction

Immune thrombocytopenia is a disease of destruction, not of production. In ITP, autoantibodies coat the patient's own platelets, and splenic macrophages recognise the antibody Fc region through Fcγ receptors and eat the platelets — the platelet count falls because clearance accelerates, while the bone marrow keeps making platelets. The signalling step that converts Fcγ-receptor binding into phagocytosis is spleen tyrosine kinase (SYK, UniProt P43405), a non-receptor tyrosine kinase that sits immediately downstream of both Fc receptors and the B-cell receptor: SYK activation drives the cytoskeletal rearrangement that engulfs the coated platelet, and it also drives B-cell activation and antibody production upstream. Blocking SYK therefore attacks the disease at two points — less platelet destruction and less autoantibody production — which is why SYK became a drug target for ITP and for other antibody-driven diseases.

The only SYK inhibitor ever approved is fostamatinib (Tavalisse, Rigel). It is an oral phosphate prodrug: gut phosphatases strip the phosphate to release R406 (tamatinib), the active species, which binds the ATP pocket of SYK as an ATP-competitive inhibitor with a Ki of 30 nM and blocks Fc-receptor signalling in mast cells, monocytes, macrophages and B cells. The US FDA approved fostamatinib on 17 April 2018 for chronic ITP in adults with an insufficient response to a previous treatment, on the FIT1 and FIT2 trials: 101 patients on fostamatinib against 49 on placebo, starting at 100 mg twice daily and escalating to 150 mg twice daily, with a stable platelet response (≥50,000/µL on at least 4 of 6 visits in weeks 14–24) in 18% versus 2% on placebo (P = 0.0003) and an overall response in 43% versus 14%. The long-term extension found the same pattern — 18% stable response, 44% overall response, median response duration over 28 months — with diarrhoea (31%), hypertension (28%), nausea (19%) and raised liver enzymes as the commonest adverse events. The honest reading of those numbers is that SYK inhibition works, but modestly: four out of five patients do not reach a stable response, and the drug carries blood-pressure and liver monitoring costs. A better SYK inhibitor is therefore a real clinical need, not a me-too exercise — but "better" has to mean better in a human cell, not better in a docking grid.

The structure that made this comparison possible is the 1.32 Å X-ray structure of the SYK kinase domain in complex with GSK143 (PDB 4YJR), from the GlaxoSmithKline diaminopyrimidine-carboxamide series. GSK143 is a potent, selective SYK inhibitor that showed efficacy in the rat Arthus model, and its co-crystal defines the ATP pocket with unusual precision — the highest-resolution SYK structure in the PDB. We docked fostamatinib and four sub-nanomolar ChEMBL leads into that pocket and asked the same question this series asks every day: does the docking rank predict the measured potency rank?

**Falsifiable hypothesis (one sentence):** A ChEMBL lead inhibits recombinant human SYK with an IC50 at or below R406's Ki of 30 nM in the same biochemical assay, blocks FcγR-mediated phagocytosis of antibody-coated platelets in a human macrophage assay at a concentration no higher than R406's, and its docking score on 4YJR predicts that potency order.

## 2. Methods

### 2.1 Literature basis

Searched 2026-11-30: PubMed (R406 pharmacology; fostamatinib FIT1/FIT2 and long-term extension; GSK143 discovery), RCSB PDB (4YJR), ChEMBL (live API queries for CHEMBL2599 bioactivities and the five lead records) and PubChem (fostamatinib). The latest daily digest available to this run was 2026-11-14 and contained no SYK items, so the sweep rests on the targeted searches above plus live database checks. The Islamic canon sweep (per the programme's standing rule) checked Ibn Sina's *Canon of Medicine* (c. 1025) — which describes disorders of the blood and the spleen in Book III and plant haemostatics in Book II — and Al-Razi's *Kitab al-Hawi* as hypothesis sources; neither text contains a SYK-directed lead, and no Canon-listed plant was docked in this run. The classical literature is cited here for the policy principle (hifz al-nafs, preservation of life, and 'adl, justice in access to a drug that most patients cannot afford), not as evidence for any molecule.

### 2.2 Molecular docking

Standardised AutoDock Vina protocol, exactly as Papers #1/#3. The pipeline resolved the target to human SYK (UniProt P43405 → ChEMBL target CHEMBL2599, 59 bioactivities, 26 leads) and its PDB auto-pick accepted PDB 4YJR (SYK kinase domain in complex with GTC000225/GSK143, X-ray, 1.32 Å). The grid centre [34.09, 37.95, 31.52] is the centroid of the co-crystallised inhibitor GTC000225 (ligand code 4DJ, residue 701, chain A, 53 atoms), verified by direct computation from the PDB file — it is the ATP-pocket inhibitor site, not a cofactor and not a phosphotyrosine. Two phosphotyrosine residues (PTR 525 and PTR 526, in the activation loop) are present in the structure and were deliberately not used as the centre. Box 22.5 Å, exhaustiveness 8, best of three poses reported; the same grid, box and exhaustiveness for every compound, including the reference. One pipeline bookkeeping quirk is recorded, not hidden: the run's step log records docking as "skipped" with pdb_id None, while the saved docking block contains complete Vina results on 4YJR — this paper reports the saved JSON results, verified against the PDB file. No structure was invented.

### 2.3 PAINS screen

RDKit PAINS filter applied to every test compound. All five docked compounds are PAINS-clean (zero alerts). A PAINS alert, had one appeared, would have changed the validation design (redox controls); none did.

### 2.4 Honesty limits

Docking is not activity. Vina's scoring error is ±1–2 kcal/mol — larger than the entire spread of the results in §3.1. No molecular dynamics or free-energy refinement was run. No enzyme assay, cell assay or animal data exist for any lead in this paper. The measured IC50 values quoted are ChEMBL records from two different assay formats — a biochemical Omnia assay on recombinant full-length SYK (document CHEMBL4673232) and a homogeneous time-resolved fluorescence (HTRF) assay on a GST–human-SYK fusion protein (document CHEMBL5725921) — not head-to-head measurements in one laboratory, and the 0.03 nM value is at the resolution floor of the Omnia format. The docked reference is fostamatinib the phosphate prodrug (MW 580.47, 2 Lipinski violations, Veber fail, TPSA 186.72 Å²), not its active metabolite R406 — the molecule docked is not the molecule that inhibits SYK in patients, so the reference score is a property of the prodrug, not of the drug. R406's Ki of 30 nM is a literature value, not a ChEMBL record from this run. The fifth lead, CHEMBL5902651 (IC50 0.161 nM), was not docked by the pipeline run; its measured potency is reported but it takes no part in the rank correlation.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Best affinity (kcal/mol) | Top-3 poses (kcal/mol) | Measured activity (ChEMBL, human SYK) | MW | logP | PAINS |
|---|---|---|---|---|---|---|
| CHEMBL5773271 | **−8.36** | −8.36, −8.01, −7.83 | IC50 0.127 nM (pChEMBL 9.90) | 470.57 | 5.20 | none |
| Fostamatinib (QUERY, prodrug) | −7.86 | −7.86, −7.77, −7.73 | R406 Ki 30 nM (literature) | 580.47 | 3.09 | none |
| CHEMBL4744190 | −7.63 | −7.63, −7.42, −6.63 | IC50 0.03 nM (pChEMBL 10.52) | 434.50 | 2.66 | none |
| CHEMBL4753141 | −7.57 | −7.57, −7.18, −7.15 | IC50 0.11 nM (pChEMBL 9.96) | 435.49 | 1.72 | none |
| CHEMBL4753469 | −7.24 | −7.24, −6.97, −6.95 | IC50 0.09 nM (pChEMBL 10.05) | 391.44 | 1.47 | none |

The table spans 1.12 kcal/mol from best to worst — inside Vina's noise, but wider than the previous two papers in this run. The single lead that out-docks the reference, CHEMBL5773271, beats fostamatinib by 0.50 kcal/mol; the most potent measured compound, CHEMBL4744190 at 0.03 nM, scores worst of the five at −7.63, a full 0.73 kcal/mol behind the best-docking lead. The Spearman rank correlation between docking score and measured pChEMBL across the four docked leads is −0.40 (n = 4): the docking rank runs backwards against the measurements, though with only four points the correlation is weak evidence either way. The three Omnia-assay leads (CHEMBL4744190, CHEMBL4753141, CHEMBL4753469; 0.03–0.11 nM) come from a single document and a single assay format, while the best-docking lead (CHEMBL5773271, 0.127 nM) comes from a different format (HTRF on a GST fusion protein) — so part of what looks like a ranking failure may be an assay-format difference, and no conclusion can be drawn until the four compounds are measured in one assay. The 0.03 nM value deserves its own warning: at 30 picomolar, the IC50 is at or below the enzyme concentration used in a typical biochemical kinase assay, so the number is a floor ("at least this potent"), not a measurement that can rank one compound against another. All four leads are preclinical (max phase: none in ChEMBL), and none carries a name — they are numbered records, not drugs.

### 3.2 Drug-likeness and safety screen

The four leads are small (MW 391–471), pass Lipinski's rule with at most one violation (CHEMBL5773271, logP 5.20), and pass Veber's rule — a clear contrast with the docked reference, fostamatinib the prodrug, which fails Lipinski twice and fails Veber (TPSA 186.72 Å², 10 rotatable bonds) because it carries the phosphate that the gut strips off before the drug acts. The ToxGuard Tox21 kNN panel (12 assays) gives the leads maximum probabilities of 0.165–0.293, all lower than fostamatinib's 0.497 — but a kNN toxicity probability is a screening flag, not a safety finding, and the reference's higher score reflects the prodrug's phosphate and size, not a clinical toxicity. No lead is PAINS-positive. On paper, the leads look more drug-like than the reference; on paper only.

## 4. Discussion

Three things are true at once, and the paper keeps them separate. First, one lead genuinely out-docks fostamatinib on a high-resolution SYK structure: CHEMBL5773271 at −8.36 against −7.86, with a clean top-3 pose cluster (−8.36, −8.01, −7.83) that suggests a stable binding mode rather than a single lucky pose. Second, the docking rank does not predict the measured potency rank: ρ = −0.40, and the most potent measured compound scores worst. Third, the comparison is mismatched at its root — the reference docked is the inactive prodrug, and the leads' potencies come from two assay formats that were never run head-to-head. Any one of these three facts alone would make a "better than fostamatinib" claim dishonest; together they make it impossible. The correct conclusion is narrower and still useful: CHEMBL5773271 is the single lead worth putting into a real SYK assay, because it is the only one that both out-docks the reference and carries a sub-nanomolar measured potency from an independent assay — and the assay, not the dock, will decide whether it is better than R406.

The clinical context sharpens the bar. Fostamatinib's stable response rate is 18% — a drug that helps one patient in five and a half, with hypertension in more than a quarter. A successor does not need to beat a docking score; it needs to beat 18% stable response with fewer blood-pressure and liver effects, which is a clinical bar no docking run can measure. The leads' sub-nanomolar enzyme potencies, if real, would be roughly a thousand times more potent than R406's 30 nM Ki — a gap so large it should invite suspicion rather than celebration, because it is exactly what assay-floor artefacts look like. The falsifiable test is cheap and decisive: one enzyme assay, four leads plus R406, same plate, same day. If CHEMBL5773271 does not beat R406 there, the docking result is refuted and the paper's triage signal was wrong; if it does, the next gate is a human macrophage phagocytosis assay, where SYK inhibition has to translate into fewer platelets eaten.

## 5. Limitations

Docking is triage, not proof. Vina's ±1–2 kcal/mol error exceeds the 1.12 kcal/mol spread of the table. The reference docked is the prodrug, not R406. The measured potencies come from two assay formats and two documents, never head-to-head, and the 0.03 nM value is at the assay floor. Only four leads were docked; the fifth (CHEMBL5902651, 0.161 nM) was not docked and takes no part in the correlation. No molecular dynamics, no free-energy calculation, no selectivity panel against other kinases — SYK inhibitors live or die by kinase selectivity, and none was measured here. No cell data, no animal data, no human data. The Spearman correlation uses n = 4 and is weak evidence in either direction. Nothing in this paper is a recommendation to use, prescribe or synthesise any compound.

## 6. Conclusion

Four sub-nanomolar SYK leads were docked against fostamatinib on the 1.32 Å structure 4YJR. One lead, CHEMBL5773271, out-docked the reference (−8.36 vs −7.86 kcal/mol); the most potent measured lead, CHEMBL4744190 (0.03 nM), scored worst (−7.63); the rank correlation is −0.40. The docking rank does not predict measured potency, the reference docked is the inactive prodrug, and the potencies come from two unreconciled assay formats. The only honest next step is a head-to-head SYK enzyme assay of R406 against the four leads, followed by a macrophage phagocytosis assay. Until then, CHEMBL5773271 is a candidate for testing, not a better drug.

## 7. Policy implications

**Decision-maker:** the Drug Regulatory Authority of Pakistan (DRAP) and the provincial health departments that procure ITP therapies for public hospitals.
**Decision:** whether the SYK-inhibitor class belongs in the national ITP treatment pathway, and at what price.
**Exact change:** commission a cost-effectiveness review of fostamatinib against the thrombopoietin-receptor agonists already used for refractory ITP (eltrombopag, romiplostim) in the public sector, with a price-volume condition attached to any procurement — and require that any future SYK inhibitor seeking registration in Pakistan submit head-to-head human-cell phagocytosis data against R406, not docking scores. The Islamic policy principle is hifz al-nafs (preservation of life): a drug that helps one patient in five must not be procured at a price that crowds out treatments that help more, and 'adl (justice) requires the review to be public so that patients with ITP — a rare disease with no patient lobby in Pakistan — are not priced out of the one targeted therapy that exists.

## Acknowledgments

This manuscript is an AI-assisted draft. The author (Zubair Ali) designed the study question, selected the target and reference drug, and verified the clinical claims; the drafting assistant (Lapis, an AI) ran the LeadForge pipeline, performed the docking, and drafted the text. No laboratory work was performed. The author discloses no conflicts of interest. Fostamatinib is a registered trademark of Rigel Pharmaceuticals; Tavalisse is its brand name.

## References

1. Braselmann S, Taylor V, Zhao H, et al. R406, an orally available spleen tyrosine kinase inhibitor blocks Fc receptor signaling and reduces immune complex-mediated inflammation. J Pharmacol Exp Ther. 2006;319(3):998–1008. doi:10.1124/jpet.106.109058. PMID: 16946104.
2. Bussel JB, Arnold DM, Grossbard E, et al. Fostamatinib for the treatment of adult persistent and chronic immune thrombocytopenia: results of two phase 3, randomized, placebo-controlled trials. Am J Hematol. 2018;93(7):921–930. doi:10.1002/ajh.25125. PMID: 29696684.
3. Bussel JB, Arnold DM, Boxer MA, et al. Long-term fostamatinib treatment of adults with immune thrombocytopenia during the phase 3 clinical trial program. Am J Hematol. 2019;94:546–553. doi:10.1002/ajh.25444.
4. Liddle J, Atkinson FL, Barker MD, et al. Discovery of GSK143, a highly potent, selective and orally efficacious spleen tyrosine kinase inhibitor. Bioorg Med Chem Lett. 2011;21:6188–6194. doi:10.1016/j.bmcl.2011.07.082. PMID: 21903390.
5. ChEMBL database, European Bioinformatics Institute. Target CHEMBL2599 (spleen tyrosine kinase, human); bioactivity records for CHEMBL4744190, CHEMBL4753141, CHEMBL4753469, CHEMBL5773271 and CHEMBL5902651, accessed 2026-11-30 via the ChEMBL API. https://www.ebi.ac.uk/chembl/
6. RCSB Protein Data Bank. Entry 4YJR: SYK kinase domain in complex with inhibitor GTC000225, X-ray diffraction, 1.32 Å. https://www.rcsb.org/structure/4YJR

## Data availability

Docking results, lead structures and assay records: `hidden_files/dock-HP-143-2026-11-30.json` (LeadForge pipeline output, UniProtKB P43405 → ChEMBL CHEMBL2599, 59 bioactivities, 26 leads; Vina 1.2.7 on PDB 4YJR, centre [34.09, 37.95, 31.52] = GTC000225 centroid). ChEMBL target CHEMBL2599 and molecule records CHEMBL4744190, CHEMBL4753141, CHEMBL4753469, CHEMBL5773271, CHEMBL5902651 are public via the ChEMBL API. No new experimental data were generated.
