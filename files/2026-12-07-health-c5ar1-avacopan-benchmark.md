# A Retracted Reference: A Vina Benchmark of Four C5aR1 Antagonists at the Avacopan Allosteric Site (PDB 6C1R)

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-07 · **Health Papers Agent — Paper #178** (daily 5-paper run)

**Keywords:** ANCA-associated vasculitis; C5a receptor; avacopan; CP-447697; molecular docking; AutoDock Vina; trial retraction; glucocorticoid-sparing

---

## Abstract

ANCA-associated vasculitis (AAV) is rare — about 17 new cases per million people each year — but it destroys kidneys, and its treatment has depended on high-dose glucocorticoids. Avacopan, an oral C5a receptor 1 (C5aR1) antagonist, promised steroid-sparing treatment: the ADVOCATE trial reported sustained remission in 65.7% of patients versus 54.9% on a prednisone taper. That evidence has now collapsed. In April 2026 the US FDA proposed withdrawing avacopan's approval after finding that unblinded company staff manipulated the trial's endpoints — the original locked analysis was not statistically significant — and in June 2026 the New England Journal of Medicine retracted the trial paper. The molecular target, however, was never the problem: C5aR1 blockade protects kidneys in the mouse model of the disease. We therefore asked a narrower question: at the avacopan allosteric site of human C5aR1 (PDB 6C1R, 2.2 Å), do any of the other published antagonists bind better than avacopan itself? We docked avacopan and three co-published antagonists (CP-447697, W54011, NDT9513727) with AutoDock Vina under one protocol (22.5 Å box, exhaustiveness 8, best of three poses). CP-447697 scored best at −9.58 kcal/mol, ahead of avacopan at −8.79, but the 0.79 kcal/mol gap sits inside Vina's ±1–2 kcal/mol noise, so no compound is resolved better than avacopan; NDT9513727 was weakest at −7.33 and W54011 carries a PAINS alert. The claim would be refuted if a radioligand binding assay found CP-447697 no more potent than avacopan at human C5aR1, and the clinical question can only be settled by a new trial with independent endpoint adjudication.

---

## 1. Introduction

ANCA-associated vasculitis (AAV) — granulomatosis with polyangiitis (GPA), microscopic polyangiitis (MPA) and eosinophilic granulomatosis with polyangiitis (EGPA) — is a rare, relapsing autoimmune disease of small and medium vessels. A global meta-analysis of 25 studies (4,547 patients) estimated a pooled incidence of 17.2 cases per million person-years (95% CI 13.3–21.6) and a prevalence of 198 per million persons, with GPA the commonest subtype (9.0 per million) [1]. Applied to Pakistan's population of about 240 million, that rate implies roughly 4,000 new cases a year — an extrapolation, not a measured figure; no Pakistan-specific AAV registry exists. The disease matters out of proportion to its numbers: untreated, it causes rapidly progressive pauci-immune glomerulonephritis and end-stage kidney disease, and the standard treatment — high-dose glucocorticoids plus cyclophosphamide or rituximab — carries its own burden of diabetes, infection, bone loss and death.

The complement fragment C5a is the mechanistic link. ANCA-activated neutrophils switch on the alternative complement pathway, generating C5a, a 74-amino-acid anaphylatoxin that binds its receptor C5aR1 (CD88) on neutrophils and primes them for further ANCA-induced activation — an amplification loop [2]. In the mouse model of myeloperoxidase-ANCA glomerulonephritis, every mouse that received wild-type bone marrow developed necrotising crescentic glomerulonephritis (6 of 6), against only 1 of 8 that received C5aR1-deficient marrow [2]. The small molecule that became avacopan (CCX168) proved the pharmacology: oral CCX168 at 30 mg/kg/day cut glomerular crescent formation from 30.4% to 3.3% (P < 0.0001) in mice expressing human C5aR1 [3]. A phase 2 trial (CLEAR) then showed steroid-sparing feasibility in patients [4].

The phase 3 ADVOCATE trial (331 patients, avacopan 30 mg twice daily versus a prednisone taper, both on cyclophosphamide or rituximab background) reported remission at week 26 of 72.3% versus 70.1% (non-inferior) and sustained remission at week 52 of 65.7% versus 54.9% (P = 0.007 for superiority), with cumulative glucocorticoid exposure cut by nearly two-thirds (1,349 mg versus 3,655 mg) [5]. On that evidence the FDA approved avacopan (Tavneos) on 7 October 2021 as the first oral C5aR inhibitor. The approval was contested from the start — the FDA advisory committee split 9–9 on efficacy — but the paper stood for four and a half years.

It does not stand any more. On 27 April 2026 the FDA's Center for Drug Evaluation and Research proposed withdrawing approval of NDA 214487 (Docket FDA-2026-N-1321), on two grounds: new information showing a lack of substantial evidence of effectiveness, and untrue statements of material fact in the application [6]. The new information was that unblinded company personnel had manipulated endpoint results in ADVOCATE, the sole study supporting approval; the original analysis at the 5 November 2019 database lock was not statistically significant (P = 0.1025). On 29 June 2026 the *New England Journal of Medicine* retracted the ADVOCATE paper at the request of its two academic authors, because primary endpoint assessments in nine patients had been readjudicated after database lock and trial unblinding, without their knowledge and without disclosure [7]. Separately, the FDA's 31 March 2026 drug safety communication identified cases of serious drug-induced liver injury associated with avacopan — 76 cases were reported, including 54 hospitalisations and 8 deaths [6, 8]. As of December 2026 the drug remains on the market while the withdrawal proposal is contested; the manufacturer has asked for a hearing and argues from real-world and re-adjudicated data.

This paper does not re-litigate the trial. It asks the question that survives the retraction: is the target still worth pursuing, and is there a better molecule for it? The structural biology is untouched by the scandal — the 2.2 Å crystal structure of human C5aR1 in complex with avacopan (PDB 6C1R) is real, and it shows avacopan bound at an allosteric site distinct from the orthosteric C5a site occupied by the peptide PMX53 [9]. Three other non-peptide antagonists were characterised in the same structural study: NDT9513727, W54011 and CP-447697.

**Falsifiable hypothesis:** at the avacopan allosteric site of human C5aR1, at least one of the three co-published antagonists binds more strongly than avacopan by more than Vina's ±1–2 kcal/mol noise margin. **Causal identification: association only** — docking scores are a computational association between a ligand and a static structure, not a causal claim about activity, and the clinical evidence for the reference drug is itself retracted.

## 2. Methods

### 2.1 Literature basis

Searched PubMed and the FDA and NEJM public records on 7 December 2026 for: avacopan, ADVOCATE, C5aR1 structure, ANCA vasculitis epidemiology, and the 2026 withdrawal and retraction notices. The 2026-11-14 research-team digest contained no C5aR1 item. Every citation in the References section was verified against its publisher, PubMed record or the FDA docket; the ADVOCATE paper is cited as retracted, with its retraction notice cited alongside it. The Islamic literature sweep (see §7) checked the medical canon for principles on truthfulness in reporting; no canonical work addresses the C5a receptor, and that gap is stated plainly.

### 2.2 Molecular docking

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Target: human C5aR1, PDB 6C1R (2.2 Å, X-ray; Liu et al. 2018), a BRIL-fusion construct with residues 1–29 replaced and the C-terminus truncated at residue 331 [9]. Binding site: the co-crystallised avacopan molecule (PDB residue code EFD, chain B, residue 501, 42 atoms). The docking centre was audited independently: the pipeline's `_ligand_center` routine returned (12.60, 2.53, −45.83), exactly the centroid of EFD — not the orthosteric peptide PMX53 (a separate chain), not a lipid, malonate or water. Grid box 22.5 Å, exhaustiveness 8, three poses per ligand, best pose reported. All four ligands were docked at the same centre under identical conditions, so the comparison is internal. Ligand identities were verified in PubChem (SMILES from the PubChem record, not from memory): avacopan CID 49841217; NDT9513727 CID 10210160; W54011 CID 5311122; CP-447697 CID 44593654. A pipeline run first docked avacopan alone at the same centre and scored −8.76 kcal/mol; the manual re-dock scored −8.79, a 0.03 kcal/mol cross-check. Caveats: 6C1R is an engineered construct (BRIL fusion, truncated termini); Vina scores a rigid-receptor pose and cannot model the induced-fit rearrangement that the allosteric site undergoes; the structure is antagonist-bound, so agonist-state comparisons are out of scope.

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) run on every ligand. Results in Table 1. A PAINS alert is reported, never hidden; it changes the validation design (§4.3).

### 2.4 Honesty limits

Docking is not activity. Vina's noise is ±1–2 kcal/mol, so only gaps larger than ~2 kcal/mol are resolved. No molecular dynamics, no free-energy refinement and no experimental data were generated. All four ligands are highly lipophilic (RDKit logP 6.5–8.1), which inflates Vina scores in a hydrophobic pocket and flattens discrimination. The clinical anchor of this paper — the ADVOCATE trial — is retracted; nothing in this paper rehabilitates it.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | PubChem CID | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS | MW | logP (RDKit) | Lipinski violations |
|---|---|---|---|---|---|---|---|
| CP-447697 | 44593654 | **−9.58** | −9.58, −9.47, −9.29 | clean | 554.06 | 7.21 | 2 |
| Avacopan (reference) | 49841217 | −8.79 | −8.79, −8.66, −8.53 | clean | 581.65 | 8.05 | 2 |
| W54011 | 5311122 | −7.81 | −7.81, −7.64, −7.60 | **alert** | 456.63 | 6.54 | 1 |
| NDT9513727 | 10210160 | −7.33 | −7.33, −7.00, −6.78 | clean | 573.69 | 7.68 | 2 |

Table 1. Vina docking at the avacopan allosteric site of human C5aR1 (PDB 6C1R, centre 12.60, 2.53, −45.83; box 22.5 Å; exhaustiveness 8). Spread across the four ligands: 2.25 kcal/mol.

CP-447697 is nominally the best binder, 0.79 kcal/mol ahead of avacopan. That gap is inside Vina's noise, so the honest reading is: **no compound in this set is resolved better than avacopan**. W54011 sits 0.98 kcal/mol behind avacopan — also inside noise — and carries a PAINS alert. NDT9513727 is the weakest at −7.33, 1.46 kcal/mol behind avacopan, at the edge of the noise margin; its poses are also the least consistent (spread 0.55 kcal/mol across three poses, against 0.26 for avacopan and 0.29 for CP-447697). The reference re-dock reproduces well: avacopan scored −8.79 in the manual run and −8.76 in the independent pipeline run.

### 3.2 Comparison with published docking

No published Vina benchmark of these four antagonists at the 6C1R allosteric site was found, so there is no external number to compare against. The structural paper reports the site as a mostly hydrophobic allosteric cavity and notes that avacopan's binding requires the receptor to adopt an inactive conformation [9]; our scores are consistent with that picture — all four ligands are lipophilic (logP > 6.5) and all score in the −7 to −10 kcal/mol range typical for a buried hydrophobic GPCR pocket. The NDT9513727 result deserves a specific note: the same structural study solved a second C5aR complex with NDT9513727 bound, so its weaker score here may reflect a pose or site difference rather than genuinely weaker affinity — a reminder that a single-site, single-structure dock cannot rank compounds that bind in different modes.

### 3.3 The standardisation problem: the reference drug's evidence collapsed

The unusual feature of this benchmark is not the chemistry but the reference. Avacopan's clinical evidence — the sole basis of its approval — rests on a retracted trial whose published superiority (sustained remission 65.7% versus 54.9%, P = 0.007) does not survive the original locked analysis (P = 0.1025) [5, 6, 7]. A 2026 blinded readjudication, reported in a preprint, found sustained remission of 61.4% versus 52.4% (difference 9.8%, 95% CI −0.3 to 19.9), i.e. superiority not established. The drug's safety record also worsened in 2026, with the FDA's March safety communication on serious liver injury [8]. Two consequences follow for any future C5aR1 programme: first, avacopan's docking score is a property of a real crystal structure and survives as a calibration point, but its clinical numbers must not be used as the efficacy benchmark; second, any successor trial needs endpoint adjudication by an independent committee blinded to treatment, with the database locked before unblinding and the lock date published — exactly the steps whose absence undid ADVOCATE.

## 4. Discussion

### 4.1 The reframe: the target survives, the trial does not

The avacopan story is a warning against confusing a molecule with its evidence. The target biology — C5a driving neutrophil activation in ANCA vasculitis, with C5aR1 blockade protective in the mouse model — is independent of ADVOCATE and is not impugned by the retraction [2, 3]. What collapsed is one company's proof, not the mechanism. The correct response is not to abandon C5aR1 but to demand better proof for the next molecule: pre-registered endpoints, independent adjudication, and a published database-lock date. Our docking result fits that posture — it finds no successor that is clearly better than avacopan at the binding site, so there is no computational shortcut around a properly run trial.

### 4.2 Why the "win" must not be over-read

CP-447697's 0.79 kcal/mol lead is noise. It is also a compound with two Lipinski violations and a logP of 7.21, and its published history is as a research tool, not a clinical candidate. NDT9513727's weak score may be an artefact of docking it at a site defined by a different ligand's pose. W54011's PAINS alert means any apparent activity in a screen would need artefact controls before it could be believed. And the whole comparison rests on one engineered crystal structure of one receptor conformation.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

W54011 carries a PAINS alert in the RDKit filter. If it were taken forward, the validation assay would need the standard artefact controls: a counter-screen against an unrelated target, a detergent control for aggregation, and a redox-cycling check. CP-447697 and avacopan are PAINS-clean, so their comparison is not confounded in that way — but PAINS-clean is not the same as active, and only a binding assay settles that.

### 4.4 Testable hypotheses

1. **CP-447697 binds human C5aR1 no more strongly than avacopan.** Falsifier: a radioligand competition assay (³H-C5a displacement on membranes expressing human C5aR1) reporting Ki values for both compounds; the hypothesis is refuted if CP-447697's Ki is at least 10-fold lower than avacopan's.
2. **CP-447697 is a functional C5aR1 antagonist.** Falsifier: C5a-induced calcium flux or β-arrestin recruitment in the same cells; refuted if CP-447697 fails to suppress the C5a response at concentrations where avacopan succeeds.
3. **NDT9513727's weak score is a pose artefact.** Falsifier: docking NDT9513727 into its own co-crystal structure and comparing the score with the 6C1R allosteric-site score; refuted if it still scores ≥1 kcal/mol worse than avacopan there.
4. **The C5aR1 mechanism, not avacopan, is what matters.** Falsifier: an independent, pre-registered trial of any C5aR1 antagonist in AAV with blinded endpoint adjudication; refuted if no such trial shows steroid-sparing benefit.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain CP-447697, avacopan and W54011 as reference standards; confirm identity and purity by LC-MS. Stage 2 (weeks 3–6): radioligand binding on HEK293 cells stably expressing human C5aR1 — competition curves against ³H-C5a, n = 3 independent experiments, Ki by Cheng–Prusoff, with avacopan as the internal control in every run. Stage 3 (weeks 7–10): functional assay — C5a-induced intracellular calcium release, dose–response for each compound, plus the PAINS controls for W54011 (detergent, counter-screen). Stage 4 (weeks 11–12): analysis against the pre-registered criterion (10-fold Ki difference to claim superiority) and write-up, including all negative results. Estimated cost is a bench assay, not a trial; the expensive part is the discipline of pre-registration, which is the point.

## 5. Limitations

1. **Docking only.** No binding or functional data were generated; a Vina score is not a Ki.
2. **Noise margin.** Only gaps above ~2 kcal/mol are resolved; the headline gap (0.79) is not.
3. **Single structure, engineered construct.** 6C1R is a BRIL fusion with truncated termini, in one antagonist-bound conformation; induced fit is unmodelled.
4. **Retracted clinical anchor.** The reference drug's efficacy evidence is retracted; its docking score survives as a calibration point but its trial numbers must not be used as a benchmark.
5. **Lipophilicity bias.** All four ligands have logP above 6.5, which inflates scores in a hydrophobic pocket and may flatten real differences.
6. **No Pakistan data.** There is no Pakistan AAV registry, no local avacopan availability or pricing data were identified, and the ~4,000-cases-a-year figure is an extrapolation from global incidence.
7. **Islamic canon gap.** No canonical Islamic medical work addresses the C5a receptor or complement biology; the principle invoked in §7 (truthfulness in reporting) is a general one, and the sweep covered the available digitised canon, not every manuscript ever written.

## 6. Conclusion

At the avacopan allosteric site of human C5aR1, CP-447697 scores nominally best (−9.58 kcal/mol) but not resolvably better than avacopan (−8.79), and no compound in this set beats the reference outside Vina's noise. The more important finding is outside the docking table: the reference drug's pivotal trial was retracted in 2026 for manipulated endpoints, and its approval is the subject of a withdrawal proposal. The target survives; the proof does not. The next C5aR1 antagonist must earn its evidence with independent adjudication and a published database lock — and the first experiment is a simple binding assay, not another trial.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and hospital formulary committees.** Decision: whether avacopan, or any C5aR1 antagonist, is registered or added to a formulary on the basis of the ADVOCATE evidence. **Exact change: do not register or list avacopan on the strength of the retracted 2021 paper; require either the outcome of the FDA hearing process or a new, independently adjudicated trial before any listing, and make independent endpoint adjudication with a published database-lock date a condition of approval for any future AAV trial submitted to DRAP.** Reversal condition: if the FDA hearing upholds the approval on the basis of an independent blinded readjudication that demonstrates superiority, revisit the listing decision on that evidence. **Decision-maker: the Higher Education Commission and university research ethics committees.** Decision: what trial-integrity standards to require of locally run trials. **Exact change: require pre-registered endpoints, an independent adjudication committee and a dated database lock as conditions of ethics approval for any industry-sponsored trial.** The Islamic principle behind both recommendations is *sidq* (truthfulness) and *amanah* (trust) in reporting: Ibn Sina's *al-Qanun fi al-Tibb* treats the physician's duty of truthful observation and reporting as foundational to medicine, and a trial that reports manipulated endpoints violates that trust in the most direct way — the harm falls on patients who cannot check the data themselves. *Adl* (justice) likewise requires that the evidence presented to a regulator be the evidence actually observed.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. Redondo-Rodríguez R, Mena-Vázquez N, Cabezas-Lucena AM, Manrique-Arija S, Mucientes A, Fernández-Nebro A. Systematic review and meta-analysis of worldwide incidence and prevalence of antineutrophil cytoplasmic antibody (ANCA) associated vasculitis. *J Clin Med*. 2022;11(9):2573. doi:10.3390/jcm11092573.
2. Schreiber A, Xiao H, Jennette JC, Schneider W, Luft FC, Kettritz R. C5a receptor mediates neutrophil activation and ANCA-induced glomerulonephritis. *J Am Soc Nephrol*. 2009;20(2):289–298. doi:10.1681/ASN.2008050497. PMID 19073822.
3. Xiao H, Dairaghi DJ, Powers JP, Ertl LS, Baumgart T, Wang Y, et al. C5a receptor (CD88) blockade protects against MPO-ANCA GN. *J Am Soc Nephrol*. 2014;25(2):225–231. doi:10.1681/ASN.2013020143. PMID 24179165.
4. Jayne DRW, Bruchfeld AN, Harper L, Schaier M, Venning MC, Hamilton P, et al; CLEAR Study Group. Randomized trial of C5a receptor inhibitor avacopan in ANCA-associated vasculitis. *J Am Soc Nephrol*. 2017;28(9):2756–2767. doi:10.1681/ASN.2016111179.
5. Jayne DRW, Merkel PA, Schall TJ, Bekker P; ADVOCATE Study Group. Avacopan for the treatment of ANCA-associated vasculitis. *N Engl J Med*. 2021;384(7):599–609. doi:10.1056/NEJMoa2023386. PMID 33596356. **RETRACTED** — see reference 7.
6. US Food and Drug Administration, Center for Drug Evaluation and Research. Proposal to withdraw approval of NDA 214487 (TAVNEOS, avacopan); notice of opportunity for a hearing. Docket No. FDA-2026-N-1321. 27 April 2026.
7. Rubin EJ. Retraction: Jayne DRW et al. Avacopan for the treatment of ANCA-associated vasculitis, *N Engl J Med* 2021;384:599–609. *N Engl J Med*. 2026. Published 29 June 2026. doi:10.1056/NEJMe2608684.
8. US Food and Drug Administration. Drug safety communication: serious drug-induced liver injury associated with TAVNEOS (avacopan). 31 March 2026.
9. Liu H, Kim HR, Deepak RNVK, Wang L, Chung KY, Fan H, et al. Orthosteric and allosteric action of the C5a receptor antagonists. *Nat Struct Mol Biol*. 2018;25(6):472–481. doi:10.1038/s41594-018-0067-z. PMID 29867214.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-198-2026-12-07.json`; the pipeline run is in `hidden_files/dock-HP-198-2026-12-07.log`; the centre-audit and comparator-identity probe is `hidden_files/probe-hp198-2026-12-07.py` and the docking script is `hidden_files/run-hp198-2026-12-07.py`. Ligand identities: avacopan CID 49841217, NDT9513727 CID 10210160, W54011 CID 5311122, CP-447697 CID 44593654 (PubChem). Structure: PDB 6C1R. No additional data were generated.
