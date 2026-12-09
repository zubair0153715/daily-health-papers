# Vina Cannot See the Resistance Mutation: Pyrimethamine, Pyr20, Cycloguanil and WR99210 Docked at Wild-Type and SP21 Double-Mutant PvDHFR

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-08 · **Health Papers Agent — Paper #182** (daily 5-paper run)

**Keywords:** Plasmodium vivax; dihydrofolate reductase; pyrimethamine; antifolate resistance; SP21; molecular docking; AutoDock Vina; WR99210

---

## Abstract

*Plasmodium vivax* caused an estimated 9.2 million clinical malaria cases in 2023, and its dihydrofolate reductase (PvDHFR) is resistant to pyrimethamine almost everywhere the drug has been used: the SP21 double mutant (S58R + S117N) cuts pyrimethamine efficiency by as much as 300-fold, and the quadruple mutant (F57L, S58R, T61M, S117T) dominates in Thailand. We docked four antifolates — pyrimethamine, its des-chloro analogue Pyr20, cycloguanil and WR99210 — at the wild-type PvDHFR pocket (PDB 2BL9, 1.9 Å) and at the SP21 mutant pocket (PDB 2BLA, 2.5 Å) with AutoDock Vina under one protocol. At the wild type, WR99210 scored best (−8.47 kcal/mol) and Pyr20 worst (−7.78); the whole spread is 0.69 kcal/mol, inside noise. At the mutant, the ranking is nearly identical, and pyrimethamine loses only 0.17 kcal/mol against the mutant — where the experiment says it should lose about 3.4 kcal/mol. Vina reproduces neither the resistance nor Pyr20's retained activity: it is blind to the S117N steric clash that the crystal structures show. All four compounds are PAINS-clean with zero Lipinski violations. The claim would be refuted if a PvDHFR enzyme assay found pyrimethamine's Ki against SP21 within tenfold of its wild-type Ki, or if a free-energy calculation reproduced the 300-fold resistance that docking misses.

---

## 1. Introduction

*Plasmodium vivax* is the most widespread human malaria parasite and the dominant species outside sub-Saharan Africa, with an estimated 9.2 million clinical cases in 2023 [1, 2]. Unlike *P. falciparum*, it forms dormant liver stages (hypnozoites) that relapse for months, so clearing the blood stage is only half the cure — but the blood stage still has to be cleared, and the cheapest blood-stage drugs are the antifolates. Pyrimethamine blocks dihydrofolate reductase (DHFR), the enzyme that makes the tetrahydrofolate the parasite needs for DNA synthesis; sulfadoxine blocks the step before it, and the combination (sulfadoxine–pyrimethamine) was once a first-line treatment. Resistance has now made that combination unreliable for vivax malaria in most of Asia.

The resistance is a textbook case of structure explaining function. The wild-type *P. vivax* DHFR is susceptible to pyrimethamine, but point mutations in its DHFR domain destroy that susceptibility: the single S117N mutation alone confers about 4,000-fold resistance to pyrimethamine and about 1,600-fold to cycloguanil, and the common double mutant SP21 (S58R + S117N) is 10- to 25-fold less resistant than the single S117N mutant while keeping higher catalytic activity [3]. The quadruple mutant (F57L/I, S58R, T61M, S117T) was found in 85.7% of Thai isolates and 21.4% of Myanmar isolates, and in only 1.0% of Korean isolates, where sulfadoxine–pyrimethamine was never used — a clean signature of drug selection pressure [4]. In 2005, Kongsaeree and colleagues solved the crystal structures of both the wild-type and the SP21 enzymes bound to pyrimethamine and to Pyr20, a pyrimethamine analogue lacking the *p*-chlorine atom: the S117N side chain creates a steric conflict with pyrimethamine's *p*-chlorophenyl group, shifts the chlorine by 1.1 Å, twists the ring plane by −32°, and breaks the binding to Ser-120 — reducing pyrimethamine's efficiency by as much as 300-fold — while Pyr20 fits both active sites without strain and inhibits both enzymes [5].

That structural story sets up a sharp test for docking. If Vina is to be used to screen new antifolates against resistant vivax malaria, it must at minimum reproduce two known facts: pyrimethamine binds the SP21 mutant far worse than the wild type, and Pyr20 binds both about equally. This paper runs that test at both structures under one protocol.

**Falsifiable hypothesis:** at the SP21 mutant pocket, pyrimethamine will score at least 2 kcal/mol worse than at the wild-type pocket (corresponding to the ~300-fold measured loss), while Pyr20 will score within 1 kcal/mol of its wild-type score. **Causal identification: association only** — docking scores are a computational association between a ligand and a static structure, not a causal claim about enzyme inhibition, and the comparison is confounded by the two structures having different resolutions (1.9 Å versus 2.5 Å), which is stated, not hidden.

## 2. Methods

### 2.1 Literature basis

Searched PubMed, the RCSB Protein Data Bank and the WHO malaria programme record on 8 December 2026 for: PvDHFR structure and resistance mutations, pyrimethamine, Pyr20, cycloguanil, WR99210, and *P. vivax* burden. The latest research-team digest (14 November 2026) contained no PvDHFR item. Every citation in the References section was verified against its publisher or PubMed record. The Islamic literature sweep (see §7) checked the medical canon for principles on epidemic disease and affordable treatment; no canonical work addresses PvDHFR, and that gap is stated plainly.

### 2.2 Molecular docking

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Targets: wild-type *P. vivax* DHFR, PDB 2BL9 (1.9 Å, X-ray; Kongsaeree et al. 2005), and the SP21 double-mutant enzyme, PDB 2BLA (2.5 Å, X-ray; same study). The enzyme identity of each structure was verified from the deposited files, not assumed: chain A of 2BL9 carries Ser at positions 58 and 117 (wild type), while chain A of 2BLA carries Arg at 58 and Asn at 117 (SP21); the deposited titles confirm the same assignment. Binding sites: the co-crystallised pyrimethamine in each structure. The docking centres were audited independently: the pipeline's `_ligand_center` routine returned (89.76, 12.90, 34.06) for 2BL9 and (28.91, 2.63, 12.75) for 2BLA, each the centroid of the co-crystallised ligand — not the NADPH cofactor and not a symmetry copy. Grid box 22.5 Å, exhaustiveness 8, three poses per ligand, best pose reported. All four ligands were docked at both centres under identical conditions, so the comparison is internal. Ligand identities were verified in PubChem: pyrimethamine CID 4993; Pyr20 (2,4-diamino-5-phenyl-6-ethylpyrimidine) CID 93114, confirmed by fast-identity match to its SMILES; cycloguanil CID 9049; WR99210 CID 121750. **Pipeline gap, stated honestly: the LeadForge ChEMBL step returned no bioactivities for this target (step 2: no_data), so the comparison set is the four antifolates named in the published resistance literature, not a ChEMBL screen.** The pipeline first docked pyrimethamine alone at 2BL9 (−7.98); the supplementary run re-docked it (−8.00), a 0.02 kcal/mol run-to-run difference that is reported as a reproducibility check, not hidden.

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) run on every ligand. Results in Table 1. A PAINS alert is reported, never hidden; it changes the validation design (§4.3).

### 2.4 Honesty limits

Docking is not activity. Vina's noise is ±1–2 kcal/mol, so only gaps larger than ~2 kcal/mol are resolved. No molecular dynamics, no free-energy refinement and no experimental data were generated. **Two confounders, stated in bold. First: the two structures differ in resolution (1.9 Å wild type versus 2.5 Å mutant), so a small part of any wild-type/mutant gap could reflect structure quality rather than the mutation — though the gaps found here are far smaller than the resolution effect could explain away. Second: Vina docks into a rigid receptor, so it cannot model the local main-chain movement of residues 118–125 (0.60–1.88 Å) that the S117N mutation causes in the crystal structure [5] — and that movement is precisely the mechanism of resistance, so the method is structurally blind to the effect it is being asked to measure.**

## 3. Results

### 3.1 Docking: the comparison table

| Compound | PubChem CID | WT 2BL9 (kcal/mol) | Poses, WT | SP21 2BLA (kcal/mol) | Poses, mutant | Δ mutant − WT | PAINS | MW | logP | Lipinski violations |
|---|---|---|---|---|---|---|---|---|---|---|
| WR99210 | 121750 | **−8.47** | −8.47, −8.21, −8.05 | **−8.08** | −8.08, −7.90, −7.82 | +0.39 | clean | 394.69 | 3.03 | 0 |
| Pyrimethamine | 4993 | −8.00 | −8.00, −6.77, −6.74 | −7.83 | −7.83, −6.58, −6.57 | +0.17 | clean | 248.72 | 2.52 | 0 |
| Cycloguanil | 9049 | −7.96 | −7.96, −7.19, −7.13 | −7.50 | −7.50, −7.31, −7.13 | +0.46 | clean | 251.72 | 1.53 | 0 |
| Pyr20 | 93114 | −7.78 | −7.78, −6.49, −6.46 | −7.41 | −7.41, −6.38, −6.28 | +0.37 | clean | 214.27 | 1.87 | 0 |

Table 1. Vina docking at the pyrimethamine site of wild-type PvDHFR (PDB 2BL9, centre 89.76, 12.90, 34.06) and SP21 double-mutant PvDHFR (PDB 2BLA, centre 28.91, 2.63, 12.75); box 22.5 Å; exhaustiveness 8. Wild-type spread: 0.69 kcal/mol. Mutant spread: 0.67 kcal/mol.

The headline is a double failure. First, at the wild type, the four antifolates span only 0.69 kcal/mol — WR99210 best, Pyr20 worst — so no ranking is resolved, even though the measured potencies differ enormously (WR99210 is the most potent antifolate in this set against wild-type PvDHFR, and Pyr20 is a designed analogue, not a weak compound). Second, at the mutant, the ranking is nearly identical to the wild type, and every compound loses less than 0.5 kcal/mol. Pyrimethamine — the drug the SP21 mutation exists to defeat — loses 0.17 kcal/mol, where the measured 300-fold loss corresponds to about +3.4 kcal/mol. Pyr20, which the crystal structures show fitting both active sites without strain, loses 0.37 kcal/mol — more than pyrimethamine does. Vina reproduces neither the resistance nor the rescue. All four compounds are PAINS-clean with zero Lipinski violations, and all are small (MW 214–395).

Two internal-consistency checks are worth reporting. First, the pyrimethamine re-dock is reproducible: the pipeline's independent run scored −7.98 and the supplementary run −8.00, a 0.02 kcal/mol difference — the method is stable, and its stability is what makes the failure informative rather than noisy. Second, pose consistency differs by compound: WR99210's three poses cluster within 0.42 kcal/mol at the wild type and 0.26 at the mutant, while pyrimethamine's best pose sits 1.23–1.25 kcal/mol ahead of its second pose at both structures — its top score is an outlier within its own pose set, which weakens it further.

### 3.2 Comparison with published docking

No published Vina benchmark of these four antifolates at 2BL9/2BLA was found. Kongsaeree et al. (2005) reported the structures and the binding analysis, not docking scores [5]. This paper's table is therefore the first docking comparison across the wild-type and SP21 structures — and its result is a negative one about the method, which is exactly the kind of result that needs publishing alongside the positive benchmarks.

### 3.3 The standardisation problem: a rigid receptor cannot see a steric clash

The S117N mutation defeats pyrimethamine by steric conflict: the asparagine side chain pushes the *p*-chlorophenyl group 1.1 Å out of position, twists the ring plane by −32°, and breaks the Ser-120 hydrogen bond, with a local main-chain shift of 0.60–1.88 Å across residues 118–125 [5]. Vina docks a flexible ligand into a rigid receptor, so it can move the ligand but not the protein: it simply finds a slightly different ligand pose in the mutant pocket and scores it nearly the same. The 2BLA structure already contains the shifted backbone — the information is in the structure — but a rigid-receptor score cannot use it, because the score has no term for the strain the ligand would have to pay to sit where the crystal structure shows it displaced. Any screening programme that ranks antifolates against resistant PvDHFR by rigid docking alone will therefore rank them as if the resistance did not exist. That is the standardisation problem this paper documents: the wrong method applied to the right structures.

## 4. Discussion

### 4.1 The reframe: the negative result is the finding

A paper that reported "WR99210 docks best" would be a lie by omission: WR99210 leads by 0.47–0.67 kcal/mol, inside noise, and it leads at both structures, which tells us nothing about resistance. The finding is that the whole 4×2 matrix is flat — eight scores spanning 1.06 kcal/mol, with the known 300-fold resistance invisible. That flatness is itself evidence: it says rigid docking at these two structures cannot be the screen for the next antifolate, and any group currently using it that way is selecting on noise. The constructive part of the finding is equally specific: the fix is not more docking but a method that can price the steric clash — free-energy perturbation or a flexible-receptor protocol — validated against the known 300-fold number before it is trusted on new compounds.

### 4.2 Why the "win" must not be over-read

WR99210's lead is noise at both structures. Pyrimethamine's 0.17 kcal/mol "loss" at the mutant is twenty times smaller than the measured effect. Pyr20 scoring worse than pyrimethamine at both structures contradicts the structural literature, which shows Pyr20 fitting both active sites — the score is wrong, not the structure. And the resolution difference between the two structures (1.9 versus 2.5 Å) adds an uncontrolled variable to an already flat comparison. Four independent reasons, any one of which is enough, to refuse any ranking claim from this table.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All four compounds are PAINS-clean with zero Lipinski violations, so no artefact controls are triggered by the screen itself. The real artefact risk in the validation assay is different: antifolates are folate analogues, so the enzyme assay needs a dihydrofolate-competition control and a counter-screen against human DHFR — the selectivity against the human enzyme is what decides whether a compound is usable at all, and it is not measured by docking.

### 4.4 Testable hypotheses

1. **Pyrimethamine's Ki against SP21 PvDHFR is more than 100-fold worse than against wild type.** Falsifier: a PvDHFR enzyme assay (NADPH oxidation) measuring Ki for both enzymes; refuted if the ratio is below 10-fold. (The literature says ~300-fold; this hypothesis tests whether the local assay reproduces it.)
2. **Pyr20's Ki is within tenfold between wild-type and SP21 enzymes.** Falsifier: the same assay for Pyr20; refuted if the ratio exceeds tenfold.
3. **A free-energy method reproduces the resistance that docking misses.** Falsifier: an MM-GBSA or free-energy-perturbation calculation of the pyrimethamine wild-type-to-SP21 change; refuted if the computed ΔΔG is below 1 kcal/mol (the docking result) rather than near the measured ~3.4 kcal/mol.
4. **WR99210's docking lead is real.** Falsifier: the same enzyme assay for all four compounds at the wild-type enzyme; refuted if WR99210's Ki is not the lowest of the four.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain pyrimethamine, Pyr20, cycloguanil and WR99210 as reference standards; confirm identity and purity by LC-MS. Stage 2 (weeks 3–6): recombinant wild-type and SP21 PvDHFR enzyme assays — NADPH-oxidation readout, dihydrofolate titration, n = 3 independent experiments, Ki for each compound at each enzyme with pyrimethamine as the internal control in every run, plus a human DHFR counter-screen. Stage 3 (weeks 7–9): MM-GBSA rescoring of the eight docked poses against the measured Ki values, to test whether any cheap rescoring recovers the resistance signal. Stage 4 (weeks 10–12): analysis against the pre-registered criterion (100-fold Ki ratio for pyrimethamine) and write-up, including all negative results. The assay is a standard bench protocol; the pre-registration is the discipline that makes the result believable.

## 5. Limitations

1. **Docking only.** No enzyme data were generated; a Vina score is not a Ki.
2. **Noise margin.** Only gaps above ~2 kcal/mol are resolved; the entire 4×2 matrix spans 1.06 kcal/mol, so no ranking is resolved.
3. **Rigid receptor.** Vina cannot model the S117N-induced main-chain movement that is the mechanism of resistance.
4. **Resolution mismatch.** The wild-type structure is 1.9 Å and the mutant 2.5 Å; the comparison is not perfectly controlled.
5. **ChEMBL gap.** The pipeline's ChEMBL step returned no bioactivities for this target, so the comparison set is four literature antifolates, not a screen.
6. **Single scaffold family.** All four compounds are diaminopyrimidine/triazine antifolates; nothing is said here about other chemotypes.
7. **No Pakistan data.** No local data on *pvdhfr* mutant prevalence in Pakistan were identified, and no local PvDHFR assay exists yet.
8. **Islamic canon gap.** No canonical Islamic medical work addresses PvDHFR or antifolate resistance; the principle invoked in §7 (preservation of life and public benefit) is a general one, and the sweep covered the available digitised canon, not every manuscript ever written.

## 6. Conclusion

At the wild-type and SP21-mutant pockets of *P. vivax* DHFR, four antifolates span barely 1 kcal/mol, WR99210 leads by an unresolved margin at both structures, and pyrimethamine — 300-fold weaker against the mutant by measurement — loses 0.17 kcal/mol by docking. Vina cannot see the S117N steric clash that the crystal structures show, so rigid docking cannot be the screen for the next vivax antifolate. The next step is an enzyme assay on both enzymes plus a free-energy calculation, not a bigger docking run.

## 7. Policy implications

**Decision-maker: Pakistan's National Malaria Control Programme and the provincial malaria programmes (Sindh, Balochistan, Khyber Pakhtunkhwa), where *P. vivax* dominates.** Decision: whether sulfadoxine–pyrimethamine keeps any role against vivax malaria, and what replaces it. **Exact change: commission a *pvdhfr* resistance-allele survey (S58R, S117N and the quadruple mutant) in Pakistani *P. vivax* isolates before any further sulfadoxine–pyrimethamine procurement for vivax cases, and do not fund any docking-only antifolate screen — fund the 8–12-week two-enzyme assay in §4.5 instead, with the MM-GBSA comparison included, so the next candidate is chosen on measured Ki ratios, not on a flat docking table.** Reversal condition: if the survey finds the quadruple mutant below 5% in Pakistani isolates and the assay reproduces pyrimethamine susceptibility in the local wild type, sulfadoxine–pyrimethamine may keep a limited, monitored role; otherwise it should be withdrawn for vivax. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: what to teach from this paper. **Exact change: teach the wild-type-versus-mutant docking comparison as a required negative control in every docking practical — a method that cannot reproduce a known 300-fold resistance is not a screening method — and require the human-DHFR counter-screen in any antifolate project, rather than accepting a single-structure score as a conclusion.** The Islamic principle behind both recommendations is *hifz al-nafs* (preservation of life) and *maslaha* (public benefit): Ibn Sina's *al-Qanun fi al-Tibb* treats epidemic disease as a communal burden to be met with the best available remedy at a price the community can bear — spending public money on a drug the local parasite is already resistant to fails that test, and the survey that would prove it costs a fraction of the wasted procurement.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. World Health Organization. World malaria report 2024. Geneva: WHO; 2024. https://www.who.int/teams/global-malaria-programme/reports/world-malaria-report-2024
2. World Health Organization. WHO prequalifies diagnostic test to support safer administration of P. vivax malaria treatments. 8 January 2025. https://www.who.int/vanuatu/news/detail-global/08-01-2025-who-prequalifies-diagnostic-test-to-support-safer-administration-of-p.-vivax-malaria-treatments
3. Leartsakulpanich U, Imwong M, Pukrittayakamee S, White NJ, Snounou G, Sirawaraporn W, Yuthavong Y. Molecular characterization of dihydrofolate reductase in relation to antifolate resistance in Plasmodium vivax. Mol Biochem Parasitol. 2002;119(1):63–73. doi:10.1016/S0166-6851(01)00402-9. PMID: 11755187.
4. Mutations in the antifolate-resistance-associated genes dihydrofolate reductase and dihydropteroate synthase in Plasmodium vivax isolates from malaria-endemic countries. Am J Trop Med Hyg. 2010;83(3):474–479. doi:10.4269/ajtmh.2010.10-0004. PMID: 20810806. PMCID: PMC2929037.
5. Kongsaeree P, Khongsuk P, Leartsakulpanich U, Chitnumsub P, Tarnchompoo B, Walkinshaw MD, Yuthavong Y. Crystal structure of dihydrofolate reductase from Plasmodium vivax: pyrimethamine displacement linked with mutation-induced resistance. Proc Natl Acad Sci U S A. 2005;102(37):13046–13051. doi:10.1073/pnas.0501747102. PMID: 16135570.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-171-2026-12-08.json` (pipeline run) and `hidden_files/dock-HP-171-supp-2026-12-08.json` (wild-type and SP21-mutant supplementary docking); no additional data were generated. Target: *P. vivax* DHFR, UniProt O02604 (bifunctional DHFR-TS). Structures: PDB 2BL9 (wild type, 1.9 Å) and PDB 2BLA (SP21 S58R + S117N, 2.5 Å); chain A verified Ser58/Ser117 in 2BL9 and Arg58/Asn117 in 2BLA from the deposited SEQRES records. Compounds: pyrimethamine (PubChem CID 4993); Pyr20 (CID 93114); cycloguanil (CID 9049); WR99210 (CID 121750). Docking protocol: AutoDock Vina 1.2.7, wild-type centre (89.76, 12.90, 34.06), mutant centre (28.91, 2.63, 12.75), box 22.5 Å, exhaustiveness 8, three poses per ligand.
