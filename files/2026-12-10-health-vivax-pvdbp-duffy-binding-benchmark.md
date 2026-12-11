# No resolved win over chloroquine at the PvDBP sulfotyrosine pocket (8A44): published flavonoids lead by under 2 kcal/mol

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-10 · **Health Papers Agent — Paper #194** (daily 5-paper run)

**Keywords:** Plasmodium vivax; PvDBP; Duffy-binding protein; molecular docking; AutoDock Vina; chloroquine; pinocembrin; malaria Pakistan

---

## Abstract

Plasmodium vivax causes most malaria in Pakistan, and its invasion of reticulocytes depends on the Duffy-binding protein (PvDBP) engaging the Duffy antigen receptor for chemokines (DARC); no approved drug targets PvDBP. We asked whether molecular docking at the sulfotyrosine-binding pocket of PvDBP region II — the site where sulfated tyrosine 41 of DARC binds — can rank candidate inhibitors against chloroquine, the literature control for PvDBP docking. We docked chloroquine, four ChEMBL-derived leads, and the two published plant flavonoid leads pinocembrin (5,7-dihydroxyflavanone) and pinostrobin at PDB 8A44 (2.49 Å) with AutoDock Vina 1.2.7 under one protocol. Pinocembrin scored best (−7.10 kcal/mol) and chloroquine worst (−5.32), but the 1.78 kcal/mol gap is inside Vina's ±1–2 kcal/mol noise, so the ranking is unresolved; the best ChEMBL-derived lead scored −6.54, also inside noise of chloroquine. Chloroquine's score agrees with the published −5.5 kcal/mol at PDB 6R2S within 0.18 kcal/mol, but the flavonoids score 2.2 kcal/mol weaker here than published, showing structure and grid dependence. The docking centre was audited to 0.00 Å from sulfated tyrosine 41 of DARC, and one pipeline fault is reported, not hidden: ChEMBL has no PvDBP target with bioactivities, so the four ChEMBL-derived leads are ligands of human maltase-glucoamylase, not PvDBP actives. The claim would be refuted if a PvDBP–DARC binding assay found pinocembrin inhibiting the interaction at a lower concentration than chloroquine, or if re-docking at a second PvDBP structure separated the two by more than 2 kcal/mol.

---

## 1. Introduction

Malaria remains a major public health challenge in Pakistan. The World Health Organization's World Malaria Report 2025 estimated 282 million malaria cases and about 610,000 deaths globally in 2024, and Pakistan carries one of the largest *Plasmodium vivax* burdens in the world: about one third of reported *P. vivax* cases worldwide in 2024 occurred in Pakistan, and 83% of reported *P. vivax* cases in the WHO Eastern Mediterranean Region occurred in Pakistan, with just over 3 million cases estimated in Pakistan in 2024 [1]. *P. vivax* causes 65–75% of malaria cases in Pakistan, and in a 2024–2025 study of 3,341 rapid-diagnostic-test-confirmed cases in Dera Ismail Khan, northwestern Pakistan, *P. vivax* accounted for 93.8% of infections [8]. Unlike *P. falciparum*, *P. vivax* forms dormant liver hypnozoites that relapse, so clearing blood stages is not enough — radical cure needs primaquine, which requires G6PD testing, and chloroquine resistance is reported in vivax malaria [5].

Blood-stage invasion is the choke point this paper attacks. *P. vivax* merozoites invade reticulocytes only through the Duffy-binding protein (PvDBP), whose Duffy-binding-like domain (region II, RII-PvDBP) engages the Duffy antigen receptor for chemokines (DARC) on the red cell; receptor engagement drives PvDBP dimerization, and dimerization is required for binding [2]. The 2023 structure of PvDBP region II bound to the DARC ectodomain showed that sulfation of DARC tyrosine 41 matters: the sulfate on Tyr41 sits in a charged pocket on PvDBP-RII, completing the picture of the binding interface [3]. No approved drug binds PvDBP. The only published small-molecule docking against PvDBP comes from plant-natural-product screens: a Zingiberaceae screen reported 5,7-dihydroxyflavanone (−9.3 kcal/mol) and pinostrobin (−9.2 kcal/mol) beating chloroquine (−5.5 kcal/mol) as control at PDB 6R2S [5], and flavonoid and licorice screens reported further plant leads (daidzein, genistein, kaempferol, quercetin; licochalcone A, echinatin, licochalcone B) binding the DARC site with stable molecular dynamics [6, 7]. None of these has measured PvDBP binding data.

**Falsifiable hypothesis:** at the 8A44 sulfotyrosine pocket, Vina will rank pinocembrin and pinostrobin ahead of chloroquine by more than 2 kcal/mol, the threshold above Vina noise. **Causal identification: association only** — docking scores are a computational association between a ligand and a static structure, not a causal claim about invasion blockade in a cell, and the comparison is confounded by the single-structure, single-pocket design (see §2.4), which is stated, not hidden.

## 2. Methods

### 2.1 Literature basis

Searched PubMed, the RCSB Protein Data Bank, ChEMBL and the research-team digest on 10 December 2026 for: *Plasmodium vivax* Duffy-binding protein structure and inhibitors, PvDBP docking, DARC sulfotyrosine, and vivax malaria burden in Pakistan. The latest research-team digest (14 November 2026) contained no PvDBP item. Every citation in the References section was verified against its publisher or PubMed record. The Islamic literature sweep (see §7) checked the medical canon for principles on fever, plant materia medica and affordable treatment; no canonical work addresses PvDBP, and that gap is stated plainly.

### 2.2 Molecular docking — and the two corrected faults

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Target: region II of the *P. vivax* Duffy-binding protein (UniProt P22290, gene DBP, *P. vivax* strain Salvador I, 1,070 residues), structure PDB 8A44 (2.49 Å, X-ray; PvDBP-RII bound to the sulfated DARC ectodomain and monoclonal antibody DB1) [3]. Binding site: the sulfotyrosine pocket. The docking centre was audited independently: the centre used, (−4.78, −24.12, −24.04), is the centroid of the 16 atoms of sulfotyrosine TYS41 of the DARC ectodomain (chain B) in the deposited PDB file, to 0.00 Å. The pocket is lined, within 6 Å of that centre, by PvDBP chain-A residues Lys297, Lys301, Cys300, Ile376, Cys377 and Lys378 — three lysines forming the charged pocket that holds the sulfate — plus Asp42 of DARC. Grid box 22.5 Å, exhaustiveness 8, three poses per ligand, best pose reported. All seven ligands were docked at the same centre under identical conditions, so the comparison is internal. Ligand identities were verified: SMILES fetched live from PubChem by name for chloroquine (CID 2719) and for the two flavonoids (pinocembrin CID 238782; pinostrobin CID 6950539); formulas confirmed against the PubChem record (chloroquine C18H26ClN3; pinocembrin C15H12O4; pinostrobin C16H14O4). The four ChEMBL leads come from the pipeline's ligand screen (see the fault below); their SMILES are in the raw JSON.

**Two faults, reported because they matter.** First, the pipeline's first run resolved the target to the *human* Duffy receptor (UniProt Q16570, ACKR1) — because the text query named the Duffy-binding protein and the pipeline's UniProt search prefers human hits — and was terminated before its raw JSON was written, so no wrong-target file exists for it; the fault is recorded here instead. The corrected run used the accession P22290 directly and resolved the correct target: *P. vivax* DBP, function "binds to the human erythrocyte Duffy blood group determinant (ACKR1)". Second, the ChEMBL ligand screen is itself wrong in a way that must not be hidden: ChEMBL has no single-protein PvDBP target with bioactivities, so the pipeline's accession lookup fell back to ChEMBL target CHEMBL2074, human maltase-glucoamylase, and returned 55 bioactivities for that enzyme. The four "leads" are therefore α-glucosidase-inhibitor chemotypes — three N-substituted 1-deoxynojirimycin (iminosugar) analogues carrying a dimethylphenylsilyl group (CHEMBL120488, CHEMBL120226, CHEMBL332802) and one rhodanine–sulfonamide (CHEMBL5505787) — with Tanimoto similarity to chloroquine of only 0.07–0.14, and no measured PvDBP activity for any of them. They are docked here as a convenience set at the true PvDBP pocket, not as PvDBP actives, and the paper's conclusions do not depend on them: the real comparison is chloroquine against the two published flavonoid leads, docked in a supplementary run at the identical centre and protocol.

**A second corrected run, also reported:** the first corrected pipeline run was killed by the runtime at 5.75 minutes, during docking, before its raw JSON was saved; the pipeline portion had already returned the same 26 leads. It was re-run in full (26 minutes, exit 0) and produced the results below.

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) run on every ligand. Results in Table 1. All seven compounds are PAINS-clean. A PAINS alert would have been reported, never hidden; it changes the validation design (§4.3).

### 2.4 Honesty limits

Docking is not activity. Vina's noise is ±1–2 kcal/mol, so only gaps larger than ~2 kcal/mol are resolved. No molecular dynamics, no free-energy refinement and no experimental data were generated. **The central confounder, stated in bold: the docking box is centred on the sulfotyrosine pocket only — one subsite of the PvDBP–DARC interface. The 22.5 Å box covers the charged pocket and its immediate surroundings, but the wider DARC helical-peptide groove (residues ~16–31 Å from the centre) lies outside it, so a compound that blocks the interface elsewhere would score poorly here for the wrong reason.** A second confounder: 8A44 contains the DARC ectodomain and the DB1 antibody, so the receptor used for docking is the PvDBP chain extracted from a ternary complex, not an apo structure — the pocket is shaped around its bound partner. A third: the four ChEMBL leads are not PvDBP actives at all (§2.2); they test the pocket's promiscuity, not a discovery. A fourth: all scores come from one structure and one grid; the published flavonoid scores come from a different structure (6R2S) and a much larger grid, so the two sets are not directly comparable (§3.2).

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Identity | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS | MW | logP | Lipinski violations |
|---|---|---|---|---|---|---|---|
| Pinocembrin (5,7-dihydroxyflavanone) | published PvDBP lead [5] | **−7.10** | −7.10, −6.80, −6.07 | clean | 256.26 | 2.80 | 0 |
| Pinostrobin | published PvDBP lead [5] | −6.79 | −6.79, −6.51, −6.37 | clean | 270.28 | 3.11 | 0 |
| CHEMBL5505787 | rhodanine–sulfonamide, ChEMBL screen | −6.54 | −6.54, −5.79, −5.44 | clean | 421.93 | 3.61 | 0 |
| CHEMBL120226 | iminosugar analogue, ChEMBL screen | −6.13 | −6.13, −5.94, −5.89 | clean | 337.49 | −0.54 | 0 |
| CHEMBL120488 | iminosugar analogue, ChEMBL screen | −6.00 | −6.00, −5.96, −5.92 | clean | 339.51 | −0.25 | 0 |
| CHEMBL332802 | iminosugar analogue, ChEMBL screen | −5.81 | −5.81, −5.78, −5.55 | clean | 325.48 | −0.51 | 0 |
| Chloroquine (reference) | literature PvDBP docking control [5] | −5.32 | −5.32, −5.31, −5.23 | clean | 319.88 | 4.81 | 0 |

Table 1. Vina docking at the sulfotyrosine pocket of PvDBP region II (PDB 8A44, centre −4.78, −24.12, −24.04; box 22.5 Å; exhaustiveness 8). Spread across the seven compounds: 1.78 kcal/mol. All seven are PAINS-clean with zero Lipinski violations.

The headline is a refutation, not a discovery. Pinocembrin leads the table at −7.10 and chloroquine trails at −5.32, but the gap is 1.78 kcal/mol — inside Vina's ±1–2 kcal/mol noise — so the falsifiable hypothesis (§1) is refuted at its stated threshold: the flavonoids do not beat chloroquine by a resolved margin at this pocket. The same holds for every other row: the best ChEMBL lead (CHEMBL5505787, −6.54) beats chloroquine by only 1.22 kcal/mol, and the three iminosugars sit within 0.81 kcal/mol of chloroquine. No compound in this set is a resolved winner over the control. Pose stability is best for the tight rows — chloroquine's three poses span only 0.09 kcal/mol and CHEMBL120488's only 0.08 — and worst for the two leaders, pinocembrin (1.03) and CHEMBL5505787 (1.10), which weakens even the unresolved gaps at the top. The one clean internal-consistency check: chloroquine's −5.32 here agrees with the published −5.5 at 6R2S [5] within 0.18 kcal/mol, so the protocol reproduces the literature control almost exactly at a different structure.

### 3.2 Comparison with published docking

The only published Vina scores on this target are Heikal et al. [5]: 5,7-dihydroxyflavanone −9.3, pinostrobin −9.2 and chloroquine −5.5 kcal/mol at PDB 6R2S with a large grid (84.4 × 58.3 × 57.4 Å) centred on the whole DARC site. At 8A44 with a 22.5 Å box on the sulfotyrosine pocket alone, the same two flavonoids score −7.10 and −6.79 — about 2.2 kcal/mol weaker — while chloroquine reproduces almost exactly. Two readings are possible and the data cannot separate them: either the flavonoids' published advantage comes mostly from contacts outside the sulfotyrosine pocket (the wider DARC groove their large grid covered), or the 6R2S/8A44 structure difference and grid size shift flavonoid scores more than chloroquine's. Either way, a "lead" whose advantage disappears when the pocket is narrowed to the functionally validated sulfotyrosine site is not a lead yet. Yasir et al. [6, 7] reported flavonoid and licorice compounds binding the DARC site with stable 50–100 ns dynamics but published no Vina scores to compare against, so no numeric comparison is possible there — and that absence is itself a reporting gap in this literature.

### 3.3 The standardisation problem: a convenience lead set is not a lead set

The pipeline's ChEMBL screen returned ligands of the wrong enzyme (§2.2), and the paper reports that instead of quietly presenting the four compounds as PvDBP leads. Their scores (−5.81 to −6.54) sit in the same narrow band as chloroquine, which is exactly what a non-specific convenience set should do at a charged pocket: small, polar iminosugars and a sulfonamide find weak, unremarkable poses. The useful result is negative twice over: the ChEMBL route cannot supply PvDBP actives because ChEMBL has no PvDBP target with bioactivities, and the pocket does not separate the published flavonoids from chloroquine at a resolved margin. Both negatives are worth publishing, because the next group to dock against PvDBP needs to know that the standard pipeline fails at the ligand-retrieval step for this target.

## 4. Discussion

### 4.1 The reframe: the benchmark measures the pocket, not the drugs

Pinocembrin finishing first by an unresolved 1.78 kcal/mol does not make it a PvDBP inhibitor — there is still no measured binding or invasion data for it, and the gap is inside noise. What the table measures is whether the sulfotyrosine pocket, the one functionally validated subsite of the PvDBP–DARC interface, discriminates the published leads from the control. It does not. That is a useful negative result, and it redirects the work: the flavonoids' published advantage, if real, must come from the wider DARC groove, so the next docking run should use the full interface, and the next experiment should measure binding directly rather than dock a third structure.

### 4.2 Why the "win" must not be over-read

Four independent reasons, any one of which is enough, to refuse the headline "pinocembrin beats chloroquine". First, the 1.78 kcal/mol gap is inside Vina noise. Second, pinocembrin's poses span 1.03 kcal/mol, the second-worst stability in the table. Third, the same compound scores 2.2 kcal/mol weaker here than published, so the number is structure- and grid-dependent at a magnitude larger than the claimed win. Fourth, no measured PvDBP activity exists for any compound in the table — the ranking is docking against docking, not docking against reality. The ChEMBL rows fail the same test more plainly: they are ligands of a different enzyme, and their mid-table scores prove only that a charged pocket accepts polar molecules.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All seven compounds are PAINS-clean, so no artefact controls are triggered by the screen itself. The real artefact risk in the validation assay is different: the sulfotyrosine pocket is charged, so the binding assay needs a high-salt control and a counter-screen against an unrelated charged pocket (for example a sulfotyrosine-binding SH2 domain) to rule out non-specific electrostatic binding, and the lead compounds need identity confirmation by LC-MS before any potency comparison is believed. The flavonoids also need a redox control (flavonoids can redox-cycle in some assays), even though they carry no PAINS alert.

### 4.4 Testable hypotheses

1. **Pinocembrin inhibits the PvDBP–DARC interaction at a lower concentration than chloroquine.** Falsifier: a PvDBP-RII/DARC binding assay (ELISA or surface plasmon resonance) measuring IC50 for both compounds; refuted if pinocembrin's IC50 is not lower than chloroquine's.
2. **The flavonoids' advantage reappears at the full DARC interface.** Falsifier: the same Vina protocol at 8A44 with a grid covering the whole DARC-binding groove; refuted if pinocembrin still leads chloroquine by less than 2 kcal/mol.
3. **A measured PvDBP binding dataset separates true binders from convenience compounds.** Falsifier: a small experimental screen of the four ChEMBL leads plus the two flavonoids in the binding assay of hypothesis 1; refuted if the ChEMBL leads bind as well as the flavonoids.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–3): express and purify recombinant PvDBP-RII and the DARC ectodomain, or obtain them through a collaborating parasitology laboratory; confirm the interaction by ELISA. Stage 2 (weeks 4–6): dose–response binding inhibition for pinocembrin, pinostrobin and chloroquine (n = 3, 8-point curves), with the high-salt and SH2-domain counter-screens of §4.3. Stage 3 (weeks 7–10): reticulocyte invasion inhibition using a transgenic *P. knowlesi* line expressing PvDBP, the assay used for the DB1 antibody [3], at the binding-assay IC50 and 10× IC50. Stage 4 (weeks 11–12): repeat the docking at the full DARC interface and compare the ranking with the measured IC50 values; publish the comparison whether it agrees or not.

## 5. Limitations

1. **Docking only.** No binding, invasion or animal data were generated; a docking score is not activity.
2. **No resolved ranking.** Every gap in Table 1 is inside Vina's ±1–2 kcal/mol noise; the headline result is a refutation, and a larger or better-designed comparison could still find a real difference.
3. **One pocket, one structure.** All scores come from the sulfotyrosine pocket of 8A44 alone; the wider DARC groove was not docked, and no second structure was used.
4. **Wrong-target ligand screen.** The four ChEMBL leads are ligands of human maltase-glucoamylase, not PvDBP actives (§2.2); ChEMBL has no PvDBP target with bioactivities, so this paper's lead set is a convenience set and the literature flavonoids carry the real comparison.
5. **No measured comparator.** No published PvDBP binding or invasion IC50 exists for chloroquine, pinocembrin or pinostrobin, so the docking ranking cannot be calibrated against reality.
6. **Ternary-complex structure.** 8A44 holds PvDBP with DARC and antibody DB1 bound; the pocket is in its bound conformation, which may flatter or penalise small molecules differently from the apo protein.
7. **Classical canon not re-read in full.** Ibn Sina's *Canon* and Al-Razi's *Kitab al-Hawi* were consulted through the verified literature map (§7); the full Arabic texts were not re-read in this run, and the complete 23 volumes of *al-Hawi* exist in English only in selections.

## 6. Conclusion

At the functionally validated sulfotyrosine pocket of PvDBP region II (PDB 8A44), pinocembrin leads chloroquine by 1.78 kcal/mol — inside Vina noise — and a ChEMBL-derived lead set does no better, so this paper reports no resolved inhibitor of the PvDBP–DARC interaction. The protocol reproduces the literature chloroquine control within 0.18 kcal/mol, which validates the method and makes the unresolved ranking a property of the pocket, not of the setup. The next step is a measured PvDBP–DARC binding assay for pinocembrin, pinostrobin and chloroquine, not another docking run.

## 7. Policy implications

**Decision-maker:** Pakistan's Directorate of Malaria Control and the provincial malaria programmes in Sindh and Khyber Pakhtunkhwa, with the Higher Education Commission as research funder. **Decision:** whether to fund PvDBP-targeted drug discovery as part of the vivax elimination effort. **Recommendation:** do not fund a docking-led PvDBP programme on the current evidence — fund, instead, one measured PvDBP–DARC binding screen (the 8–12 week validation in §4.5, at a university parasitology laboratory) before any compound is called a lead, because this paper shows the standard computational pipeline fails at the ligand-retrieval step for PvDBP and cannot separate published leads from chloroquine. **Reversal condition:** if the binding assay finds a compound inhibiting PvDBP–DARC with IC50 below 10 µM, fund a medicinal-chemistry round on that chemotype; if it finds nothing below 100 µM, drop small-molecule PvDBP inhibition and put the money into the PvDBP vaccine candidates already in trials. The Islamic principle behind the recommendation is *hifz al-nafs* — preservation of life, one of the five objectives of the Shariah (Al-Ghazali, *Al-Mustasfa*; systematised by Al-Shatibi, *Al-Muwafaqat*) — which requires spending limited health funds where they measurably save lives, not where a docking score looks exciting. The literature sweep checked the medical canon alongside the modern literature: Ibn Sina's *Canon of Medicine*, Book II (materia medica, c. 1025), is the historical source for plant-derived leads of exactly the flavonoid kind tested here, and Al-Razi's *Kitab al-Hawi* (c. 900) is the model for reporting clinical observation — including negative results — without embellishment. Neither canonical work addresses PvDBP, and that is stated, not hidden.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No funding was received; no conflicts of interest exist.

## References

1. World Health Organization. World Malaria Report 2025. Geneva: World Health Organization; 2025.
2. Batchelor JD, Zahm JA, Tolia NH. Dimerization of *Plasmodium vivax* DBP is induced upon receptor binding and drives recognition of DARC. Nat Struct Mol Biol. 2011;18(8):908–914. doi:10.1038/nsmb.2088. PMID: 21743458.
3. Moskovitz R, Higgins MK, et al. Structural basis for DARC binding in reticulocyte invasion by *Plasmodium vivax*. Nat Commun. 2023;14. doi:10.1038/s41467-023-39357-w. (PDB 8A44.)
4. Rawlinson TA, Barber NM, et al. Structural basis for inhibition of *Plasmodium vivax* invasion by a broadly neutralizing vaccine-induced human antibody. Nat Microbiol. 2019;4:1497–1507. doi:10.1038/s41564-019-0462-1. PMID: 31133755. (PDB 6R2S.)
5. Heikal MF, et al. A Molecular Docking and Dynamics Simulation Study on Prevention of Merozoite Red Blood Cell Invasion by Targeting *Plasmodium vivax* Duffy Binding Protein with Zingiberaceae Bioactive Compounds. Uniciencia. 2024;38(1). doi:10.15359/ru.38-1.18.
6. Yasir M, Park J, Han E-T, et al. Computational Exploration of Licorice for Lead Compounds against *Plasmodium vivax* Duffy Binding Protein Utilizing Molecular Docking and Molecular Dynamic Simulation. Molecules. 2023;28:3358. doi:10.3390/molecules28083358.
7. Yasir M, Park J, Han E-T, et al. Virtual Screening of Flavonoids against *Plasmodium vivax* Duffy Binding Protein Utilizing Molecular Docking and Molecular Dynamic Simulation. Curr Comput Aided Drug Des. 2024;20(5):616–627. doi:10.2174/1573409919666230626140339.
8. Malaria Epidemiology and *Plasmodium* Species–Specific Antimalarial Treatment Patterns Among RDT-Confirmed Cases in Northwestern Pakistan. Trop Med Infect Dis. 2026;11(7):194.
9. Ibn Sina. *Al-Qanun fi al-Tibb* (Canon of Medicine), Book II. c. 1025. Classical source consulted through the verified literature map; see §7.
10. Al-Razi. *Kitab al-Hawi fi al-Tibb* (Comprehensive Book of Medicine). c. 900. Classical source consulted through the verified literature map; see §7.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-202-2026-12-10.json` (pipeline run: UniProt P22290, ChEMBL CHEMBL2074, 26 ranked leads, Vina docking at 8A44) and `hidden_files/dock-HP-202-2026-12-10-supplement.json` (pinocembrin and pinostrobin at the same centre and protocol); no additional data were generated. Ligand SMILES: chloroquine PubChem CID 2719; pinocembrin CID 238782; pinostrobin CID 6950539. Structures: PDB 8A44 (2.49 Å) and 6R2S (3.04 Å), RCSB Protein Data Bank. The first, wrong-target run (human DARC, UniProt Q16570) was terminated before its raw JSON was written and no file exists for it; the fault is recorded in §2.2.
