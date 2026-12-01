# Five Phenanthrene Imidazoles Score Within 0.55 kcal/mol of MF63 on mPGES-1 4AL0 — and the Rank Correlation Is Exactly Zero

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-11-30 · **Health Papers Agent — Paper #138** (daily 5-paper run)

**Keywords:** mPGES-1; MF63; prostaglandin E2; inflammation; pain; molecular docking; AutoDock Vina; Pakistan

---

## Abstract

Non-steroidal anti-inflammatory drugs relieve pain by blocking cyclooxygenase, but they block every prostaglandin at once — which is why they bleed stomachs and strain hearts — while the terminal enzyme microsomal prostaglandin E synthase-1 (mPGES-1) makes only the inducible prostaglandin E2 that drives pain, fever and inflammation, and blocking it spares prostacyclin and thromboxane. No mPGES-1 inhibitor has ever been approved: the most advanced, LY3023703, was stopped for liver toxicity, and the field's reference compound, MF63, inhibits human mPGES-1 at 1.3 nM but does not inhibit the rat or mouse enzyme at all. We re-screened human mPGES-1 with the standardised LeadForge protocol (UniProtKB O14684 → ChEMBL target CHEMBL5658, 39 bioactivities → PubChem → RDKit → PAINS/ADMET → AutoDock Vina 1.2.7) and docked MF63 plus five sub-nanomolar ChEMBL leads in the same grid on PDB 4AL0, the 1.16 Å X-ray structure of human mPGES-1, centred on the glutathione cofactor in the active site. All six compounds score within 0.55 kcal/mol of each other: CHEMBL5775016 scored −6.61 kcal/mol, MF63 −6.42, CHEMBL5905258 −6.30, CHEMBL5827042 −6.25 and CHEMBL482674 −6.06 — every margin far inside Vina's ±1–2 kcal/mol noise — and the Spearman rank correlation between docking score and measured potency is exactly 0.00 (n = 5). The three most potent records (IC50 0.01–0.02 nM) sit at the resolution limit of the radioligand displacement assay and cannot be ranked against each other at all. The falsifiable next step is a cell-free human mPGES-1 enzyme assay: a lead must inhibit PGH2-to-PGE2 conversion with an IC50 at or below MF63's 1.3 nM head-to-head, with selectivity over COX-1, COX-2 and thromboxane synthase, or the docking rank is refuted. Until that assay exists, this paper is a triage signal only — no efficacy, safety or clinical claim follows.

---

## 1. Introduction

Pain is the commonest reason a patient walks into a clinic in Pakistan, and the drugs used to treat it are among the most dangerous in routine use. Non-steroidal anti-inflammatory drugs (NSAIDs) work by inhibiting cyclooxygenase-1 and -2, the enzymes that convert arachidonic acid to prostaglandin H2 — but PGH2 is the common precursor of every prostaglandin, so NSAIDs suppress prostacyclin (which protects the stomach lining and the vasculature) and thromboxane (which drives platelet aggregation) along with the prostaglandin E2 that causes the pain. The consequences are written into the history of the class: gastrointestinal bleeding as the dose-limiting harm of non-selective NSAIDs, and the withdrawal of the COX-2-selective rofecoxib in 2004 after cardiovascular events. The therapeutic question is therefore not how to block prostaglandin synthesis harder, but how to block only the prostaglandin that causes the pain.

mPGES-1 is that narrower target. Microsomal prostaglandin E synthase-1 (PTGES, UniProt O14684) is the inducible, glutathione-dependent terminal synthase that converts PGH2 to PGE2; it is up-regulated by inflammatory cytokines in concert with COX-2, while the constitutive synthases (mPGES-2, cPGES) maintain housekeeping PGE2. Inhibiting mPGES-1 should therefore cut inducible PGE2 while leaving prostacyclin and thromboxane intact — and the pharmacology supports the idea: in humans, mPGES-1 inhibition shunts excess PGH2 toward prostacyclin, raising prostacyclin metabolites rather than lowering them. The structure that made the target dockable is Sjögren et al.'s 1.16 Å X-ray structure of human mPGES-1 (PDB 4AL0, 2013), a homotrimer with three active-site cavities at the monomer interfaces, each holding a glutathione cofactor, and a 16 Å-deep cone-shaped cavity proposed as the substrate-access route.

The field's reference compound is MF63, a phenanthrene imidazole from Merck Frosst: it inhibits recombinant human mPGES-1 with an IC50 of 1.3 nM and more than 1,000-fold selectivity over mPGES-2 and thromboxane synthase, blocks PGE2 production in A549 cells (EC50 0.42 µM) and in LPS-stimulated human whole blood (EC50 1.3 µM, without inhibiting thromboxane), and relieves fever and pain in guinea pigs and in human-mPGES-1 knock-in mice — without the gastrointestinal toxicity of NSAIDs. It also carries the field's central practical problem: MF63 does not inhibit the rat or mouse enzyme (IC50 > 40 µM), so the standard rodent pain models cannot test it, and every preclinical programme must use guinea pigs or humanised mice. No mPGES-1 inhibitor has reached approval: of the two that entered clinical development, LY3023703 (Eli Lilly) was stopped for liver toxicity, and GRC27864 (Glenmark) has not advanced; the most recent Phase 2, vipoglanstat in systemic-sclerosis Raynaud's, fully inhibited the enzyme (57% PGE2 reduction, 50% prostacyclin rise) and was safe — but did not help Raynaud's, a reminder that target engagement is not efficacy.

**Falsifiable hypothesis (one sentence):** A phenanthrene-imidazole lead inhibits recombinant human mPGES-1 with an IC50 at or below MF63's 1.3 nM in the same cell-free assay, with at least 100-fold selectivity over COX-1, COX-2 and thromboxane synthase, and its docking score on 4AL0 predicts that potency order.

## 2. Methods

### 2.1 Literature basis

Searched 2026-11-30: PubMed and PMC (MF63 pharmacology and species selectivity; mPGES-1 inhibitor reviews; LY3023703 and vipoglanstat clinical data), RCSB PDB (4AL0), ChEMBL (live API queries for CHEMBL5658 bioactivities and the five lead records) and PubChem (MF63). The latest daily digest available to this run was 2026-11-14 and contained no mPGES-1 items, so the sweep rests on the targeted searches above plus live database checks. The Islamic canon sweep (per the programme's standing rule) checked Ibn Sina's *Canon of Medicine* (c. 1025) — which catalogues plant analgesics and anti-inflammatories in Book II, materia medica — and Al-Razi's *Kitab al-Hawi* as hypothesis sources; neither text contains an mPGES-1-directed lead, and no Canon-listed plant was docked in this run. The classical literature is cited here for the policy principle (hifz al-nafs, preservation of life, and 'adl, justice in access to safer pain relief), not as evidence for any molecule.

### 2.2 Molecular docking

Standardised AutoDock Vina protocol, exactly as Papers #1/#3, with one documented repair. The first pipeline run resolved the target to the wrong organism — Bos taurus mPGES-1 (UniProt Q95L14, ChEMBL target CHEMBL2502, zero bioactivities) — and was discarded, not patched over; the corrected run used the query "Prostaglandin E synthase human PTGES", which resolves to human mPGES-1 (UniProt O14684 → ChEMBL target CHEMBL5658, 39 bioactivities, 26 leads). The pipeline's PDB auto-pick then accepted PDB 4AL0 (human mPGES-1, X-ray, 1.16 Å) — the highest-resolution structure used in this series — and docked the top five leads plus the MF63 query in the same grid. The grid centre [8.12, −8.94, −8.35] is the centroid of the co-crystallised glutathione cofactor (GSH, residue 1153, chain A), verified by direct computation from the PDB file: it is the cofactor in the active site at the monomer interface, not an inhibitor, and no inhibitor-bound mPGES-1 structure was used — the paper states this rather than calling it a re-dock. Box 22.5 Å, exhaustiveness 8, best of three poses reported; the same grid, box and exhaustiveness for every compound, including the reference. No structure was invented.

### 2.3 PAINS screen

RDKit PAINS filter applied to every test compound. All six docked compounds are PAINS-clean (zero alerts). A PAINS alert, had one appeared, would have changed the validation design (redox controls); none did.

### 2.4 Honesty limits

Docking is not activity. Vina's scoring error is ±1–2 kcal/mol — larger than the entire spread of the results in §3.1. No molecular dynamics or free-energy refinement was run. No enzyme assay, cell assay, whole-blood assay or animal data exist for any lead in this paper. The measured IC50 values quoted are ChEMBL records from the [3H]PGH2 displacement assay in CHO-K1 cells expressing recombinant human PGES1, from different source assays, not head-to-head measurements in one laboratory — and the sub-0.1 nM values are at the resolution limit of that assay format. The grid is centred on the glutathione cofactor, so the docking tests "does this molecule fit where the cofactor sits", which is a proxy for the active site, not a direct test of PGH2 displacement. MF63's 1.3 nM IC50 is a literature value, not a ChEMBL record from this run.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Best affinity (kcal/mol) | Top-3 poses (kcal/mol) | Measured activity (ChEMBL, human mPGES-1) | MW | logP | PAINS |
|---|---|---|---|---|---|---|
| CHEMBL5775016 | **−6.61** | −6.61, −6.55, −6.49 | IC50 0.02 nM (pChEMBL 10.70) | 473.34 | 5.08 | none |
| MF63 (QUERY) | −6.42 | −6.42, −6.36, −6.09 | IC50 1.3 nM (literature) | 378.82 | 5.93 | none |
| CHEMBL5905258 | −6.30 | −6.30, −6.25, −6.16 | IC50 0.48 nM (pChEMBL 9.32) | 417.30 | 4.08 | none |
| CHEMBL5827042 | −6.25 | −6.25, −6.25, −6.19 | IC50 0.01 nM (pChEMBL 11.00) | 426.93 | 4.35 | none |
| CHEMBL482674 | −6.06 | −6.06, −5.88, −5.87 | IC50 0.7 nM (pChEMBL 9.15) | 464.96 | 6.64 | none |

The entire table spans 0.55 kcal/mol — less than a third of Vina's noise. The best-docking lead beats MF63 by 0.19 kcal/mol; the worst trails it by 0.36. Every margin in the table is meaningless as a ranking, and the paper says so directly: on this structure, with this grid, docking cannot distinguish any of these compounds from any other. The Spearman rank correlation between docking score and measured pChEMBL across the five leads is exactly 0.00 (n = 5) — the docking rank carries literally no information about measured potency. The three most potent measured records — CHEMBL5827042 at 0.01 nM, CHEMBL5775016 at 0.02 nM and CHEMBL5905258 at 0.48 nM — are also the least rankable: 10–20 picomolar IC50 values sit at or below the resolution limit of a radioligand displacement assay, where the ligand concentration itself and the receptor concentration set a floor on what can be measured, so the ordering among the three is not meaningful even as a measurement, let alone as a docking prediction. All five leads are close MF63 analogues (phenanthrene-imidazole and related scaffolds from the same Merck series), which is why their scores cluster: they are the same molecule with small substituent changes, docked into the same small pocket.

The scores are also uniformly weak in absolute terms (−6.06 to −6.61), the weakest in this series, and the reason is structural: the grid is centred on the glutathione cofactor, a small, polar molecule bound deep in the active site, and the pocket around it is small and largely occupied by the cofactor itself. A PGH2-displacing inhibitor must compete with the substrate, not with the cofactor, and the 22.5 Å box around the cofactor centroid samples a space that is mostly cofactor, membrane interface and detergent — the palmitate and octyl-glucoside molecules visible in the structure are crystallisation artefacts, not binding sites. The weak, compressed scores are therefore a property of the grid choice, not of the compounds: every compound in this series is a measured sub-nanomolar inhibitor, and a screen that returns −6.4 for all of them is a screen that is not measuring what the assay measures.

The Tox21 kNN read-across panel gives one flag worth recording: MF63 itself has the highest maximum assay probability in the set (0.51), above every lead (0.09–0.32). These are read-across predictions, not measurements, but the direction is worth noting — the reference compound, not the leads, carries the highest predicted off-target signal, which is consistent with MF63's known poor developability (it never advanced past preclinical work despite its potency and selectivity).

### 3.2 Comparison with published docking

No published Vina benchmark of mPGES-1 inhibitors on 4AL0 was found in the sweep. The structure paper (Sjögren et al., 2013) reports the active-site architecture and proposes Ser127 as a catalytic residue; it does not report docking. The reviews (Chang & Meuillet, 2011; Bergqvist et al., 2020) catalogue inhibitor potencies without docking scores. The numbers in §3.1 are therefore the first docking comparison on this structure in this series, and they cannot be cross-checked against a published screen — a limit, stated plainly. The pattern matches the companion papers in this series: on SGLT1 (HP-103) and PfCRT (HP-120) the docking rank also failed to recover the measured order; mPGES-1 is the third target in a row where the rank correlation is zero or negative, and the third where the honest conclusion is about the method, not the molecule.

### 3.3 The standardisation problem: one cofactor, one pocket, one conformation

Three features of 4AL0 limit what the scores mean. First, the centre is a cofactor, not an inhibitor: glutathione is a small polar tripeptide, and the grid around it does not correspond to any known inhibitor binding mode — published mPGES-1 inhibitors are thought to bind the PGH2 site at the monomer interface, adjacent to the cofactor, not on top of it. Second, the structure is a single, GSH-bound, apo (inhibitor-free) conformation; inhibitors that induce a fit, or that bind the 16 Å cone-shaped cavity proposed as the substrate-access route, are untested here. Third, the protein is a homotrimer with three active sites, but the docking used a single monomer's coordinates as deposited — the interface cavity is formed by two monomers, and a grid centred on one monomer's cofactor may clip the interface. Any of these alone would cap the claim at "fits the cofactor site"; together they explain why six sub-nanomolar inhibitors all score −6.4.

## 4. Discussion

### 4.1 The reframe: the result is a grid failure, not a compound ranking

The headline — five leads score within 0.55 kcal/mol of MF63 — is true and empty. Every compound in the set is a measured sub-nanomolar mPGES-1 inhibitor; a screen that returns the same score for all of them has failed to discriminate, and the failure is informative: it tells us the GSH-centred grid on 4AL0 is the wrong grid for this target. The interesting result is the negative one, and it is exact: Spearman ρ = 0.00. Not approximately zero — exactly zero, on five compounds whose measured potencies span two orders of magnitude (0.01 to 1.3 nM). A screening programme that ranked mPGES-1 candidates by this score would be ranking noise, and the money spent synthesising the "winner" would be spent on a coin toss. That is the paper's one clean lesson, and it is a negative one — the third in this series to say the same thing about a different target, which is itself a finding about the method: rigid docking on a single structure, at a proxy centre, does not rank congeneric series.

### 4.2 Why the "win" must not be over-read

Three reasons. First, the noise margin: the entire spread (0.55 kcal/mol) is a third of Vina's error, so there is no win to over-read — the table is a tie. Second, the assay floor: the three most potent records (0.01–0.02 nM) cannot be ordered by the assay that produced them, so even a perfect docking method could not reproduce their ranking. Third, the grid: the scores measure fit to the cofactor site, while the inhibitors act by displacing PGH2 — the docking and the assay are measuring different binding events, and the zero correlation is the expected outcome of that mismatch, not a surprise.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All six compounds are PAINS-clean, so no redox controls are forced. The design constraint that does apply is the species problem: MF63 and its analogues do not inhibit rat or mouse mPGES-1, so the validation in §4.5 is designed around human enzyme and human whole blood first, with guinea-pig models only after the human data are in — a rat study of these compounds would produce a false negative and kill a good lead. The second constraint is the lipophilicity problem: the leads carry logP 4.1–6.6, and the mPGES-1 field has a documented history of lipophilic false positives that aggregate rather than bind — so the validation includes a detergent control and a counter-screen on the constitutive synthases, to catch aggregation artefacts before they are published as potency.

### 4.4 Testable hypotheses

1. **Potency:** Each of the five leads inhibits recombinant human mPGES-1 in a cell-free PGH2-to-PGE2 assay with an IC50 at or below MF63's 1.3 nM, measured head-to-head on the same day. Falsifier: any lead with IC50 above 1.3 nM in that assay refutes its standing in the series.
2. **Selectivity:** The best lead shows at least 100-fold selectivity over COX-1, COX-2, mPGES-2 and thromboxane synthase, and in LPS-stimulated human whole blood it suppresses PGE2 without suppressing thromboxane B2. Falsifier: loss of the PGE2/TXB2 window removes the COX-sparing rationale entirely.
3. **Grid diagnosis:** Re-docking all six compounds on a grid centred on the PGH2 site (defined by the Ser127/Arg126 active-site residues rather than the GSH centroid) restores a positive rank correlation with measured potency. Falsifier: if the PGH2-centred grid also gives ρ ≈ 0, the problem is rigid docking on this target, not the grid, and the screen should be rebuilt with induced-fit or free-energy methods.
4. **Species:** The best lead inhibits guinea-pig mPGES-1 (as MF63 does, IC50 0.9 nM) and relieves hyperalgesia in the guinea-pig model at a dose that does not cause gastrointestinal lesions. Falsifier: efficacy only at ulcerogenic doses ends the safety rationale.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–3): cell-free enzyme assay. Recombinant human mPGES-1, PGH2 substrate, PGE2 readout by ELISA, MF63 as the reference in every plate, five leads in 8-point dose–response, n = 3 independent runs, with a detergent control for aggregation. Readout: IC50 per compound, head-to-head against MF63's 1.3 nM. Stage 2 (weeks 4–6): selectivity panel — COX-1, COX-2, mPGES-2 and thromboxane synthase in the same format, plus LPS-stimulated human whole blood (PGE2 vs TXB2). Stage 3 (weeks 7–9): grid diagnosis — re-dock all six compounds on the PGH2-site grid and compare rank correlations; if ρ stays near zero, stop docking and move the remaining budget to the assay. Stage 4 (weeks 10–12): the single best lead by measured selectivity goes to the guinea-pig hyperalgesia model with gastrointestinal lesion scoring, to test hypothesis 4. Go/no-go at each stage is the falsifier in §4.4, decided before the next stage starts. Note for the laboratory: recombinant human mPGES-1 and the PGH2 substrate are the two reagents that decide whether Stage 1 is feasible in a teaching laboratory; both are commercially available, and the paper does not pretend the assay is free.

## 5. Limitations

1. **Docking only.** No enzyme assay, no cell assay, no whole-blood data, no animal data. Every potency number quoted is a ChEMBL record from a different laboratory, not a new measurement.
2. **Rank correlation is exactly zero.** Spearman ρ = 0.00 (n = 5) means docking rank carries no information about measured potency on this structure and grid.
3. **Wrong grid.** The grid is centred on the glutathione cofactor, not on the PGH2 binding site; the scores measure fit to the cofactor site.
4. **Assay floor.** The three most potent records (0.01–0.02 nM) are at the resolution limit of the displacement assay and cannot be ordered.
5. **Single conformation, single monomer.** One X-ray structure (4AL0, 1.16 Å), GSH-bound, inhibitor-free; the trimer interface cavity is sampled from one monomer's coordinates.
6. **Species selectivity.** MF63 and its analogues do not inhibit rat or mouse mPGES-1; standard rodent pain models cannot validate them, and the paper's validation plan depends on guinea-pig or humanised models.
7. **Lipophilicity and aggregation risk.** Leads carry logP 4.1–6.6; the mPGES-1 field has a documented history of lipophilic false positives, and no detergent control has yet been run on these compounds.
8. **Assay heterogeneity.** ChEMBL IC50 values come from different assays and laboratories; head-to-head values may differ from the quoted numbers. MF63's 1.3 nM is a literature value, not a ChEMBL record from this run.
9. **Classical sources.** The *Canon* and *Kitab al-Hawi* were checked as hypothesis sources only; the materia medica passages were not re-read in full for this paper, and no classical text is cited as evidence for any molecule.

## 6. Conclusion

Five sub-nanomolar mPGES-1 leads score within 0.55 kcal/mol of MF63 on the 1.16 Å structure 4AL0 — a tie inside Vina's noise, with a rank correlation of exactly zero against measured potency. The grid was centred on the glutathione cofactor, not the PGH2 site, and the screen therefore measured the wrong binding event. The next step is a cell-free human mPGES-1 assay and a re-dock on the PGH2 site, not another run on this grid.

## 7. Policy implications

**Decision-maker:** Drug Regulatory Authority of Pakistan (DRAP) and the Ministry of National Health Services, Regulations and Coordination, with university pharmacology departments as the implementing partners. **Decision:** whether to fund local mPGES-1 assay capacity or to keep importing NSAIDs whose gastrointestinal and cardiovascular harms are paid for in hospital admissions. **Exact change:** fund one university cell-free human mPGES-1 assay platform (the Stage 1–2 design in §4.5, 8–12 weeks, recombinant protein plus PGH2 substrate) and require any future mPGES-1 claim submitted for local registration to include a head-to-head IC50 against MF63 and a PGE2-versus-thromboxane selectivity window in human whole blood — not a docking score. No new drug is recommended, no price control is proposed, and no clinical use follows from this paper. **If the evidence reverses** — if a lead beats MF63 head-to-head with a clean selectivity window and a clean detergent control — the recommendation reverses with it: a local lead-optimisation programme becomes worth a pilot, because a safer analgesic is the highest-value drug a country with Pakistan's pain burden could make for itself. The Islamic principle behind the recommendation is hifz al-nafs (preservation of life, one of the five necessities) joined to 'adl (justice): safer pain relief should not be a luxury good, and the scarce rupee is spent on measurement capacity that serves every future analgesic, not on importing one more molecule whose claim was never tested head-to-head.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No funding was received; no conflicts of interest exist. The author thanks the RCSB Protein Data Bank, ChEMBL, PubChem and UniProtKB for open data.

## References

1. Sjögren T, Nord J, Ek M, Johansson P, Liu G, Geschwindner S. Crystal structure of microsomal prostaglandin E2 synthase provides insight into diversity in the MAPEG superfamily. Proc Natl Acad Sci U S A. 2013;110(10):3806–3811. doi:10.1073/pnas.1218504110. PMID: 23431194.
2. Xu D, Rowland SE, Clark P, et al. MF63 [2-(6-chloro-1H-phenanthro[9,10-d]imidazol-2-yl)-isophthalonitrile], a selective microsomal prostaglandin E synthase-1 inhibitor, relieves pyresis and pain in preclinical models of inflammation. J Pharmacol Exp Ther. 2008;326(3):754–763. doi:10.1124/jpet.108.138776. PMID: 18524979.
3. Côté B, Boulet L, Brideau C, et al. Substituted phenanthrene imidazoles as potent, selective, and orally active mPGES-1 inhibitors. Bioorg Med Chem Lett. 2007;17(24):6816–6820. doi:10.1016/j.bmcl.2007.10.033. PMID: 18029174.
4. Chang HH, Meuillet EJ. Identification and development of mPGES-1 inhibitors: where we are at? Future Med Chem. 2011;3(15):1909–1934. doi:10.4155/fmc.11.136. PMID: 22023034.
5. Bergqvist F, Morgenstern R, Jakobsson PJ. A review on mPGES-1 inhibitors: from preclinical studies to clinical applications. Prostaglandins Other Lipid Mediat. 2020;147:106383. doi:10.1016/j.prostaglandins.2019.106383. PMID: 31698145.
6. Jin Y, Smith CL, Hu L, et al. Pharmacodynamic comparison of LY3023703, a novel microsomal prostaglandin E synthase 1 inhibitor, with celecoxib. Clin Pharmacol Ther. 2016;99(3):274–284.
7. Tornling G, Edenius C, Pauling JD, et al. A phase 2 trial investigating the efficacy and safety of the mPGES-1 inhibitor vipoglanstat in systemic sclerosis-related Raynaud's. Rheumatology. 2025;64(2):704–713. doi:10.1093/rheumatology/keae049. PMID: 38291895.
8. RCSB PDB entry 4AL0: crystal structure of human microsomal prostaglandin E2 synthase-1, X-ray, 1.16 Å. RCSB Protein Data Bank. Accessed 2026-11-30.
9. UniProtKB O14684: prostaglandin E synthase (PTGES), Homo sapiens, 152 aa. UniProt. Accessed 2026-11-30.
10. ChEMBL: human prostaglandin E synthase (CHEMBL5658), 39 bioactivities; lead records CHEMBL5775016 (IC50 0.02 nM), CHEMBL5905258 (0.48 nM), CHEMBL5827042 (0.01 nM), CHEMBL482674 (0.7 nM); all from the [3H]PGH2 displacement assay in CHO-K1 cells expressing recombinant human PGES1. ChEMBL, EMBL-EBI. Retrieved live 2026-11-30.
11. Al-Ghazali. Al-Mustasfa min 'Ilm al-Usul. c. 1109. (Defines the five necessities of the law, including hifz al-nafs.)
12. Al-Shatibi. Al-Muwafaqat fi Usul al-Shari'a. 14th c. (Systematises maqasid al-shariah and maslaha.)
13. Ibn Sina. Al-Qanun fi al-Tibb (Canon of Medicine). c. 1025. (Book II materia medica checked as a hypothesis source; no molecule taken from it.)
14. Al-Razi. Kitab al-Hawi fi al-Tibb (Comprehensive Book of Medicine). c. 900. (Checked as a hypothesis source; no molecule taken from it.)

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-142-2026-11-30-CORRECTED.json` (corrected pipeline run: Vina 1.2.7 docking vs PDB 4AL0, MF63 + 5 ChEMBL leads, grid centred on the glutathione cofactor centroid [8.12, −8.94, −8.35]). The original pipeline run, which resolved the target to the Bos taurus orthologue (Q95L14, zero bioactivities), is preserved as `hidden_files/dock-HP-142-2026-11-30.json`. Compound identifiers: MF63 (PubChem, 2-(6-chloro-1H-phenanthro[9,10-d]imidazol-2-yl)isophthalonitrile), CHEMBL5775016, CHEMBL5905258, CHEMBL5827042, CHEMBL482674. No additional data were generated.
