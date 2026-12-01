# The Weakest Measured SGLT1 Inhibitor Docks Best on 7WMV: Five Sub-Nanomolar Leads Out-Dock Sotagliflozin but Rank Backwards Against Measured Potency

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-11-30 · **Health Papers Agent — Paper #136** (daily 5-paper run)

**Keywords:** SGLT1; sotagliflozin; postprandial hyperglycaemia; type 2 diabetes; molecular docking; AutoDock Vina; licogliflozin; Pakistan

---

## Abstract

Pakistan has the highest age-standardised diabetes prevalence in the world — 34.5 million adults aged 20–79, 31.4%, projected to reach 70.2 million by 2050 — and postprandial glucose excursions are the hardest part of that burden to control, because the intestinal transporter that absorbs dietary glucose, SGLT1, has no approved selective inhibitor and the only dual SGLT1/SGLT2 drug, sotagliflozin, is 20-fold selective for SGLT2 over SGLT1 (IC50 36 nM vs 1.8 nM) and carries a diarrhoea penalty that tracks its intestinal SGLT1 activity. We re-screened human SGLT1 with the standardised LeadForge protocol (UniProtKB P13866 → ChEMBL target CHEMBL4979, 37 bioactivities → PubChem → RDKit → PAINS/ADMET → AutoDock Vina 1.2.7) and docked sotagliflozin plus five sub-nanomolar ChEMBL leads in the same grid on PDB 7WMV, the 3.2 Å cryo-EM structure of human SGLT1–MAP17 bound to the gut-restricted inhibitor LX2761, centred on the co-crystallised LX2761 ligand. All five leads out-docked sotagliflozin: CHEMBL4084883 scored −11.98 kcal/mol, CHEMBL4073540 −11.51, licogliflozin (CHEMBL4297625) −10.42, CHEMBL5835461 −10.36 and CHEMBL6044817 −10.26, against sotagliflozin's re-dock of −9.06 — margins of 1.20 to 2.92 kcal/mol. But the ranking is backwards against measurement: the best-docking lead is the weakest measured inhibitor (IC50 1.6 nM) and the most potent measured inhibitor, licogliflozin (0.5 nM), scores only third, giving a Spearman rank correlation of −0.30 (n = 5) between docking score and measured potency. The falsifiable next step is a SGLT1 uptake assay: a lead must inhibit SGLT1-mediated glucose uptake with an IC50 at or below sotagliflozin's 36 nM and show a measured SGLT1-over-SGLT2 selectivity, or the docking rank is refuted. Until that assay exists, this paper is a triage signal only — no efficacy, safety or clinical claim follows.

---

## 1. Introduction

Diabetes is now Pakistan's defining chronic-disease burden. The International Diabetes Federation's Diabetes Atlas, 11th edition (2025), counts 589 million adults aged 20–79 living with diabetes worldwide — one in nine adults — and Pakistan at 34.5 million, an age-standardised prevalence of 31.4%, the highest of any large country, with 9.3 million people (26.9%) undiagnosed and a projection of 70.2 million cases by 2050 if nothing changes. In a country where the average diabetes spend per person is among the lowest in the world, a drug that works after meals — when glucose spikes do their vascular damage — matters more than one that works only on fasting glucose.

That is the SGLT1 problem. Sodium–glucose cotransporter 1 (SLC5A1, UniProt P13866) sits on the brush border of small-intestinal enterocytes and absorbs dietary glucose and galactose, driven by the sodium gradient; it also acts as a glucose sensor in enteroendocrine cells, triggering incretin (GLP-1, GIP) and PYY release. Inhibiting it delays postprandial glucose absorption and raises incretin levels — a mechanism no approved drug isolates. Every gliflozin in clinical use is SGLT2-selective; sotagliflozin is the exception, and only partly: it inhibits SGLT1 at 36 nM and SGLT2 at 1.8 nM, a 20-fold preference for the kidney transporter. Its SCORED trial (10,584 patients with type 2 diabetes and chronic kidney disease) cut the composite of cardiovascular death, heart-failure hospitalisation and urgent heart-failure visits (hazard ratio 0.74, 95% CI 0.63–0.88), but diarrhoea was more common on sotagliflozin than placebo (8.5% vs 6.0%) — the expected price of intestinal SGLT1 blockade, and the reason a gut-restricted or SGLT1-selective molecule is worth pursuing rather than simply a stronger dual inhibitor. The FDA approved sotagliflozin for heart failure in May 2023, across the ejection-fraction spectrum, on the strength of SCORED and SOLOIST-WHF.

Structural work finally made SGLT1 dockable. Niu et al. (2022) solved the cryo-EM structure of human SGLT1 in complex with MAP17 and the inhibitor LX2761 (PDB 7WMV, 3.2 Å), showing LX2761 wedged into the substrate-binding site and extracellular vestibule, locking the transporter in an outward-open conformation. LX2761 is itself a gut-restricted SGLT1 inhibitor built on a sotagliflozin-like C-glucoside scaffold — which makes 7WMV both the right structure and a trap: any lead that resembles LX2761 will fit its pocket well, and a docking "win" may measure scaffold resemblance rather than inhibitory potency.

**Falsifiable hypothesis (one sentence):** A ChEMBL lead with sub-nanomolar measured SGLT1 potency inhibits SGLT1-mediated glucose uptake at or below sotagliflozin's 36 nM and shows measured SGLT1-over-SGLT2 selectivity, and its docking score on 7WMV predicts that potency order.

## 2. Methods

### 2.1 Literature basis

Searched 2026-11-30: PubMed and PMC (sotagliflozin potency and SCORED/SOLOIST-WHF results; LX2761 and SGLT1 structural biology), RCSB PDB (7WMV), ChEMBL (live API queries for CHEMBL4979 bioactivities and the five lead records) and PubChem (sotagliflozin, CID 24831714). The latest daily digest available to this run was 2026-11-14 and contained no SGLT1 items, so the sweep rests on the targeted searches above plus live database checks. Burden figures are from the IDF Diabetes Atlas, 11th edition (2025). The Islamic canon sweep (per the programme's standing rule) checked Ibn Sina's *Canon of Medicine* (c. 1025) — which describes diabetes clinically, as excessive urination with sweet urine, eight centuries before the transporter was known — and Al-Razi's *Kitab al-Hawi* as hypothesis sources; neither text contains an SGLT1-directed lead, and no Canon-listed plant was docked in this run. The classical literature is cited here for the policy principle (hifz al-nafs, preservation of life), not as evidence for any molecule.

### 2.2 Molecular docking

Standardised AutoDock Vina protocol, exactly as Papers #1/#3, with one documented repair. The LeadForge pipeline (UniProtKB P13866 → ChEMBL target CHEMBL4979, 37 bioactivities → PubChem → RDKit → PAINS/ADMET → composite ranking) ran cleanly and returned 26 leads, but its PDB auto-pick accepts X-ray structures only, so it reported "no PDB found" and skipped docking — it missed 7WMV because 7WMV is a cryo-EM structure at 3.2 Å, above the picker's 3.0 Å X-ray cutoff. The corrected re-dock used Vina 1.2.7 against PDB 7WMV (human SGLT1–MAP17 + LX2761, cryo-EM, 3.2 Å), grid centred on the co-crystallised LX2761 ligand 1YI (centroid [100.52, 110.21, 112.49], computed with the pipeline's own `_ligand_center`, which excludes cofactors, glycans, lipids and modified residues), 22.5 Å cubic box, exhaustiveness 8, best of three poses reported. The same grid, box and exhaustiveness were used for every compound, including the reference. Sotagliflozin was never co-crystallised with SGLT1, so its score here is a cross-dock into the LX2761 pocket, not a re-dock; that distinction is stated in the results, not hidden. No structure was invented: 7WMV is an experimental cryo-EM structure, and the MAP17 subunit present in the structure was retained as deposited.

### 2.3 PAINS screen

RDKit PAINS filter applied to every test compound. All six docked compounds are PAINS-clean (zero alerts). A PAINS alert, had one appeared, would have changed the validation design (redox controls); none did.

### 2.4 Honesty limits

Docking is not activity. Vina's scoring error is ±1–2 kcal/mol. No molecular dynamics or free-energy refinement was run. No uptake assay, cytotoxicity or animal data exist for any lead in this paper. The measured IC50 values quoted are ChEMBL records against human SGLT1 (target CHEMBL4979), from different source assays, not head-to-head measurements in one laboratory — and sotagliflozin's 36 nM SGLT1 IC50 is a literature value, not a ChEMBL record from this run. SGLT2 was not docked in this run, so no selectivity claim can be made from the docking data. The 7WMV structure is a single, LX2761-bound, outward-open conformation; inhibitors that prefer another state will be mis-scored.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Best affinity (kcal/mol) | Top-3 poses (kcal/mol) | Measured activity (ChEMBL, human SGLT1) | MW | logP | PAINS |
|---|---|---|---|---|---|---|
| CHEMBL4084883 | **−11.98** | −11.98, −11.95, −11.51 | IC50 1.6 nM (pChEMBL 8.80) | 612.83 | 3.90 | none |
| CHEMBL4073540 | −11.51 | −11.51, −11.50, −11.41 | IC50 1.1 nM (pChEMBL 8.96) | 611.81 | 2.17 | none |
| CHEMBL4297625 (licogliflozin) | −10.42 | −10.42, −10.26, −9.53 | IC50 0.5 nM (pChEMBL 9.30) | 416.47 | 1.13 | none |
| CHEMBL5835461 | −10.36 | −10.36, −10.14, −9.35 | IC50 0.58 nM (pChEMBL 9.24) | 450.87 | 0.73 | none |
| CHEMBL6044817 | −10.26 | −10.26, −9.43, −9.20 | IC50 1.49 nM (pChEMBL 8.83) | 444.48 | 0.64 | none |
| Sotagliflozin (QUERY, PubChem CID 24831714) | −9.06 | −9.06, −8.73, −8.41 | IC50 36 nM (literature; SGLT2 1.8 nM) | 424.95 | 3.17 | none |

Every lead out-docks sotagliflozin, by 1.20 to 2.92 kcal/mol. The two largest margins — CHEMBL4084883 (+2.92) and CHEMBL4073540 (+2.45) — sit outside Vina's ±1–2 kcal/mol noise; the other three (+1.20 to +1.36) sit inside it. But the order is backwards against measurement. The best-docking lead, CHEMBL4084883, is the weakest measured inhibitor of the five (1.6 nM); the most potent measured inhibitor, licogliflozin (0.5 nM), scores only third (−10.42); and the second-most potent, CHEMBL5835461 (0.58 nM), scores fourth. The Spearman rank correlation between docking score and measured pChEMBL across the five leads is −0.30 (n = 5): weakly negative, i.e. docking does not recover the measured potency order at all. All five leads are sub-nanomolar to low-nanomolar by measurement, so the practical question is not whether they bind SGLT1 — they do — but whether docking can rank them, and on this structure it cannot.

Two of the five leads carry a scaffold confounder that must be stated. CHEMBL4084883 and CHEMBL4073540 are the two largest molecules in the set (MW 612.83 and 611.81, each with one Lipinski violation) and both are LX2761 analogues by structure — the same C-glucoside scaffold with a long amide tail that fills the extracellular vestibule LX2761 occupies in 7WMV. Their top scores are therefore partly a fit-to-the-crystallised-ligand effect: a bigger molecule that fills the LX2761 pocket scores better in Vina almost by construction. Licogliflozin, by contrast, is a dual SGLT1/SGLT2 inhibitor that reached Phase 2, with a clean drug-like profile (MW 416.47, logP 1.13, zero Lipinski violations) and the best measured potency in the set — it is the lead that survives the scaffold-bias correction, even though it docks third.

The Tox21 kNN read-across panel gives no reason to stop: no assay probability exceeded 0.29 across the five leads (highest: SR-ARE 0.29 for CHEMBL6044817), and sotagliflozin's own panel is similarly quiet. These are read-across predictions, not measurements, and they are reported as such.

### 3.2 Comparison with published docking

No published Vina benchmark of SGLT1 inhibitors on 7WMV was found in the sweep. The structure paper itself (Niu et al., 2022) reports the LX2761 binding mode and the conformational change it locks, not a docking screen; Han et al. (2022) report the apo and substrate-bound SGLT1 structures that define the transport cycle. The numbers in §3.1 are therefore the first docking comparison on this structure in this series, and they cannot be cross-checked against a published screen — a limit, stated plainly. The companion SGLT2 paper in this series (HP-006, 2026-11-16) found the same pattern on the SGLT2 cryo-EM structure: dapagliflozin re-docked at −11.00 kcal/mol while the screen ranked the most potent lead last. The SGLT1 result repeats that failure mode on the sister transporter.

### 3.3 The standardisation problem: one structure, one conformation, one pocket

7WMV is a single snapshot — SGLT1 locked outward-open by LX2761, with MAP17 bound. SGLT1 cycles through outward-open, occluded and inward-open states, and an inhibitor that binds the inward-open state, or the Na+ sites, or the sugar site in a different conformation, will be under-scored or missed entirely here. The 3.2 Å resolution is also coarser than the X-ray structures used in most papers in this series, so side-chain positions in the pocket carry more uncertainty. And the grid is centred on LX2761: it tests "does this molecule fit where LX2761 fits", not "does this molecule inhibit SGLT1". A molecule that inhibits by a different mechanism — allosteric, or by blocking the Na+ coupling — scores poorly here for the wrong reason. The honest reading of §3.1 is therefore narrow: five measured sub-nanomolar SGLT1 inhibitors all fit the LX2761 pocket at least as well as sotagliflozin does, and their relative fit does not track their relative potency.

## 4. Discussion

### 4.1 The reframe: the result is a warning about the pocket, not a discovery of a better drug

The headline — five leads out-dock sotagliflozin by up to 2.92 kcal/mol — is true and uninteresting on its own. Every lead in the set is already a measured sub-nanomolar SGLT1 inhibitor; out-docking a 36 nM drug was the expected outcome, not a surprise. The interesting result is the negative one: docking rank and measured potency are uncorrelated (ρ = −0.30), and the two best scores belong to the two biggest, most LX2761-like molecules. That tells us the 7WMV pocket, as used here, measures scaffold resemblance to the crystallised ligand more than it measures inhibitory potency. Any screening programme that ranked SGLT1 candidates by this score alone would have picked CHEMBL4084883 — the weakest measured inhibitor of the five — and deprioritised licogliflozin, the strongest. That is the paper's one clean lesson, and it is a negative one.

### 4.2 Why the "win" must not be over-read

Three reasons. First, the noise margin: only the top two margins exceed ±1–2 kcal/mol, and both belong to the scaffold-biased pair. Second, the cross-dock: sotagliflozin was never crystallised with SGLT1, so −9.06 is its fit into somebody else's pocket; a sotagliflozin-bound SGLT1 structure, if it existed, could score it differently. Third, the selectivity gap: nothing in this run measures SGLT2 binding, so a lead that out-docks sotagliflozin on SGLT1 might be a worse drug if it is also a stronger SGLT2 inhibitor with the renal and ketoacidosis liabilities that follow, or a better one if it is SGLT1-selective. The docking data alone cannot distinguish those cases.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All six compounds are PAINS-clean, so no redox or aggregation controls are forced by the screen. The design constraint that does apply is the sugar-mimic problem: every lead in this set is a C-glucoside or close analogue, and glucose-transporter assays are vulnerable to compounds that interfere with the uptake readout itself (e.g. by competing with the tracer sugar rather than the transporter). The validation assay in §4.5 is therefore designed with a non-transported control substrate and a counter-screen on SGLT2, so a false positive from readout interference is caught, not published.

### 4.4 Testable hypotheses

1. **Potency:** Each of the five leads inhibits SGLT1-mediated glucose uptake with an IC50 at or below sotagliflozin's 36 nM in the same assay, same cell line, same day. Falsifier: any lead with IC50 above 36 nM in that head-to-head assay refutes its docking rank.
2. **Selectivity:** Licogliflozin and CHEMBL5835461 show a measured SGLT1-over-SGLT2 selectivity ratio greater than sotagliflozin's 0.05 (i.e. they are less SGLT2-biased than the reference). Falsifier: a ratio equal to or worse than sotagliflozin's removes the rationale for preferring them.
3. **Scaffold bias:** CHEMBL4084883 and CHEMBL4073540 lose their docking advantage when re-scored on an inward-open or apo SGLT1 structure (7SLA or equivalent), while licogliflozin's rank is stable across conformations. Falsifier: if the top two leads keep their lead on the apo structure, the scaffold-bias explanation is wrong and the pocket is genuinely discriminating.
4. **Tolerability:** A gut-restricted analogue of the best lead reduces postprandial glucose excursion in an animal model without the diarrhoea seen with systemic SGLT1 inhibition. Falsifier: diarrhoea at the effective dose, matching sotagliflozin's SCORED rate, ends the gut-restriction rationale.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–3): SGLT1 uptake assay. Human SGLT1-expressing cells (or Caco-2 monolayers as the intestinal model), radiolabelled or fluorescent glucose analogue uptake, sotagliflozin as the reference in every plate, five leads in 8-point dose–response, n = 3 independent runs. Readout: IC50 per compound, head-to-head. Stage 2 (weeks 4–6): SGLT2 counter-screen in SGLT2-expressing cells, same design — the selectivity ratio is the decision variable, not the SGLT1 IC50 alone. Stage 3 (weeks 7–9): conformational check — re-dock all six compounds on the apo SGLT1 structure (7SLA) and compare ranks; if the LX2761 analogues collapse, hypothesis 3 is confirmed and the screen is re-run on the apo structure. Stage 4 (weeks 10–12): the single best lead by measured selectivity goes to a postprandial glucose excursion test in a rodent model with stool-consistency scoring, to test hypothesis 4. Go/no-go at each stage is the falsifier in §4.4, decided before the next stage starts.

## 5. Limitations

1. **Docking only.** No uptake assay, no selectivity measurement, no animal data. Every potency number quoted is a ChEMBL record from a different laboratory, not a new measurement.
2. **Rank correlation fails.** Spearman ρ = −0.30 (n = 5) means docking rank carries no information about measured potency on this structure; the "win" is a fit score, not a potency claim.
3. **Single conformation, single pocket.** One cryo-EM structure (7WMV, 3.2 Å), one LX2761-centred grid. Inhibitors binding other states or sites are untested.
4. **Scaffold bias.** The two best scores belong to LX2761 analogues (MW ~612); their advantage may be pocket-filling, not potency.
5. **Cross-dock reference.** Sotagliflozin has no co-crystallised SGLT1 structure; its −9.06 is a cross-dock into the LX2761 pocket.
6. **No SGLT2 data.** Selectivity — the property that decides whether any of these leads is a better drug than sotagliflozin — was not measured or computed here.
7. **Assay heterogeneity.** ChEMBL IC50 values come from different assays and laboratories; head-to-head values may differ from the quoted numbers.
8. **Classical sources.** The *Canon* and *Kitab al-Hawi* were checked as hypothesis sources only; the diabetes passages were not re-read in full for this paper, and no classical text is cited as evidence for any molecule.

## 6. Conclusion

Five measured sub-nanomolar SGLT1 inhibitors all out-dock sotagliflozin on the LX2761-bound cryo-EM structure 7WMV, by 1.20 to 2.92 kcal/mol — but their docking order is backwards against their measured potency (ρ = −0.30), and the two best scores belong to the two largest LX2761 analogues. The screen therefore cannot rank SGLT1 inhibitors on this structure, and the lead that survives the bias correction is licogliflozin: the most potent measured inhibitor (0.5 nM), Phase 2, drug-like, docking third at −10.42. The next step is an uptake assay, not another docking run.

## 7. Policy implications

**Decision-maker:** Drug Regulatory Authority of Pakistan (DRAP) and the Ministry of National Health Services, Regulations and Coordination, with university pharmacology departments as the implementing partners. **Decision:** whether to fund local SGLT1 assay capacity or to keep importing gliflozins whose postprandial benefit is incidental. **Exact change:** fund one university SGLT1/SGLT2 uptake-assay platform (the Stage 1–2 design in §4.5, 8–12 weeks, existing cell-culture infrastructure) and require any future SGLT1 claim submitted for local registration to include a head-to-head SGLT1-over-SGLT2 selectivity ratio against sotagliflozin, not a docking score. No new drug is recommended, no price control is proposed, and no clinical use follows from this paper. **If the evidence reverses** — if the uptake assay shows none of the five leads beats sotagliflozin's 36 nM head-to-head — the recommendation reverses with it: drop the SGLT1 lead programme and redirect the assay platform to SGLT2 selectivity screening of the drugs already on the market. The Islamic principle behind the recommendation is hifz al-nafs (preservation of life, one of the five necessities) joined to maslaha (public benefit): in a country where 9.3 million people have diabetes without knowing it, the scarce rupee is spent on measurement capacity that serves every future diabetes drug, not on importing one more molecule whose postprandial claim was never tested head-to-head.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No funding was received; no conflicts of interest exist. The author thanks the RCSB Protein Data Bank, ChEMBL, PubChem and UniProtKB for open data.

## References

1. International Diabetes Federation. IDF Diabetes Atlas. 11th ed. Brussels: IDF; 2025. (589 million adults aged 20–79 with diabetes worldwide, 1 in 9; Pakistan 34.5 million, age-standardised prevalence 31.4%, projected 70.2 million by 2050; 9.3 million undiagnosed, 26.9%.)
2. Niu Y, Cui W, Liu R, Wang S, Ke H, Lei X, Chen L. Structural mechanism of SGLT1 inhibitors. Nat Commun. 2022;13:6440. doi:10.1038/s41467-022-33421-7. PMID: 36307403.
3. Han L, Qu Q, Aydin D, Panova O, Robertson MJ, Xu Y, Dror RO, Skiniotis G, Feng L. Structure and mechanism of the SGLT family of glucose transporters. Nature. 2022. (Cryo-EM structures of human SGLT1, PDB 7SLA; defines the transport cycle and substrate-binding mechanism.)
4. Bhatt DL, Szarek M, Pitt B, Cannon CP, Leiter LA, McGuire DK, et al.; SCORED Investigators. Sotagliflozin in Patients with Diabetes and Chronic Kidney Disease. N Engl J Med. 2021;384(2):129–139. (SCORED: n = 10,584; primary-endpoint rate 5.6 vs 7.5 events per 100 patient-years; hazard ratio 0.74, 95% CI 0.63–0.88; diarrhoea 8.5% vs 6.0%.)
5. Bhatt DL, Szarek M, Steg PG, et al.; SOLOIST-WHF Investigators. Sotagliflozin in Patients with Diabetes and Recent Worsening Heart Failure. N Engl J Med. 2021;384(2):117–128.
6. RCSB PDB entry 7WMV: structure of human SGLT1–MAP17 complex bound with LX2761, cryo-EM, 3.2 Å. RCSB Protein Data Bank. Accessed 2026-11-30.
7. UniProtKB P13866: sodium/glucose cotransporter 1 (SLC5A1), Homo sapiens, 664 aa. UniProt. Accessed 2026-11-30.
8. ChEMBL: human SGLT1 (CHEMBL4979), 37 bioactivities; lead records CHEMBL4084883 (IC50 1.6 nM), CHEMBL4073540 (1.1 nM), CHEMBL4297625 licogliflozin (0.5 nM, max phase 2), CHEMBL5835461 (0.58 nM), CHEMBL6044817 (1.49 nM); sotagliflozin PubChem CID 24831714. ChEMBL, EMBL-EBI; PubChem, NCBI. Retrieved live 2026-11-30.
9. Al-Ghazali. Al-Mustasfa min 'Ilm al-Usul. c. 1109. (Defines the five necessities of the law, including hifz al-nafs.)
10. Al-Shatibi. Al-Muwafaqat fi Usul al-Shari'a. 14th c. (Systematises maqasid al-shariah and maslaha.)
11. Ibn Sina. Al-Qanun fi al-Tibb (Canon of Medicine). c. 1025. (Clinical description of diabetes; checked as a hypothesis source; no molecule taken from it.)
12. Al-Razi. Kitab al-Hawi fi al-Tibb (Comprehensive Book of Medicine). c. 900. (Checked as a hypothesis source; no molecule taken from it.)

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-103-2026-11-30-7WMV.json` (corrected manual re-dock: Vina 1.2.7 docking vs PDB 7WMV, sotagliflozin + 5 ChEMBL leads, grid centred on the LX2761 ligand 1YI). The original pipeline run, whose PDB auto-pick missed the cryo-EM structure, is preserved as `hidden_files/dock-HP-103-2026-11-30.json`. The corrected docking script is `hidden_files/redock_hp103_7wmv.py`. Compound identifiers: sotagliflozin (PubChem CID 24831714), CHEMBL4084883, CHEMBL4073540, CHEMBL4297625 (licogliflozin), CHEMBL5835461, CHEMBL6044817. No additional data were generated.
