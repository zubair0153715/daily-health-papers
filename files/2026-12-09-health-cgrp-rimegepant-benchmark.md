# Ubrogepant Out-Docks Rimegepant by 3.56 kcal/mol on the CGRP Receptor (3N7R) — a Resolved Ranking That Is Still Wrong

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-09 · **Health Papers Agent — Paper #189** (daily 5-paper run)

**Keywords:** CGRP receptor; rimegepant; gepant; migraine; molecular docking; AutoDock Vina; ChEMBL; class B GPCR

---

## Abstract

Gepants — small-molecule antagonists of the calcitonin gene-related peptide (CGRP) receptor — treat migraine without vasoconstriction, and rimegepant, the only gepant approved for both acute and preventive treatment, gives complete pain relief at 2 hours in 31–33% of patients versus 15% on placebo. We asked whether docking can rank rimegepant against the other approved and clinical gepants at one pocket: at the CLR/RAMP1 ectodomain of the human CGRP receptor (PDB 3N7R, 2.90 Å), we docked rimegepant, atogepant, ubrogepant, telcagepant and olcegepant with AutoDock Vina under one protocol. Ubrogepant scored best (−12.43 kcal/mol) and rimegepant worst (−8.87) — a gap of 3.56 kcal/mol, above Vina's ±1–2 kcal/mol noise, so the ranking is resolved — but it does not track measured potency at all (Spearman rho 0.10, n = 5): the most potent measured antagonist, olcegepant (Ki 0.014 nM), docks third, and rimegepant (Ki 0.027 nM, third most potent) docks last. All five compounds are PAINS-clean. The claim would be refuted if a CGRP receptor binding assay found the docking order reproduced in measured Ki values, or if re-docking at a full-length receptor structure scored rimegepant ahead of ubrogepant by more than 2 kcal/mol.

---

## 1. Introduction

Calcitonin gene-related peptide (CGRP) is a potent vasodilator whose dysregulation is directly implicated in migraine pathogenesis, and it signals through the CGRP receptor, a heterodimer of the calcitonin receptor-like receptor (CLR, a class B GPCR) and RAMP1, a receptor activity-modifying protein [1]. The first CGRP-targeted drugs were monoclonal antibodies, but the small-molecule antagonists — gepants — offer oral dosing for both acute and preventive treatment without the vasoconstriction of triptans and without the hepatotoxicity that killed the first-generation gepants [2]. Four gepants are now approved: atogepant for prevention only, ubrogepant and zavegepant for acute treatment only, and rimegepant for both indications [2]. Across sixteen randomised controlled trials, atogepant reduced monthly migraine days by 0.7–2.4 days versus placebo, rimegepant every other day by 0.8 days, and a single 75 mg dose of rimegepant gave complete pain relief at 2 hours in 31–33% of patients versus about 15% on placebo; adverse events were mainly gastrointestinal, mild to moderate, with no hepatic or cardiovascular toxicity signal [3]. In the ADVANCE trial, atogepant 60 mg daily reduced monthly migraine days by 4.2 from a baseline of about 7.8, versus 2.5 on placebo, a placebo-adjusted difference of −1.7 days [3]. Use remains limited in many countries by high cost and restricted reimbursement [3].

The structural story is unusually old for a new drug class. Ter Haar et al. solved the crystal structure of the CLR/RAMP1 N-terminal ectodomain heterodimer in 2010, in complex with the clinical antagonists olcegepant and telcagepant, showing that both drugs block access to the peptide-binding cleft at the CLR–RAMP1 interface — the first view of how small molecules bind and modulate a class B GPCR [1]. That raises a narrow, testable question: does docking at that ectodomain structure rank rimegepant against the other gepants in a way that tracks their measured binding? If docking cannot rank five known antagonists correctly at the very pocket where antagonism was first visualised, it cannot be trusted to rank new candidates either.

**Falsifiable hypothesis:** at the 3N7R pocket, Vina will rank rimegepant and four known gepants in the same order as their measured Ki values, with gaps larger than 2 kcal/mol between compounds whose potencies differ by more than tenfold. **Causal identification: association only** — docking scores are a computational association between a ligand and a static structure, not a causal claim about receptor antagonism in a cell, and the comparison is confounded by the ectodomain-only structure (see §2.4), which is stated, not hidden.

## 2. Methods

### 2.1 Literature basis

Searched PubMed, the RCSB Protein Data Bank and ChEMBL on 9 December 2026 for: CGRP receptor structure and antagonists, rimegepant, atogepant, ubrogepant, telcagepant and olcegepant, and the gepant trial literature. The latest research-team digest (14 November 2026) contained no CGRP or migraine item. Every citation in the References section was verified against its publisher or PubMed record. The Islamic literature sweep (see §7) checked the medical canon for principles on headache and affordable treatment; no canonical work addresses the CGRP receptor, and that gap is stated plainly.

### 2.2 Molecular docking — and the corrected target

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Target: the N-terminal ectodomain heterodimer of the human CGRP receptor (CLR/RAMP1), PDB 3N7R (2.90 Å, X-ray, in complex with telcagepant) [1]. Binding site: the co-crystallised telcagepant (CCD N7R) in chain B. The docking centre was audited independently: the centre used, (29.19, 6.17, 88.20), is the centroid of the 40 atoms of chain-B N7R in the deposited PDB file, to 0.00 Å. (The asymmetric unit contains a second heterodimer copy with olcegepant, CCD 3N6, whose centroid is 23.7 Å away — the audit confirmed the telcagepant site is the centre used.) Grid box 22.5 Å, exhaustiveness 8, three poses per ligand, best pose reported. All five ligands were docked at the same centre under identical conditions, so the comparison is internal. Ligand identities were verified: SMILES fetched live from PubChem by name for all five gepants; formulas confirmed against the PubChem record (rimegepant C28H28F2N6O3; atogepant C29H23F6N5O3; ubrogepant C29H26F3N5O3; telcagepant C26H27F5N6O3; olcegepant C38H47Br2N9O5). Measured Ki values were retrieved live from ChEMBL by exact pref-name lookup (rimegepant CHEMBL2178422; atogepant CHEMBL3991065; ubrogepant CHEMBL2364638; telcagepant CHEMBL236593; olcegepant CHEMBL207197).

**The corrected run, reported because the fault matters:** the first pipeline run for this topic resolved the target to CALCA, the CGRP peptide precursor (UniProt P06881) — because the query named the receptor and the pipeline's UniProt search returned the peptide — and docking was skipped ("no_pdb_found"), since the peptide has no receptor structure. The receptor is CALCRL/RAMP1, not the peptide, and the structure is 3N7R. The corrected run replaces the pipeline's ligand screen with five named, verified gepants docked with the same Vina protocol at the audited telcagepant centre; the raw JSON of the skipped run is kept as `dock-HP-201-2026-12-09-WRONG-TARGET.json`. One lookup fault was also caught and fixed during the correction: a fuzzy ChEMBL name search returned the same wrong molecule (CHEMBL6329) for all five gepants, and the Ki values below come from the corrected exact pref-name lookup, verified compound by compound.

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) run on every ligand. Results in Table 1. A PAINS alert is reported, never hidden; it changes the validation design (§4.3).

### 2.4 Honesty limits

Docking is not activity. Vina's noise is ±1–2 kcal/mol, so only gaps larger than ~2 kcal/mol are resolved. No molecular dynamics, no free-energy refinement and no experimental data were generated. **The central confounder, stated in bold: 3N7R is the ectodomain only, at 2.90 Å — the lowest resolution of any structure used in this programme — and it contains no transmembrane domain. Gepants do bind at the ectodomain interface, so the site is the right one, but the structure is a 2010 fragment of the receptor, not the full-length receptor the drugs meet in a patient, and a 2.90 Å structure positions side chains with far more uncertainty than the 1.7–2.0 Å structures used for the kinase and enzyme targets in this series.** A second confounder: the measured Ki values come from ChEMBL records under three different target IDs, so they may come from different assay formats, and the potency order is approximate, not a single-assay ranking. A third: all five comparators are known, characterised antagonists, not new leads — this paper is a benchmark of known actives, not a discovery.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Identity | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS | MW | logP | Lipinski violations | Measured potency (ChEMBL) |
|---|---|---|---|---|---|---|---|---|
| Ubrogepant | approved, acute only | **−12.43** | −12.43, −11.34, −10.61 | clean | 549.55 | 3.53 | 1 | Ki 0.067 nM |
| Atogepant | approved, prevention only | −12.06 | −12.06, −11.47, −11.35 | clean | 603.52 | 3.95 | 1 | Ki 0.015 nM |
| Olcegepant | first-generation, not marketed | −10.81 | −10.81, −10.51, −9.98 | clean | 869.66 | 4.41 | 1 | Ki 0.014 nM |
| Telcagepant | first-generation, not marketed | −9.05 | −9.05, −8.97, −8.81 | clean | 566.53 | 3.69 | 1 | Ki 0.78 nM |
| Rimegepant (reference) | approved, acute + prevention | −8.87 | −8.87, −7.63, −7.54 | clean | 534.57 | 4.49 | 1 | Ki 0.027 nM |

Table 1. Vina docking at the telcagepant site of the human CGRP receptor ectodomain (PDB 3N7R, centre 29.19, 6.17, 88.20; box 22.5 Å; exhaustiveness 8). Spread across the five drugs: 3.56 kcal/mol. Measured potencies are the ChEMBL-reported Ki values retrieved live by exact pref-name lookup.

The headline is different from every other paper in this series: the ranking is resolved, and it is wrong. Ubrogepant (−12.43) beats rimegepant (−8.87) by 3.56 kcal/mol and atogepant (−12.06) by 3.19 — both gaps above Vina's ~2 kcal/mol noise threshold, so by the programme's own criterion these gaps are resolved. But the docking order does not track measured potency at all: Spearman rho is 0.10 (n = 5). The most potent measured antagonist, olcegepant (Ki 0.014 nM), docks third at −10.81; rimegepant (Ki 0.027 nM, the third most potent in the set) docks last; and telcagepant, the weakest measured antagonist by a wide margin (Ki 0.78 nM, 29-fold weaker than rimegepant), docks fourth, ahead of rimegepant. All five compounds are PAINS-clean and carry exactly one Lipinski violation each.

Two internal-consistency checks are worth reporting. First, the structure's own ligand loses: telcagepant is the co-crystallised ligand in 3N7R, docked into the pocket shaped around itself, yet it scores fourth at −9.05, 3.38 kcal/mol behind ubrogepant. In the kinase papers of this series, the cross-docking penalty was the standing excuse for a reference drug scoring badly; here the native ligand scores badly too, so that excuse does not survive. Second, pose stability is worst at both ends: ubrogepant's poses span 1.82 kcal/mol and rimegepant's 1.33, while atogepant's span only 0.71 — the top and bottom rows are the least trustworthy, which weakens even the resolved gaps.

### 3.2 Comparison with published docking

No published Vina benchmark of the five gepants at 3N7R was found. Ter Haar et al. (2010) solved the structure and described the binding mode, but reported no docking scores [1]. This paper's table is therefore the first docking comparison of the gepants at one pocket — and its result is a negative one about the method, which is exactly the kind of result that needs publishing alongside the positive benchmarks.

### 3.3 The standardisation problem: a resolved ranking that is wrong

The pipeline auto-picks the highest-resolution structure, but for this target there is only one antagonist-bound structure, and it is 2.90 Å. The 3.56 kcal/mol spread is the largest in this programme, and it clears the noise threshold — so this paper cannot hide behind "inside noise", the refuge of the previous four papers. The failure is sharper: Vina confidently ranks ubrogepant and atogepant ahead of rimegepant by more than 3 kcal/mol, and the measured Ki values say the three are within five-fold of each other (0.015–0.067 nM), with rimegepant third most potent. Three candidate explanations, all testable: the 2.90 Å side-chain positions mislead the scoring function; the ectodomain-only structure omits transmembrane contacts that contribute to the real binding energy; or Vina's scoring function rewards the larger hydrophobic surface of ubrogepant and atogepant (MW 550–604, logP 3.5–4.0) over the specific polar contacts that define gepant potency. Any future benchmark of a CGRP candidate against rimegepant must dock at a full-length receptor structure as well as at 3N7R, and report both — a single-structure ectodomain comparison is not a comparison against rimegepant's actual target.

## 4. Discussion

### 4.1 The reframe: the benchmark measures the method, not the drugs

Rimegepant finishing last does not make it a weak CGRP antagonist — the trials prove it works in patients, and its measured potency (Ki 0.027 nM) is third best in this set. What the table measures is Vina's ability to rank five very similar, very potent antagonists at a low-resolution ectodomain pocket. The answer is that it cannot: the spread clears the noise threshold, yet the rank correlation with measured potency is 0.10, the native ligand scores fourth, and the most potent compound docks third. That is a useful negative result, and a stronger one than the previous four papers: it shows that a docking gap above the noise threshold is not, by itself, evidence of anything. A "lead" that beats rimegepant by 3.56 kcal/mol in this setup has still beaten nothing.

### 4.2 Why the "win" must not be over-read

Ubrogepant's 3.56 kcal/mol lead over rimegepant is above the noise margin, which makes it tempting — and the measured data refute it directly: ubrogepant is 2.5-fold LESS potent than rimegepant by Ki (0.067 vs 0.027 nM). Atogepant's 3.19 kcal/mol lead is likewise refuted: it is the second most potent by Ki (0.015 nM), yet it docks second, not first, and the compound that docks first is the fourth most potent. The native-ligand failure (§3.1) removes the cross-docking excuse, and the ectodomain-only, 2.90 Å confounder (§2.4) means the reference row is measured against a fragment of the receptor. Four independent reasons, any one of which is enough, to refuse the headline "new compound beats rimegepant".

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All five compounds are PAINS-clean, so no artefact controls are triggered by the screen itself. The real artefact risk in the validation assay is different: all five are lipophilic antagonists, so the binding assay needs a detergent control and a counter-screen against an unrelated class B GPCR (for example the calcitonin receptor, which shares the CLR family) to rule out non-specific binding, and the lead compounds need identity confirmation by LC-MS before any potency comparison is believed.

### 4.4 Testable hypotheses

1. **The docking order does not reproduce in measured Ki values against the human CGRP receptor.** Falsifier: a radioligand binding assay measuring Ki for all five compounds against the full-length human CLR/RAMP1 receptor; refuted if the rank order of measured Ki matches the docking order.
2. **Rimegepant re-docked at a full-length receptor structure scores ahead of ubrogepant.** Falsifier: the same Vina protocol at a full-length CGRP receptor structure (cryo-EM, antagonist-bound if available); refuted if rimegepant still scores last by more than 2 kcal/mol.
3. **The 2.90 Å resolution is the cause, not the compounds.** Falsifier: re-docking all five compounds at a higher-resolution ectodomain model (for example a relaxed or AlphaFold-refined model) under the identical protocol; refuted if the ranking is unchanged.
4. **Ubrogepant's lead is a hydrophobic-surface artefact.** Falsifier: a detergent-controlled binding assay plus a calcitonin-receptor counter-screen; refuted if its Ki is within twofold of atogepant's in the clean assay.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain rimegepant and the four comparators as reference standards; confirm identity and purity by LC-MS. Stage 2 (weeks 3–6): radioligand binding assay against the full-length human CGRP receptor, n = 3 independent experiments, Ki for each compound with rimegepant as the internal control in every run, plus detergent and calcitonin-receptor counter-screen controls. Stage 3 (weeks 7–9): re-dock all five compounds at a full-length receptor structure under the identical protocol and compare the two rankings. Stage 4 (weeks 10–12): analysis against the pre-registered criterion (rank-order agreement between docking and assay on the full-length receptor) and write-up, including all negative results. The assay is a standard bench protocol; the pre-registration is the discipline that makes the result believable.

## 5. Limitations

1. **Docking only.** No binding or cellular data were generated; a Vina score is not a Ki.
2. **Ectodomain-only, low-resolution structure.** Docking was at a 2.90 Å fragment of the receptor, not the full-length receptor.
3. **Native ligand scores fourth.** Telcagepant, co-crystallised in 3N7R, still loses by 3.38 kcal/mol to ubrogepant.
4. **Known actives only.** All four comparators are characterised gepants; nothing new was discovered.
5. **Mixed assay formats.** The ChEMBL Ki values come from records under three different target IDs, so the potency order is approximate.
6. **Single structure, rigid receptor.** One pocket, one conformation; Vina cannot model the induced fit that class B GPCRs undergo on antagonist binding.
7. **No Pakistan data.** No local data on migraine burden, gepant availability or price in Pakistan were identified, and no local CGRP assay exists yet.
8. **Islamic canon gap.** No canonical Islamic medical work addresses the CGRP receptor or migraine; the principle invoked in §7 (preservation of health and public benefit) is a general one, and the sweep covered the available digitised canon, not every manuscript ever written.

## 6. Conclusion

At the 3N7R pocket of the human CGRP receptor ectodomain, five gepants span 3.56 kcal/mol, the approved drug rimegepant scores last, and the docking order is uncorrelated with measured potency (rho 0.10) — the most potent antagonist docks third, the native ligand docks fourth, and the compound that docks first is the fourth most potent by measurement. The honest conclusion is not that rimegepant is weak, but that Vina cannot rank these compounds at this pocket even when the gaps clear its own noise threshold, and that a resolved docking ranking is not evidence of anything until a binding assay on the full-length receptor says otherwise. The next step is a bench assay, not a bigger docking run.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and the National Essential Medicines List committee.** Decision: whether to register and list rimegepant and atogepant for migraine. **Exact change: do not list on the basis of the trials alone — commission a Pakistan migraine-burden and treatment-gap study first, because the drugs' value depends entirely on how many patients fail triptans or cannot take them and what the drugs cost locally, and neither number is known for Pakistan; until then, fund headache clinics at the existing tertiary hospitals so that the patients who need a gepant can be identified, and negotiate the price before listing, since an unnegotiated price will put them out of reach of the patients they were approved for.** Reversal condition: if a local study finds triptan failure or contraindication above 20% of migraine patients and a negotiated or generic price below the cost of one emergency visit per attack, fast-track the listing. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: what to do with the docking result. **Exact change: run the 8–12-week full-length-receptor binding assay in §4.5 and the full-length re-dock before any "better than rimegepant" claim leaves the department, and teach the resolved-but-wrong ranking as the standard caution in docking practicals — a gap above the noise threshold is not evidence — rather than importing a docking score as a conclusion.** The Islamic principle behind both recommendations is *hifz al-sihha* (preservation of health) and *maslaha* (public benefit): Ibn Sina's *al-Qanun fi al-Tibb* puts regimen and prevention before drugs, and a treatment that only the rich can buy fails the public-benefit test — the policy must price the drug for the population it is meant to serve, not merely approve it.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. Ter Haar E, Koth CM, Abdul-Manan N, Swenson L, Coll JT, Lippke JA, Lepre CA, Garcia-Guzman M, Moore JM. Crystal structure of the ectodomain complex of the CGRP receptor, a class-B GPCR, reveals the site of drug antagonism. Structure. 2010;18:1083-1093. doi:10.1016/j.str.2010.05.014. PMID: 20826335.
2. Gepants: targeting the CGRP pathway for migraine relief. Front Pharmacol. 2025. doi:10.3389/fphar.2025.1708226.
3. Gautier A, et al. Efficacy and safety of gepants in migraine management: a narrative review focusing on atogepant and rimegepant. J Oral Facial Pain Headache. 2026;40(4):1-8. doi:10.22514/jofph.2026.046. PMID: 42548099.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-201-2026-12-09-CORRECTED.json`; no additional data were generated. The skipped pipeline run is kept as `hidden_files/dock-HP-201-2026-12-09-WRONG-TARGET.json` (target resolved to CALCA, the CGRP peptide precursor, UniProt P06881; docking skipped, no_pdb_found). Target: human CGRP receptor, CLR (CALCRL, UniProt Q16602) + RAMP1 (UniProt O60894); ChEMBL Ki values retrieved by exact pref-name lookup. Structure: PDB 3N7R (2.90 Å); centre (29.19, 6.17, 88.20), the centroid of chain-B co-crystallised telcagepant (CCD N7R, 40 atoms; the second heterodimer copy carries olcegepant, CCD 3N6, 23.7 Å away). Compounds: rimegepant (ChEMBL2178422); atogepant (CHEMBL3991065); ubrogepant (CHEMBL2364638); telcagepant (CHEMBL236593); olcegepant (CHEMBL207197). Docking protocol: AutoDock Vina 1.2.7, centre (29.19, 6.17, 88.20), box 22.5 Å, exhaustiveness 8, three poses per ligand.
