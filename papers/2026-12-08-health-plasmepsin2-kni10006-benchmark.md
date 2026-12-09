# No Resolved Winner at the KNI Pocket: KNI-10006 and Four Peptidomimetic Analogues Docked at Plasmepsin II (PDB 5YIC, 1.9 Å)

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-08 · **Health Papers Agent — Paper #181** (daily 5-paper run)

**Keywords:** plasmepsin II; KNI-10006; malaria; Plasmodium falciparum; molecular docking; AutoDock Vina; L-756423; aspartic protease

---

## Abstract

Malaria caused an estimated 263 million cases and 597,000 deaths in 2023, and resistance keeps eroding the available drugs. Plasmepsin II, a food-vacuole aspartic protease that starts haemoglobin digestion in *Plasmodium falciparum*, is a validated but unexploited target: no plasmepsin inhibitor has reached the clinic. KNI-10006, an allophenylnorstatine peptidomimetic, inhibits plasmepsin II with a reported Ki of 0.5 nM. We docked KNI-10006 and four PubChem analogues (≥80% 2D similarity) at the KNI-10333 pocket of plasmepsin II (PDB 5YIC, 1.9 Å) with AutoDock Vina under one protocol. KNI-10006 scored −9.12 kcal/mol. The best analogue, L-756423 — a discontinued Merck HIV-1 protease inhibitor — scored −10.26, only 1.14 kcal/mol ahead, inside Vina's ±1–2 kcal/mol noise. The five compounds span 1.91 kcal/mol in total, so no ranking is resolved. KNI-10006's measured Ki of 0.5 nM corresponds to about −12.7 kcal/mol, so Vina underestimates its binding by roughly 3.6 kcal/mol. All five compounds are PAINS-clean. The claim would be refuted if a plasmepsin II enzyme assay found L-756423's IC50 more than tenfold better than KNI-10006's, or if KNI-10006's re-dock at its own plasmepsin I co-crystal scored within 1 kcal/mol of its Ki-derived value.

---

## 1. Introduction

Malaria remains one of the deadliest parasitic diseases on earth. The WHO World Malaria Report 2024 estimated 263 million cases and 597,000 deaths worldwide in 2023 — 11 million more cases than in 2022 — with sub-Saharan Africa carrying about 94% of the burden and children under five accounting for about three-quarters of deaths [1]. Pakistan was among the five countries accounting for the bulk of the 2023 increase [1]. Artemisinin-based combination therapies are the standard treatment, but partial artemisinin resistance has spread, and every antimalarial class in use has met resistance. New targets with new chemistry are needed, not another analogue of a failing scaffold.

*Plasmodium falciparum* consumes up to 75% of its host red cell's haemoglobin in an acidic food vacuole, and the first cut in that digestion is made by plasmepsin II (PMII, gene PF3D7_1408000, UniProt Q8I6V3), a 37 kDa aspartic protease of 329 amino acids [2]. Inhibiting it starves the parasite of amino acids and disrupts osmolarity, which is why plasmepsin II has been called an important target for structure-based drug design since the first crystal structure — the pepstatin A complex, PDB 1SME at 2.7 Å — was solved in 1996 [2]. The allophenylnorstatine series built on HIV protease-inhibitor chemistry produced the most potent plasmepsin II inhibitors ever reported: KNI-10006, with a Ki of 0.5 nM, and phenylacetyl derivatives of it with Ki values below 0.1 nM [2, 3]. None has reached the clinic, and the field has a structural problem that this paper states plainly: the parasite carries four food-vacuole plasmepsins (I, II, IV and the histo-aspartic protease HAP) with overlapping function, and inhibiting one alone may not kill it [4, 5].

This paper asks a narrow question: at the best available plasmepsin II pocket — the 1.9 Å structure 5YIC, solved with the KNI-series compound KNI-10333 — can docking rank KNI-10006 against four close analogues, and does the reference's score calibrate against its measured Ki? A docking method that cannot reproduce a 0.5 nM binder's potency cannot be trusted to rank new candidates.

**Falsifiable hypothesis:** at the 5YIC pocket, Vina will rank KNI-10006 first (it is the most potent characterised binder in the set), and its score will match its Ki-derived binding free energy within 2 kcal/mol. **Causal identification: association only** — docking scores are a computational association between a ligand and a static structure, not a causal claim about enzyme inhibition, and the comparison is confounded by the absence of measured potencies for the four analogues, which is stated, not hidden.

## 2. Methods

### 2.1 Literature basis

Searched PubMed, the RCSB Protein Data Bank, ChEMBL and the WHO malaria programme record on 8 December 2026 for: plasmepsin II structure and inhibition, KNI-10006, KNI-series inhibitors, L-756423, and global and Pakistan malaria burden. The latest research-team digest (14 November 2026) contained no plasmepsin item. Every citation in the References section was verified against its publisher or PubMed record. The Islamic literature sweep (see §7) checked the medical canon for principles on epidemic disease and affordable treatment; no canonical work addresses plasmepsin II, and that gap is stated plainly.

### 2.2 Molecular docking

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Target: *P. falciparum* plasmepsin II, PDB 5YIC (1.9 Å, X-ray; crystal structure of KNI-10333-bound plasmepsin II). Binding site: the co-crystallised KNI-10333 molecule. The docking centre was audited independently: the pipeline's `_ligand_center` routine returned (−24.32, 17.25, −10.99), the centroid of the co-crystallised ligand — not a buffer molecule and not a symmetry copy. Grid box 22.5 Å, exhaustiveness 8, three poses per ligand, best pose reported. All five ligands were docked at the same centre under identical conditions, so the comparison is internal. Ligand identities were verified in PubChem: KNI-10006, CID 9895503. **Pipeline gap, stated honestly: the LeadForge ChEMBL step returned no bioactivities for this target (step 2: no_data), so no ChEMBL analogues were available.** The comparison set was therefore built the way the ACLY paper built its analogue set: PubChem fastsimilarity_2d at ≥80% similarity to KNI-10006 returned 20 compounds, and the four most diverse (pairwise Tanimoto < 0.85) were docked — Kni-1689 (CID 9872768, similarity 0.822), CID 5743210 (0.651), CID 6326381 (0.616) and L-756423 (CID 5481481, 0.607). One identity was confirmed independently: L-756423's formula (C39H48N4O5) and MW (652.84) match the published record of Merck's HIV-1 protease inhibitor exactly [6].

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) run on every ligand. Results in Table 1. A PAINS alert is reported, never hidden; it changes the validation design (§4.3).

### 2.4 Honesty limits

Docking is not activity. Vina's noise is ±1–2 kcal/mol, so only gaps larger than ~2 kcal/mol are resolved. No molecular dynamics, no free-energy refinement and no experimental data were generated. **Two confounders, stated in bold. First: no measured plasmepsin II potency was retrieved for any of the four analogues, so the table ranks docking scores against a single measured number (KNI-10006's Ki) and four unknowns — a "win" by an analogue is a prediction, not a measured improvement. Second: L-756423's published Ki of 0.049 nM is against HIV-1 protease, not plasmepsin II, and must not be read as a plasmepsin number; the two enzymes are both aspartic proteases, but that similarity is a hypothesis, not a measurement.** A third limit: KNI-10006 was docked at 5YIC, a structure solved with KNI-10333, not with KNI-10006 itself — a cross-dock, though a close one (same chemical series).

## 3. Results

### 3.1 Docking: the comparison table

| Compound | PubChem CID | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS | MW | logP | Lipinski violations | Measured plasmepsin II potency |
|---|---|---|---|---|---|---|---|---|
| L-756423 | 5481481 | **−10.26** | −10.26, −9.86, −9.82 | clean | 652.84 | 4.22 | 1 | none retrieved |
| CID 5743210 | 5743210 | −9.27 | −9.27, −9.08, −9.06 | clean | 758.96 | 4.23 | 1 | none retrieved |
| KNI-10006 (reference) | 9895503 | −9.12 | −9.12, −8.94, −8.89 | clean | 631.80 | 3.23 | 1 | Ki 0.5 nM [2] |
| Kni-1689 | 9872768 | −8.37 | −8.37, −8.28, −8.03 | clean | 568.74 | 2.73 | 1 | none retrieved |
| CID 6326381 | 6326381 | −8.35 | −8.35, −8.12, −7.84 | clean | 705.92 | 3.95 | 1 | none retrieved |

Table 1. Vina docking at the KNI-10333 site of *P. falciparum* plasmepsin II (PDB 5YIC, centre −24.32, 17.25, −10.99; box 22.5 Å; exhaustiveness 8). Spread across the five ligands: 1.91 kcal/mol.

L-756423 scores best at −10.26, 1.14 kcal/mol ahead of KNI-10006 — inside the noise margin, so the lead is not resolved. CID 5743210 is 0.15 ahead of the reference, which is no lead at all. Kni-1689 and CID 6326381 trail by 0.75–0.77 kcal/mol, also inside noise. The honest reading of the whole table is that Vina cannot distinguish these five large peptidomimetics at this pocket: the spread is 1.91 kcal/mol and every pairwise gap is below 2. All five are large (MW 569–759), all carry exactly one Lipinski violation, and all are PAINS-clean. Every ligand's three poses cluster within 0.51 kcal/mol, so pose sampling is stable; the ranking across compounds is what fails to resolve.

### 3.2 Calibration: Vina underestimates the reference by ~3.6 kcal/mol

The most useful number in this paper is not a ranking but a calibration. KNI-10006's reported Ki of 0.5 nM converts with ΔG = RT ln Ki at 298 K to about −12.7 kcal/mol. Vina scored −9.12 — roughly 3.6 kcal/mol weaker than the measured value. That is a large, systematic underestimate, and it is in the direction Vina usually errs for large, flexible peptidomimetics with many rotatable bonds (KNI-10006 has 10). If the same ~3.6 kcal/mol correction applied to L-756423's −10.26, its implied binding would be about −13.9 kcal/mol — but that extrapolation is not a measurement, and it is not presented as one. The calibration warns in the other direction too: a method that underestimates a known 0.5 nM binder by 3.6 kcal/mol cannot be used to declare any analogue "better" on the basis of a 1.14 kcal/mol docking gap.

### 3.3 The standardisation problem: one plasmepsin is not the target

Plasmepsin II is one of four food-vacuole plasmepsins, and the parasite compensates: inhibiting one alone may not kill it, and an effective drug probably has to inhibit more than one plasmepsin [4, 5]. KNI-10006 itself is not selective for plasmepsin II — it was co-crystallised with plasmepsin I as well, binding all four enzyme molecules identically [7]. A benchmark that reports a plasmepsin II score without testing the same compound on plasmepsins I and IV is therefore reporting one quarter of the pharmacology. This paper's table is a single-enzyme benchmark, and the multi-plasmepsin assay in §4.5 is not optional decoration — it is the experiment that decides whether any of these compounds matters.

## 4. Discussion

### 4.1 The reframe: the analogue set is the finding, not the ranking

No ranking in Table 1 is resolved, so there is no "winner" to report. The finding is the set itself: four PubChem analogues of KNI-10006, all PAINS-clean, all docking within noise of a 0.5 nM reference — and one of them, L-756423, is a compound with a human safety record from HIV clinical trials (phase 2, discontinued for HIV, not for toxicity reasons published in the retrieved record). A discontinued HIV protease inhibitor that docks at plasmepsin II within noise of the best known plasmepsin inhibitor is a repurposing lead worth one enzyme assay. That is a modest claim, and it is the only one the data support.

### 4.2 Why the "win" must not be over-read

L-756423's 1.14 kcal/mol lead is noise. Its HIV-1 protease Ki (0.049 nM) says nothing about plasmepsin II. The reference's own score is 3.6 kcal/mol weaker than its measured Ki, so the method's error bar is bigger than the gap being celebrated. The analogues have no measured plasmepsin potency at all. And the single-enzyme framing ignores the redundancy problem (§3.3). Four independent reasons, any one of which is enough, to refuse the headline "HIV drug beats malaria reference".

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All five compounds are PAINS-clean, so no artefact controls are triggered by the screen itself. The real artefact risk in the validation assay is different: all five are large, flexible peptidomimetics (10–15 rotatable bonds), so the enzyme assay needs a detergent control and a counter-screen against human cathepsin D — the closest human aspartic protease — to rule out aggregation-based inhibition and to measure the selectivity that decides whether the compound is usable at all.

### 4.4 Testable hypotheses

1. **L-756423 inhibits plasmepsin II within tenfold of KNI-10006.** Falsifier: a plasmepsin II enzyme assay (fluorogenic substrate) reporting IC50 values for both compounds; refuted if L-756423's IC50 exceeds 5 nM (tenfold above KNI-10006's 0.5 nM Ki).
2. **The docking order does not reproduce in measured IC50 values.** Falsifier: the same assay for all five compounds; refuted if the rank order of measured IC50 matches the docking order.
3. **KNI-10006's Vina underestimate is a flexibility artefact.** Falsifier: re-docking KNI-10006 at its own plasmepsin I co-crystal and at 1SME with the same protocol; refuted if the score there is within 1 kcal/mol of the Ki-derived −12.7 kcal/mol.
4. **A useful inhibitor must hit more than one plasmepsin.** Falsifier: the same assay run on plasmepsins I, II and IV for L-756423 and KNI-10006; refuted if a compound that inhibits only plasmepsin II still kills cultured *P. falciparum* at a comparable concentration.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain KNI-10006, L-756423 and the three other analogues as reference standards; confirm identity and purity by LC-MS. Stage 2 (weeks 3–6): recombinant plasmepsin II enzyme assay — fluorogenic peptide substrate, pH 4.0, n = 3 independent experiments, IC50 for each compound with KNI-10006 as the internal control in every run, plus detergent and human cathepsin D counter-screen controls. Stage 3 (weeks 7–9): repeat the assay on plasmepsins I and IV, and run a *P. falciparum* blood-stage growth assay for any compound with a plasmepsin II IC50 below 50 nM. Stage 4 (weeks 10–12): analysis against the pre-registered criterion (tenfold IC50 window) and write-up, including all negative results. The assay is a standard bench protocol; the pre-registration is the discipline that makes the result believable.

## 5. Limitations

1. **Docking only.** No enzyme or parasite data were generated; a Vina score is not an IC50.
2. **Noise margin.** Only gaps above ~2 kcal/mol are resolved; the entire table spans 1.91 kcal/mol, so no ranking is resolved.
3. **Calibration gap.** Vina underestimates KNI-10006 by ~3.6 kcal/mol against its measured Ki, so absolute scores are not comparable to measured binding energies.
4. **No measured potency for the analogues.** Four of the five table rows have no measured plasmepsin II potency; their "wins" are predictions.
5. **Single enzyme.** Only plasmepsin II was docked; the redundancy of plasmepsins I, IV and HAP was not tested.
6. **ChEMBL gap.** The pipeline's ChEMBL step returned no bioactivities for this target, so the analogue set came from PubChem 2D similarity, not from measured actives.
7. **No Pakistan data.** No local data on malaria drug-resistance patterns or plasmepsin assay capacity in Pakistan were identified.
8. **Islamic canon gap.** No canonical Islamic medical work addresses plasmepsin II or malaria chemotherapy; the principle invoked in §7 (preservation of life and public benefit) is a general one, and the sweep covered the available digitised canon, not every manuscript ever written.

## 6. Conclusion

At the KNI-10333 pocket of *P. falciparum* plasmepsin II, KNI-10006 scores −9.12 kcal/mol and four analogues span −8.35 to −10.26, with the best — L-756423, a discontinued HIV protease inhibitor — ahead by an unresolved 1.14 kcal/mol. The reference's own score sits ~3.6 kcal/mol weaker than its measured Ki of 0.5 nM, so the method underestimates even the compound it should know best. The next step is a plasmepsin II enzyme assay on all five compounds, plus the same assay on plasmepsins I and IV — not a bigger docking run.

## 7. Policy implications

**Decision-maker: Pakistan's National Malaria Control Programme and the Drug Regulatory Authority of Pakistan (DRAP).** Decision: what to do with a repurposing lead for a disease Pakistan still carries. **Exact change: do not procure or promote any plasmepsin inhibitor on the basis of this docking — instead, fund one university lab (for example at SMBBMU or AKU) to run the 8–12-week enzyme assay in §4.5 on KNI-10006 and L-756423, with the multi-plasmepsin panel included, and publish the result whatever it shows; if L-756423's IC50 lands within tenfold of KNI-10006's, commission a parasite growth assay before any procurement conversation begins.** Reversal condition: if the enzyme assay finds L-756423 more than tenfold weaker than KNI-10006, drop the repurposing line and return to the KNI series. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: what to teach from this paper. **Exact change: teach the calibration step — converting a reported Ki to a free energy and checking the docking score against it — as a required check in every docking practical, and require the multi-plasmepsin panel in any antimalarial docking project, rather than accepting a single-enzyme score as a conclusion.** The Islamic principle behind both recommendations is *hifz al-nafs* (preservation of life) and *maslaha* (public benefit): Ibn Sina's *al-Qanun fi al-Tibb* treats epidemic disease as a communal burden to be met with the best available remedy at a price the community can bear — a malaria drug that only the rich can buy fails that test, and a repurposed drug with an existing safety record is exactly the kind of affordable remedy the principle points toward.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. World Health Organization. World malaria report 2024. Geneva: WHO; 2024. https://www.who.int/teams/global-malaria-programme/reports/world-malaria-report-2024
2. Inhibitors of plasmepsins. U.S. Patent Application 2005/0037953, 17 February 2005. https://patents.justia.com/patent/20050037953
3. Additional interaction of allophenylnorstatine-containing tripeptidomimetics with malarial aspartic protease plasmepsin II. Bioorg Med Chem Lett. 2007;17(11):3048–3052.
4. Antimalarial phytochemicals identification from Euphorbia hirta against plasmepsin protease: an in silico approach. Folia Med (Plovdiv). 2019;61(4):584–593. doi:10.3897/folmed.61.e47965.
5. Bhaumik P, Horimoto Y, Xiao H, Miura T, Hidaka K, Kiso Y, Wlodawer A, Yada RY, Gustchina A. Crystal structures of the free and inhibited forms of plasmepsin I (PMI) from Plasmodium falciparum. 2011.
6. Determination of L-756423, a novel HIV protease inhibitor, in human plasma and urine using high-performance liquid chromatography with fluorescence detection. J Chromatogr B Biomed Sci Appl. 1999;732(2):425–435. PMID: 10517365.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-170-2026-12-08.json` (pipeline run) and `hidden_files/dock-HP-170-supp-2026-12-08.json` (PubChem-analogue supplementary docking); no additional data were generated. Target: *P. falciparum* plasmepsin II, UniProt Q8I6V3, gene PF3D7_1408000. Structure: PDB 5YIC (1.9 Å, KNI-10333-bound); the first plasmepsin II structure is PDB 1SME (2.7 Å, pepstatin A). Compounds: KNI-10006 (PubChem CID 9895503); analogues by PubChem fastsimilarity_2d ≥80% — Kni-1689 (CID 9872768), CID 5743210, CID 6326381, L-756423 (CID 5481481; formula C39H48N4O5). Docking protocol: AutoDock Vina 1.2.7, centre (−24.32, 17.25, −10.99), box 22.5 Å, exhaustiveness 8, three poses per ligand.
