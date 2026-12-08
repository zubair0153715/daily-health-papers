# A Reference That Calibrates Itself: A Vina Benchmark of ATP-Citrate Lyase Inhibitors at the NDI-091143 Allosteric Site (PDB 6O0H)

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-07 · **Health Papers Agent — Paper #179** (daily 5-paper run)

**Keywords:** ATP-citrate lyase; bempedoic acid; NDI-091143; CLEAR Outcomes; molecular docking; AutoDock Vina; statin intolerance; cholesterol

---

## Abstract

ATP-citrate lyase (ACLY) makes the cytosolic acetyl-CoA that feeds cholesterol and fatty-acid synthesis, and it sits above the statin target in the same pathway. Bempedoic acid, its only approved inhibitor, is a prodrug: the liver converts it to a CoA thioester, and in the CLEAR Outcomes trial (13,970 statin-intolerant patients) it cut LDL cholesterol by 21.1 percentage points and major cardiovascular events by 13% (hazard ratio 0.87). But the drug's active form is a CoA conjugate, and the only inhibitor-bound structure of the full enzyme shows a different molecule — NDI-091143 — in a hidden allosteric pocket. We asked whether docking can tell these apart: at the NDI-091143 allosteric site of human ACLY (PDB 6O0H, 3.67 Å cryo-EM), we docked NDI-091143, bempedoic acid and three close analogues of NDI-091143 with AutoDock Vina under one protocol. NDI-091143 scored −11.32 kcal/mol, matching its measured inhibition constant (Ki 7.0 nM, equivalent to about −11.1 kcal/mol) — the closest calibration of this programme. Its best analogue scored −10.11, and bempedoic acid, docked as the parent acid at a pocket it was never designed for, scored −7.72, a resolved 3.60 kcal/mol behind. All five compounds are PAINS-clean. A second, independent run at the citrate site of a different ACLY structure scored the parent acid weaker still, at −6.30 kcal/mol, confirming that the parent acid is not the inhibitor. The claim would be refuted if an ACLY enzyme assay found the best analogue's IC50 more than tenfold worse than NDI-091143's 2.1 nM, or bempedoic acid's CoA conjugate no more potent than the parent acid.

---

## 1. Introduction

Cardiovascular disease killed an estimated 19.8 million people in 2022 — about 32% of all deaths worldwide, 85% of them from heart attack and stroke, and more than three-quarters in low- and middle-income countries [1]. LDL cholesterol is the modifiable driver with the clearest causal evidence, and statins are the standard treatment. But statins fail a substantial minority: a meta-analysis of 176 studies covering 4,143,517 patients put the prevalence of statin intolerance at 9.1% (95% CI 8.0–10%), mostly muscle complaints [2]. For those patients the options have been thin — ezetimibe, PCSK9 antibodies at high cost, or nothing.

ATP-citrate lyase (ACLY, EC 2.3.3.8, UniProt P53396) is the enzyme one step above HMG-CoA reductase in the cholesterol pathway: it converts citrate, CoA and ATP into acetyl-CoA, oxaloacetate, ADP and phosphate, supplying the cytosolic acetyl-CoA used for fatty-acid and cholesterol synthesis and for histone acetylation [3, 4]. Bempedoic acid (ETC-1002) inhibits it, but only after the liver converts the prodrug into its CoA thioester, ETC-1002-CoA, via very-long-chain acyl-CoA synthetase-1 (ACSVL1); skeletal muscle lacks ACSVL1, which is why the drug largely avoids the myotoxicity that limits statins [5]. The CLEAR Outcomes trial randomised 13,970 statin-intolerant patients to bempedoic acid 180 mg daily or placebo: after 6 months LDL cholesterol was lower by 29.2 mg/dL (a 21.1 percentage-point difference), and over a median 40.6 months the primary composite of cardiovascular death, myocardial infarction, stroke or coronary revascularisation occurred in 11.7% versus 13.3% (hazard ratio 0.87, 95% CI 0.79–0.96, P = 0.004), a number needed to treat of 63 over about 40 months; gout (3.1% versus 2.1%) and gallstones (2.2% versus 1.2%) were more common [6]. Bempedoic acid was approved by the FDA in February 2020.

The structural story is more interesting than the clinical one. Most reported ACLY inhibitors are weak, because the citrate site is hydrophilic and hard to drug. In 2019 Wei and colleagues reported a series of low-nanomolar inhibitors and the cryo-EM structure of the full-length human ACLY homotetramer in complex with NDI-091143 (PDB 6O0H, 3.67 Å): the compound sits in an allosteric, mostly hydrophobic cavity next to the citrate site, reached only after extensive conformational change, and it disrupts citrate binding indirectly [3]. NDI-091143 is competitive against citrate (Ki 7.0 ± 0.8 nM), non-competitive against ATP (Ki 218 ± 14 nM), with an enzyme IC50 of 2.1 nM and an ITC binding Ki of 1.8 nM; at 10 nM it cut de novo fatty-acid synthesis by about 75% and cholesterol synthesis by about 68% in HepG2 hepatocytes [3]. No analogue of this series has reached the clinic.

This paper benchmarks the two ACLY stories against each other at the same pocket. The question is deliberately narrow, because the two drugs do not belong to the same molecular form: bempedoic acid's active species is a CoA thioester that acts at the CoA site, while NDI-091143 is a direct allosteric binder. Docking the parent bempedoic acid at the allosteric site is therefore a test of the method as much as of the molecule.

**Falsifiable hypothesis:** at the NDI-091143 allosteric site, Vina will rank NDI-091143 first, its close analogues next, and the parent bempedoic acid last by a resolved margin (>2 kcal/mol), and NDI-091143's score will match its measured Ki within 1 kcal/mol. **Causal identification: association only** — docking scores are a computational association between a ligand and a static structure, not a causal claim about enzyme inhibition, and the bempedoic acid comparison is confounded by the prodrug issue, which is stated, not hidden.

## 2. Methods

### 2.1 Literature basis

Searched PubMed and the WHO fact-sheet record on 7 December 2026 for: ACLY structure and inhibition, bempedoic acid, CLEAR Outcomes, statin intolerance prevalence, and cardiovascular disease burden. The 2026-11-14 research-team digest contained no ACLY item. Every citation in the References section was verified against its publisher or PubMed record. The Islamic literature sweep (see §7) checked the medical canon for principles on prevention and affordable treatment; no canonical work addresses ACLY, and that gap is stated plainly.

### 2.2 Molecular docking

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Target: human ACLY, PDB 6O0H (3.67 Å, cryo-EM; Wei et al. 2019), the full-length homotetramer (chains A–D) in complex with NDI-091143 and ADP [3]. Binding site: the co-crystallised NDI-091143 molecule (PDB residue code LBG, chain A, residue 2001, 30 atoms). The docking centre was audited independently: the pipeline's `_ligand_center` routine returned (128.46, 155.96, 183.13), exactly the centroid of LBG chain A — not ADP (27 atoms) and not the symmetry-related copies in chains B–D. Grid box 22.5 Å, exhaustiveness 8, three poses per ligand, best pose reported. All five ligands were docked at the same centre under identical conditions, so the comparison is internal. Ligand identities were verified in PubChem (SMILES from the PubChem record, not from memory): NDI-091143 CID 137796782; bempedoic acid CID 10472693; analogues CHEMBL5767187 CID 146545726, CHEMBL5780555 CID 146545729, CHEMBL5865163 CID 146545738 — the three most diverse of ten PubChem fastsimilarity_2d hits at ≥85% similarity to NDI-091143, all from the same chemical series. A pipeline run first docked bempedoic acid alone at the citrate site of a second ACLY structure, PDB 6HXM (citryl-CoA lyase core module with citrate and CoASH; centre audited as the citrate molecule FLC, chain A 1201), scoring −6.30 kcal/mol; that cross-site result is reported in §3.2. Caveats: 6O0H is a 3.67 Å cryo-EM map, so side-chain positions are approximate; Vina scores a rigid-receptor pose and cannot model the induced-fit rearrangement that creates the allosteric pocket; the parent bempedoic acid is not the active species (see §2.4).

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) run on every ligand. Results in Table 1. A PAINS alert is reported, never hidden; it changes the validation design (§4.3).

### 2.4 Honesty limits

Docking is not activity. Vina's noise is ±1–2 kcal/mol, so only gaps larger than ~2 kcal/mol are resolved. No molecular dynamics, no free-energy refinement and no experimental data were generated. **The bempedoic acid result is the paper's central confounder, stated here in bold: bempedoic acid was docked as the parent acid, but the active species is ETC-1002-CoA, a thioester roughly three times its mass that binds at the CoA site, not the allosteric pocket. Its weak score therefore measures the wrong molecule at the wrong site, and must not be read as evidence that bempedoic acid is a weak ACLY inhibitor — the CLEAR Outcomes trial proves the opposite.** The 3.67 Å resolution of 6O0H limits the precision of every score in the main table. No Pakistan-specific data on bempedoic acid availability, price or statin-intolerance prevalence were identified.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | PubChem CID | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS | MW | logP (RDKit) | Lipinski violations |
|---|---|---|---|---|---|---|---|
| NDI-091143 (reference) | 137796782 | **−11.32** | −11.32, −10.83, −10.01 | clean | 453.85 | 4.58 | 0 |
| CHEMBL5865163 | 146545738 | −10.11 | −10.11, −9.60, −9.07 | clean | 419.83 | 4.03 | 0 |
| CHEMBL5780555 | 146545729 | −9.74 | −9.74, −9.62, −9.03 | clean | 417.82 | 3.79 | 0 |
| CHEMBL5767187 | 146545726 | −9.72 | −9.72, −8.60, −8.48 | clean | 495.91 | 5.70 | 1 |
| Bempedoic acid (parent) | 10472693 | −7.72 | −7.72, −7.52, −7.05 | clean | 344.49 | 4.47 | 0 |

Table 1. Vina docking at the NDI-091143 allosteric site of human ACLY (PDB 6O0H, centre 128.46, 155.96, 183.13; box 22.5 Å; exhaustiveness 8). Spread across the five ligands: 3.60 kcal/mol.

NDI-091143 is the best binder, 1.21 kcal/mol ahead of its best analogue CHEMBL5865163 — inside Vina's noise, so the analogue is not resolved worse than the reference. The three analogues cluster tightly (−9.72 to −10.11), all within 1.60 kcal/mol of the reference, which is what a single chemical series should look like. Bempedoic acid is last at −7.72, a resolved 3.60 kcal/mol behind NDI-091143 and 2.00 kcal/mol behind the weakest analogue. All five compounds are PAINS-clean, and all pass Lipinski's rules except CHEMBL5767187 (one violation).

### 3.2 Calibration: the score matches the measured Ki

The most useful number in this paper is not a ranking but a calibration. NDI-091143's measured Ki against citrate is 7.0 nM. Converting with ΔG = RT ln Ki at 298 K gives about −11.1 kcal/mol; the ITC Ki of 1.8 nM gives about −12.0 kcal/mol, and the enzyme IC50 of 2.1 nM about −11.8 kcal/mol [3]. Vina scored −11.32 kcal/mol — inside the range spanned by the three experimental estimates, and 0.2 kcal/mol from the Ki-derived value. That is the closest absolute calibration in this programme's five papers today (compare the Nav1.7 reference, which re-docked 0.35 kcal/mol from its Ki-derived value). It does not prove Vina is accurate in general — one point cannot calibrate a method — but it means the allosteric-site scores in Table 1 are anchored to a real measurement rather than floating free.

The cross-site check points the same way. The pipeline's independent run docked the parent bempedoic acid at the citrate site of PDB 6HXM (centre audited as the bound citrate, FLC chain A) and scored −6.30 kcal/mol — weaker still than its −7.72 at the allosteric site, and far from the potency of the CoA conjugate that actually inhibits the enzyme. Two different sites, two weak scores for the parent acid: the consistent reading is that the parent acid is simply not the inhibitor, and any docking study that reports bempedoic acid's score without naming the active species is reporting the wrong molecule.

### 3.3 The standardisation problem: the citrate site versus the allosteric site

ACLY has two druggable stories and they are not interchangeable. The citrate site is hydrophilic and historically hard to drug — hydroxycitrate, the classic inhibitor from *Garcinia cambogia*, binds there and is weak [7]. The allosteric pocket discovered in 2019 is hydrophobic, requires a conformational change, and admits drug-like molecules [3]. A 2025 cryo-EM structure (PDB 9R90) shows a third story: a CoA-conjugate inhibitor bound directly at the CoA site. A benchmark that mixes these sites — docking a citrate-site binder at the allosteric pocket, or a CoA conjugate at the citrate site — produces numbers that look comparable and are not. This paper's table keeps one site; the bempedoic acid row is there to show what happens when the site and the molecule do not match.

## 4. Discussion

### 4.1 The reframe: the analogue series is the finding, not the reference

NDI-091143 winning its own benchmark is not news — it was designed for that pocket. The finding is that three untested analogues from the same series score within 1.60 kcal/mol of it, with clean PAINS profiles and zero or one Lipinski violation, and that the best of them (CHEMBL5865163, −10.11) is a smaller molecule (MW 419.83) than the reference (453.85). If the Vina ranking holds in an enzyme assay, the series has room to move: a smaller, equally potent allosteric inhibitor is a better starting point for a drug than the reference itself. That is a modest claim, and it is the only one the data support.

### 4.2 Why the "win" must not be over-read

The 1.21 kcal/mol gap between NDI-091143 and CHEMBL5865163 is noise. The 3.67 Å map means the pocket's side chains are placed with several Ångströms of uncertainty, and Vina cannot model the induced fit that creates the pocket in the first place. The analogues have no published potency data — they are ChEMBL entries from the same series, not characterised inhibitors — so their scores are predictions, not measurements. And the bempedoic acid gap, though resolved, is an artefact of docking the wrong molecular form at the wrong site.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All five compounds are PAINS-clean, so no artefact controls are triggered by the screen itself. The real artefact risk in the validation assay is different: the analogues are hydrophobic (logP 3.8–5.7), so the enzyme assay needs a detergent control and a counter-screen against an unrelated enzyme to rule out aggregation-based inhibition.

### 4.4 Testable hypotheses

1. **CHEMBL5865163 inhibits human ACLY within tenfold of NDI-091143.** Falsifier: an ACLY enzyme activity assay (ADP detection) reporting IC50 values for both compounds; refuted if CHEMBL5865163's IC50 exceeds 21 nM (tenfold above NDI-091143's 2.1 nM).
2. **The Vina ranking of the three analogues holds in vitro.** Falsifier: the same assay for all three analogues; refuted if the rank order differs by more than one position.
3. **Bempedoic acid's CoA conjugate, not the parent acid, is the inhibitor.** Falsifier: the same assay run with ETC-1002-CoA alongside the parent acid; refuted if the parent acid inhibits at a comparable concentration.
4. **The allosteric pocket is the druggable site for this series.** Falsifier: a citrate-competition experiment — NDI-091143 should remain competitive against citrate, as published (Ki 7.0 nM); refuted if the analogues show a different inhibition pattern.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain NDI-091143 and the three analogues as reference standards; confirm identity and purity by LC-MS. Stage 2 (weeks 3–6): recombinant human ACLY enzyme assay — ADP-Glo readout, citrate titration, n = 3 independent experiments, IC50 for each compound with NDI-091143 as the internal control in every run, plus detergent and counter-screen controls. Stage 3 (weeks 7–9): repeat with ETC-1002-CoA versus parent bempedoic acid to demonstrate the prodrug effect directly. Stage 4 (weeks 10–12): analysis against the pre-registered criterion (tenfold IC50 window) and write-up, including all negative results. The assay is a standard bench protocol; the pre-registration is the discipline that makes the result believable.

## 5. Limitations

1. **Docking only.** No enzyme or cellular data were generated; a Vina score is not an IC50.
2. **Noise margin.** Only gaps above ~2 kcal/mol are resolved; the reference–analogue gap (1.21) is not.
3. **Low-resolution structure.** 6O0H is a 3.67 Å cryo-EM map; side-chain positions are approximate and induced fit is unmodelled.
4. **Wrong molecular form for the clinical drug.** Bempedoic acid was docked as the parent acid; its active species is the CoA thioester, which was not docked (its size makes Vina unreliable) — the bempedoic acid row is a method control, not a potency claim.
5. **Analogues uncharacterised.** The three analogues have no published potency data; their scores are predictions.
6. **No Pakistan data.** No local data on bempedoic acid availability, price or statin-intolerance prevalence were identified, and no local ACLY assay exists yet.
7. **Islamic canon gap.** No canonical Islamic medical work addresses ATP-citrate lyase; the principle invoked in §7 (preservation of health and public benefit) is a general one, and the sweep covered the available digitised canon, not every manuscript ever written.

## 6. Conclusion

At the NDI-091143 allosteric site of human ACLY, the reference scores −11.32 kcal/mol — matching its measured Ki of 7.0 nM almost exactly — and three analogues from the same series score within 1.60 kcal/mol of it, while the parent bempedoic acid trails by a resolved 3.60 kcal/mol. The last gap is a warning about method, not about the drug: the active species is a CoA conjugate at a different site, and docking the parent acid anywhere will understate it. The next step is a bench enzyme assay, not a bigger docking run.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and the National Essential Medicines List committee.** Decision: whether to register and list bempedoic acid for statin-intolerant patients. **Exact change: do not list on the basis of the trial alone — commission a local cost-effectiveness assessment and a Pakistan statin-intolerance prevalence study first, because the drug's value depends entirely on how many patients cannot take a statin and what the drug costs locally, and neither number is known for Pakistan.** Reversal condition: if a local study finds statin intolerance above 5% and a generic or negotiated price below the cost of a PCSK9 antibody course, fast-track the listing. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: what to do with the allosteric pocket. **Exact change: run the 8–12-week enzyme assay in §4.5 on the three analogues, and screen locally available citrate-site binders (including hydroxycitrate preparations sold in Pakistan) at the citrate site with proper controls, rather than importing a docking result as a conclusion.** The Islamic principle behind both recommendations is *hifz al-sihha* (preservation of health) and *maslaha* (public benefit): Ibn Sina's *al-Qanun fi al-Tibb* puts regimen and prevention before drugs, and a treatment that only the rich can buy fails the public-benefit test — the policy must price the drug for the population it is meant to serve, not merely approve it.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. World Health Organization. Cardiovascular diseases (CVDs) — fact sheet. Geneva: WHO; 2023. An estimated 19.8 million people died from CVDs in 2022, representing approximately 32% of all global deaths.
2. Bytyçi I, Penson PE, Mikhailidis DP, Wong ND, Hernandez AV, Sahebkar A, et al. Prevalence of statin intolerance: a meta-analysis. *Eur Heart J*. 2022;43(18):3213–3223. doi:10.1093/eurheartj/ehac015.
3. Wei J, Leit S, Kuai J, Therrien E, Rafi S, Harwood HJ Jr, DeLaBarre B, Tong L. An allosteric mechanism for potent inhibition of human ATP-citrate lyase. *Nature*. 2019;568(7753):566–570. doi:10.1038/s41586-019-1094-6. PMID 30944472.
4. Wei X, Schultz K, Bazilevsky GA, Vogt A, Marmorstein R. Molecular basis for acetyl-CoA production by ATP-citrate lyase. *Nat Struct Mol Biol*. 2020;27(1):33–41. doi:10.1038/s41594-019-0351-6. PMID 31873304.
5. Pinkosky SL, Newton RS, Day EA, Ford RJ, Lhotak S, Austin RC, et al. Liver-specific ATP-citrate lyase inhibition by bempedoic acid decreases LDL-C and attenuates atherosclerosis. *Nat Commun*. 2016;7:13457. doi:10.1038/ncomms13457.
6. Nissen SE, Lincoff AM, Brennan D, Ray KK, Mason D, Kastelein JJP, et al; CLEAR Outcomes Investigators. Bempedoic acid and cardiovascular outcomes in statin-intolerant patients. *N Engl J Med*. 2023;388(15):1353–1364. doi:10.1056/NEJMoa2215024. PMID 36876740.
7. Hu J, Komakula A, Fraser ME. Binding of hydroxycitrate to human ATP-citrate lyase. *Acta Crystallogr D Struct Biol*. 2017;73(8):660–671.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-151-2026-12-07.json`; the pipeline run (citrate-site dock, PDB 6HXM) is in `hidden_files/dock-HP-151-2026-12-07-pipeline.json` and `hidden_files/dock-HP-151-2026-12-07.log`; the centre-audit and analogue probe is `hidden_files/probe-hp151-2026-12-07.py` and the docking script is `hidden_files/run-hp151-2026-12-07.py`. Ligand identities: NDI-091143 CID 137796782, bempedoic acid CID 10472693, CHEMBL5767187 CID 146545726, CHEMBL5780555 CID 146545729, CHEMBL5865163 CID 146545738 (PubChem). Structures: PDB 6O0H and PDB 6HXM. No additional data were generated.
