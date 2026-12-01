# No ChEMBL Ligand Beats Selpercatinib on RET: A Centre-Audited Docking Benchmark on 7DUA and 7JU6 — and What the G810 Solvent Front Means for Pakistan

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent verification.**

**Author:** Zubair Ali, Pharm-D student, SMBBMU Larkana, Pakistan · ORCID: 0009-0001-5921-7509
**Drafting assistant:** Lapis (AI)
**Date:** 1 December 2026 · **Field:** Health (oncology / drug discovery)

**Keywords:** RET kinase; selpercatinib; molecular docking; AutoDock Vina; ChEMBL; G810 solvent-front mutation; vandetanib; Pakistan; targeted therapy access

---

## Abstract

RET fusions drive about 2% of non-small-cell lung cancers and most medullary thyroid cancers. Selpercatinib, the first selective RET inhibitor (FDA approval 8 May 2020), produced a 64% objective response rate in previously treated RET fusion-positive lung cancer in the LIBRETTO-001 trial, but acquired G810 solvent-front mutations weaken it up to 561-fold in enzyme assays. We asked whether any compound with measured RET potency in ChEMBL binds RET more strongly than selpercatinib, using the LeadForge pipeline (UniProtKB P07949 → ChEMBL CHEMBL2041 → RDKit descriptors, PAINS and ADMET screen → AutoDock Vina 1.2.7) on PDB 7DUA (1.64 Å), with a control re-dock on selpercatinib's own co-crystal 7JU6 (2.06 Å). Of 25,044 ChEMBL RET records with pChEMBL ≥ 5, the 23 most potent unique molecules (pChEMBL 9.82–10.77) were screened and the top five docked. No compound beat selpercatinib beyond Vina noise: on 7DUA selpercatinib scored −10.10 kcal/mol, the best genuine lead −9.76, and vandetanib −9.73; the single apparent win (−10.30) is selpercatinib itself under its ChEMBL ID, docked against itself. On 7JU6 the order held and the gap widened (selpercatinib −9.88 vs best lead −8.59). The two unnamed leads are analogues of 7DUA's own ligand, which flatters their 7DUA scores. For Pakistan, where lung cancer causes 8,307 deaths a year, the implication is test-first: RET testing before any targeted drug is bought. The falsifiable next step is a RET enzyme assay of the two pyrrolo-pyrimidine leads against wild-type and G810R RET; a lead with an IC50 below selpercatinib's 0.56 nM in the same assay refutes this paper's claim.

---

## 1. Introduction

Lung cancer is the third most common cancer in Pakistan: GLOBOCAN 2022 estimates 9,464 new cases and 8,307 deaths a year in the country, out of 185,748 new cancer cases and 118,631 cancer deaths overall. Most Pakistani lung-cancer patients are diagnosed late, and almost none are tested for the molecular drivers that decide modern treatment. One of those drivers is RET, the rearranged-during-transfection receptor tyrosine kinase. Chromosomal rearrangements fuse RET to a partner gene (most often KIF5B or CCDC6 in lung cancer), producing a constitutively active kinase; activating point mutations drive most medullary thyroid cancers. RET fusions occur in roughly 2% of non-small-cell lung cancers (NSCLC), 10–20% of papillary thyroid cancers, and the vast majority of medullary thyroid cancers (MTC).

For decades these patients received multikinase inhibitors — vandetanib, cabozantinib, lenvatinib — drugs that hit RET weakly among many other kinases, at the cost of VEGFR-driven hypertension, diarrhoea and QT prolongation. Selpercatinib (LOXO-292, Retevmo) changed that. It is a highly selective, ATP-competitive RET inhibitor: in purified enzyme assays its IC50 against wild-type RET is 0.56 ± 0.03 nM, with more than 100-fold selectivity over 95% of 228 kinases tested. In the phase I/II LIBRETTO-001 trial it produced an objective response rate of 64% (95% CI 54–73) in 105 previously treated RET fusion-positive NSCLC patients, 85% in 39 previously untreated patients, and a 91% intracranial response rate in the 11 patients with measurable brain metastases; in RET-mutant MTC the response rate was 69% after prior vandetanib/cabozantinib and 73% in untreated patients. The US FDA approved it on 8 May 2020; the European Medicines Agency recommended conditional authorisation on 10 December 2020.

The drug works until the tumour learns around it. The best-characterised escape is at the solvent front of the ATP pocket: glycine 810, a small residue at the mouth of the binding cleft, mutates to arginine, serine or cysteine (G810R/S/C). In enzyme assays at physiological ATP (1 mM), selpercatinib's IC50 rises from 5.99 ± 1.03 nM against wild-type RET to 394.58 ± 31.48 nM against G810S (66-fold), 2,114.2 ± 186.3 nM against G810C (353-fold) and 3,364.36 ± 355.32 nM against G810R (561-fold). G810 mutations were found in about 10% of resistant cases in a post-progression biopsy series, with MET amplification in 15% — most resistance, however, is RET-independent or still unexplained. A 2026 systematic resistance map (LentiMutate) showed the pattern is drug-specific: V804E/M gatekeeper mutations resist selpercatinib but not pralsetinib, L730I/V and the newly found A883V resist pralsetinib but not selpercatinib, while G810C/D/S, Y806N and E732K resist both. Next-generation inhibitors active against G810 in laboratory models — vepafestinib, and the 2025 alkynyl nicotinamide HSN748 (low-nanomolar IC50 against G810C/R/S, brain-to-plasma ratio 0.4) — are in early clinical testing, not in clinics.

The question this paper asks is the standard one for this series, sharpened by that resistance story: among compounds with measured RET potency already in ChEMBL, does any bind RET more strongly than selpercatinib itself — and could any of them be a starting point for a drug that survives G810? The classical medical canon knew this disease long before the gene: Ibn Sina's *Canon of Medicine* (c. 1025, Book IV) treats tumours by radical excision — "all diseased tissue should be removed" — and warns that an advanced, deeply rooted tumour should not be cut at all, because the operation provokes the disease. He also recorded the first notion of local metastasis, reasoning from a breast-cancer case that cancer material could seed the second breast before the first was excised. The Canon knows the syndrome, not the target; it is a hypothesis source and a reminder that the burden this paper addresses is a thousand years old in this region, not a new one. The Islamic principle behind acting on it is hifz al-nafs, preservation of life (see §6).

**Falsifiable question.** Do ChEMBL ligands with measured anti-RET potency bind RET (UniProtKB P07949) more strongly than selpercatinib, as measured by standardised AutoDock Vina docking on an experimental structure? **Falsifier:** any ChEMBL RET ligand — or a new analogue — that docks ≥ 2 kcal/mol better than selpercatinib on the same structure under the identical protocol, and then shows a RET enzyme IC50 below selpercatinib's 0.56 nM in the same assay, refutes the claim that no better binder exists in this set. A second, independent falsifier: a lead that keeps low-nanomolar potency against G810R RET in the enzyme assay refutes the claim that this set contains no G810-active scaffold. **Causal identification:** validated-control re-docking — the approved drug docked on a co-crystal structure of its own target — is the method this series uses. Here the control is selpercatinib docked into 7DUA (a cross-dock: 7DUA was solved with a different ligand, HJ0) and then re-docked into its own co-crystal 7JU6 (a true self re-dock). Anything beyond docking is **association only**.

## 2. Methods

### 2.1 Literature basis

Searched 2026-12-01: the LIBRETTO-001 results (Drilon et al., *N Engl J Med* 2020; Wirth et al., *N Engl J Med* 2020; EMA assessment summary); the structural basis of selpercatinib/pralsetinib resistance (Subbiah et al., *Ann Oncol* 2021; PMID 33161056); the first clinical report of G810 solvent-front resistance (Solomon et al., *J Thorac Oncol* 2020); the 2026 drug-specific resistance map (Liu et al., *Clin Cancer Res* 2026; PMID 42848316); the HSN748 next-generation inhibitor report (*RSC Med Chem* 2025; DOI 10.1039/D5MD00245A); the resistance-mechanisms review (*Endocr Relat Cancer* 2025); GLOBOCAN 2022 Pakistan burden (IARC; *Discover Public Health* 2026; DOI 10.1186/s12982-026-02844-8); the RCSB records for PDB 7DUA (1.64 Å) and 7JU6 (2.06 Å), verified live on the day of writing; the ChEMBL target and molecule records for CHEMBL2041, CHEMBL4559134, CHEMBL24828, CHEMBL5936500 and CHEMBL6034872, verified live; and the Islamic-canon sweep (Ibn Sina, *Al-Qanun fi al-Tibb*, c. 1025 — consulted through the verified secondary literature, Kardeh & Kardeh 2019, not in full Arabic text; see Limitations). The latest daily research digest available (2026-11-14) was read; it contains no RET item, and the digest series has not published since that date.

### 2.2 LeadForge pipeline — target, ligands, ranking

The standardised pipeline, exactly as Papers #1/#3: UniProtKB → ChEMBL → PubChem → RDKit → PAINS/ADMET → composite ranking → Vina docking. Run 2026-12-01 with `run_docking.py --target "RET kinase" --ref selpercatinib` (RDKit venv, `NO_PROXY=localhost,127.0.0.1,::1`).

1. **Target identification.** Text query "RET kinase" resolved to UniProtKB P07949, proto-oncogene tyrosine-protein kinase receptor Ret, *Homo sapiens*, 1,114 amino acids; ChEMBL target CHEMBL2041, "Proto-oncogene tyrosine-protein kinase receptor Ret", SINGLE PROTEIN, human. The target list returned by the text search also contained unrelated proteins (maltase-glucoamylase, ABCC9, PDE5); the precise lookup by UniProt accession selected CHEMBL2041, and the audit rule written after the TYK2/HBV errors — verify accession, ChEMBL target name, PDB title, domain and ligand identity before any score is quoted — was applied.
2. **Known ligands.** ChEMBL bioactivities for CHEMBL2041 with pChEMBL ≥ 5, sorted by pChEMBL descending (limit 60): 25,044 records qualify in total; the query returned 23 unique molecules after SMILES de-duplication — the extreme top of the potency distribution, pChEMBL 9.82–10.77 (IC50 0.017–0.15 nM). Every one of the 23 carries a pChEMBL at or near 10.00, and the repeated value "IC50 0.1 nM" across many records indicates an assay reporting floor, not 23 independently measured identical potencies: these numbers cannot rank the compounds against each other, which is why docking is the discriminator used here.
3. **Query verification.** Selpercatinib verified against PubChem (CID 134436906; C29H31N7O3; MW 525.60) and used as the similarity query and the docking control.
4. **Ranking.** Composite score: Morgan-fingerprint Tanimoto similarity to selpercatinib × 40 + Lipinski pass × 20 + Veber pass × 10 + PAINS-clean × 10 + low predicted toxicity × 20. The top five by this score were docked. Note the ranking is similarity-dominated: a compound very similar to selpercatinib scores high even if its measured potency is unremarkable, and a potent but dissimilar compound can be missed — the docked set is therefore a similarity-biased sample of the 23, not a potency-ranked one (see Limitations).

### 2.3 Molecular docking — 7DUA

AutoDock Vina 1.2.7. Structure: PDB 7DUA, human RET kinase domain in complex with HJ0 (4-amino-7-(1-methylcyclopropyl)-*N*-(5-methyl-1*H*-pyrazol-3-yl)pyrrolo[2,3-d]pyrimidine-5-carboxamide; BindingDB IC50 0.17 nM), X-ray, 1.64 Å, R-free 0.218. The picker takes the best-resolution ligand-bound X-ray structure for the accession; 7DUA (1.64 Å) outranks selpercatinib's own co-crystal 7JU6 (2.06 Å), which is why the primary benchmark runs on 7DUA. Grid centre = the centroid of the co-crystallised HJ0 ligand, computed by `dock._ligand_center` (excludes cofactors, glycans, lipids and modified residues): (7.69, 0.53, −2.52). Box 22.5 × 22.5 × 22.5 Å, exhaustiveness 8, best of 3 poses, identical for every compound including the control. Receptor prepared by the shared `dock._prep_receptor`; ligands built from SMILES with RDKit 3D conformers.

### 2.4 Control re-dock — 7JU6

Because 7DUA's ligand is HJ0, not selpercatinib, the 7DUA scores are cross-docks. The control is therefore a second, independent run on PDB 7JU6 — RET kinase in complex with selpercatinib itself (Q6G), X-ray, 2.06 Å (Subbiah et al. 2021) — with the identical protocol and the grid centred on the co-crystallised selpercatinib (8.09, 2.49, −5.26). Three compounds were re-docked there: selpercatinib (self re-dock), the best genuine 7DUA lead, and vandetanib. If the ranking reverses on 7JU6, the 7DUA result is discarded.

### 2.5 PAINS screen and ADMET

RDKit PAINS filter and Lipinski/Veber descriptors computed for every lead; ToxGuard Tox21 kNN (12 assays) predicted toxicity. A PAINS alert is reported, never hidden. All five docked compounds are PAINS-clean. Selpercatinib: MW 525.61, logP 3.28, 1 hydrogen-bond donor, 9 acceptors, TPSA 112.04 Å², 8 rotatable bonds, 1 Lipinski violation, Veber pass, maximum Tox21 kNN probability 0.233.

### 2.6 Honesty limits

Docking is not activity: a Vina score is a binding-energy estimate with ±1–2 kcal/mol noise, not an IC50. No experiment was run. No molecular dynamics or free-energy refinement was run. The ligand set is the top 23 of 25,044 ChEMBL records, similarity-biased in the docking step, and pralsetinib — the other approved selective RET inhibitor — is not among them (its best RET pChEMBL sits below the first-page cutoff), so this benchmark does not compare selpercatinib against pralsetinib. The G810 question is addressed only by published enzyme data, not by docking on a mutant structure, which was not run.

## 3. Results

### 3.1 The ligand set — 23 molecules, all at the potency floor

The 23 unique ChEMBL RET ligands span pChEMBL 9.82–10.77 (IC50 0.017–0.15 nM). All are PAINS-clean and Lipinski-compliant except one (CHEMBL4218013, logP 5.38, 1 violation, not docked). The five docked compounds are listed in Table 1 with their measured activities as recorded in ChEMBL.

### 3.2 Docking on 7DUA — no winner

| Compound | ChEMBL ID | Measured RET activity (ChEMBL) | Vina (kcal/mol) | PAINS |
|---|---|---|---|---|
| Selpercatinib (as CHEMBL4559134) | CHEMBL4559134 | IC50 0.1 nM, pChEMBL 10.00 | −10.30 | clean |
| **Selpercatinib (query, PubChem CID 134436906)** | — | reference drug | **−10.10** | clean |
| CHEMBL6034872 (pyrrolo-pyrimidine carboxamide, unnamed) | CHEMBL6034872 | IC50 0.1 nM, pChEMBL 10.00 | −9.76 | clean |
| Vandetanib | CHEMBL24828 | IC50 0.13 nM, pChEMBL 9.89 | −9.73 | clean |
| CHEMBL5936500 (pyrrolo-pyrimidine carboxamide, unnamed) | CHEMBL5936500 | IC50 0.1 nM, pChEMBL 10.00 | −9.41 | clean |

The whole spread is 0.89 kcal/mol — inside Vina noise. No compound beats selpercatinib by more than the noise margin, and the two best "leads" are 0.34 and 0.37 kcal/mol *worse* than the reference drug.

### 3.3 The duplicate audit — the only apparent win is the drug itself

The top score, −10.30 for CHEMBL4559134, is not a lead at all. ChEMBL's molecule record for CHEMBL4559134 carries the preferred name SELPERCATINIB, formula C29H31N7O3, and its canonical SMILES is Tanimoto 1.0 identical to the PubChem query structure: the pipeline's lead list contains the query compound itself under its ChEMBL ID, and it was docked twice. The 0.20 kcal/mol difference between the two selpercatinib runs is pure Vina run-to-run stochasticity — a direct, in-run measurement of the noise floor. Once the duplicate is removed, the best genuine lead (CHEMBL6034872, −9.76) trails selpercatinib by 0.34 kcal/mol on 7DUA. Any paper that reported −10.30 as a "new lead beating selpercatinib" would be reporting the drug beating itself.

### 3.4 Control re-dock on 7JU6 — the order holds, the gap widens

| Compound | Vina on 7JU6 (kcal/mol) | Vina on 7DUA (kcal/mol) |
|---|---|---|
| Selpercatinib (self re-dock) | −9.88 | −10.10 |
| CHEMBL6034872 | −8.59 | −9.76 |
| Vandetanib | −8.42 | −9.73 |

On selpercatinib's own structure the reference drug wins by 1.29 kcal/mol over the best lead and 1.46 kcal/mol over vandetanib — at the edge of Vina noise, but in the same direction on both structures, with the gap larger where the control is a true self re-dock. The ranking is therefore not an artefact of the 7DUA pocket: selpercatinib is the best binder in this set on both structures.

### 3.5 Comparison with published enzyme data

The docking order matches the measured enzyme order, which is reassuring but not proof: at Km ATP, selpercatinib inhibits wild-type RET at 0.56 ± 0.03 nM, pralsetinib at 2.80 ± 0.01 nM, vandetanib at 8.74 ± 0.74 nM and cabozantinib at 18.4 ± 4.1 nM (Subbiah et al. 2021). The docking gap between selpercatinib and vandetanib (0.37 kcal/mol on 7DUA, 1.46 on 7JU6) is far smaller than the 16-fold measured potency gap, which is exactly what Vina noise looks like: docking compresses real differences. Conversely, the two unnamed pyrrolo-pyrimidine leads are analogues of HJ0, the ligand 7DUA was solved with — they are docking into their own chemical series' pocket, which flatters their 7DUA scores; on 7JU6, where that advantage disappears, they fall a further ~1.2 kcal/mol behind. Their measured IC50s (0.1 nM, at the assay floor) cannot distinguish them from selpercatinib either.

### 3.6 The G810 problem — mechanism, and why this set cannot solve it

Selpercatinib and pralsetinib bind RET in an unconventional mode: they anchor one end in the front cleft and wrap around the gate wall to reach the back cleft. That wrap is what lets them evade the V804 gatekeeper mutation — selpercatinib keeps 0.42 nM against V804L and 2.21 nM against V804M at Km ATP — but it leaves them exposed at the solvent front, where G810 sits at the mouth of the pocket. A glycine has no side chain; replacing it with arginine, serine or cysteine puts a bulky group directly in the drug's entry path. The measured cost is 66-fold (G810S), 353-fold (G810C) and 561-fold (G810R) at physiological ATP. Nothing in the 23-compound set was designed against that geometry: all five docked compounds are flat, front-cleft binders of the same shape class, and none was tested against a G810 mutant in any record retrieved. The 2026 LentiMutate map adds a practical twist: resistance is drug-specific, so a patient who progresses on selpercatinib with V804E/M may still respond to pralsetinib, while G810C/D/S, Y806N and E732K resist both — and one reported patient with acquired G810X on selpercatinib went on to respond to pralsetinib for 22 months, a reminder that the map is a guide, not a rule.

## 4. Discussion

### 4.1 The reframe

The question was "does anything in ChEMBL beat selpercatinib on RET?" The answer is no — and the more useful answer is *why* the search was always going to return no. The 23 most potent ChEMBL RET records are dominated by two chemical ideas: selpercatinib itself, and the pyrrolo-pyrimidine carboxamide series that produced the 7DUA ligand. A similarity-ranked screen of that set can only return more of the same shape. The real gap is not a better wild-type binder — selpercatinib at 0.56 nM is already near the practical floor for this pocket — it is a binder that tolerates a bulky residue at G810. That is a different shape problem (a smaller footprint at the solvent front, or a binding mode that does not cross G810), and it is what the next-generation compounds (vepafestinib, HSN748, zeteletinib) are built for. This paper's negative result is therefore a scope statement: the ChEMBL top-23 contains no G810 answer, and the search should move to G810-directed design, not to more wild-type potency.

### 4.2 Why the "win" must not be over-read

Three reasons. First, the 0.20 kcal/mol duplicate gap *is* the noise measurement: two runs of the same molecule differ by that much, so a 0.34 kcal/mol lead deficit is indistinguishable from zero. Second, the 7DUA scores flatter the HJ0 analogues, as §3.5 shows. Third, the measured potencies are all compressed at a 0.1 nM assay floor, so neither the ChEMBL numbers nor the docking numbers can rank these compounds against each other — the only ranking the data support is "selpercatinib first, everything else within noise". A paper that claimed a new lead from this run would be manufacturing a discovery from a rounding error.

### 4.3 Testable hypotheses

1. **CHEMBL6034872 is not a better wild-type RET binder than selpercatinib.** Test: RET enzyme assay, same conditions as Subbiah et al. 2021 (Km ATP and 1 mM ATP). Falsified if its IC50 is below 0.56 nM at Km ATP with non-overlapping error.
2. **Neither docked lead tolerates G810R.** Test: the same assay against RET G810R. Falsified if either lead's IC50 against G810R is below 100 nM (selpercatinib's is 3,364 nM; pralsetinib's G810S value of 22 nM is the benchmark for "tolerates").
3. **The 7JU6 gap is real, not a single-run artefact.** Test: re-dock selpercatinib and CHEMBL6034872 on 7JU6 with three independent Vina seeds and report the mean and spread. Falsified if the mean gap falls below 0.5 kcal/mol.
4. **Drug-specific switching works in the clinic.** Test (observational, not this paper's): in Pakistani RET-positive patients progressing on selpercatinib, ctDNA at progression — V804E/M predicts pralsetinib response, G810 predicts neither. Falsified if V804E/M patients fail pralsetinib at the same rate as G810 patients.

### 4.4 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain CHEMBL6034872 and CHEMBL5936500 (commercial synthesis or ChEMBL-linked vendor), confirm identity and purity by LC-MS/NMR. Stage 2 (weeks 3–6): RET wild-type enzyme assay (ADP-Glo or equivalent) at Km ATP and 1 mM ATP, selpercatinib and vandetanib as controls, n ≥ 3, full dose–response curves — the readout is IC50 with confidence intervals, not a single point. Stage 3 (weeks 7–10): the same assay against RET G810R, G810S and V804M mutants (commercial mutant kinase available). Stage 4 (weeks 11–12): Ba/F3 cells expressing KIF5B-RET and KIF5B-RET(G810R) for cellular IC50, with a counter-screen on parental Ba/F3 to exclude general cytotoxicity. Go/no-go: a lead advances only if its wild-type IC50 is ≤ 0.56 nM *and* its G810R IC50 is ≤ 100 nM. Cost is reagents and mutant kinase only; no animal work is needed at this stage.

## 5. Limitations

1. **Docking only.** No experiment was run; Vina scores carry ±1–2 kcal/mol noise, and the duplicate selpercatinib runs measured 0.20 kcal/mol of it directly. No molecular dynamics or free-energy calculation was run.
2. **A thin, biased slice of ChEMBL.** Only 23 unique molecules — the top of 25,044 qualifying records — were screened, and only the top five by a similarity-dominated composite score were docked. Pralsetinib, the other approved selective RET inhibitor, was not in the docked set. A potency-ranked or diversity-ranked screen could return different leads.
3. **No mutant structure.** The G810 question is addressed from published enzyme data, not from docking on a G810-mutant structure. No such co-crystal exists; a modelled mutant would be a hypothesis, not a control.
4. **Assay-floor potencies.** The ChEMBL IC50s cluster at 0.1 nM, apparently a reporting floor, and come from different assays; they cannot rank the compounds.
5. **Two structures, one pocket.** Both 7DUA and 7JU6 are the same ATP pocket in different liganded states; agreement between them is not independent confirmation of the binding mode, only of the ranking's robustness to the pocket conformation.
6. **Islamic-canon gap.** Ibn Sina's *Canon* was consulted through verified secondary literature (Kardeh & Kardeh 2019; Zaid et al. 2010), not read in the full Arabic text; the full 5-volume *Canon* and Al-Razi's 23-volume *Kitab al-Hawi* exist in English only in selections, and many classical Arabic manuscripts remain undigitised in libraries (Süleymaniye, Dar al-Kutub, British Library) with no online copy. No claim is made to have read every relevant classical work.
7. **No Pakistani clinical data.** RET fusion prevalence, testing rates and selpercatinib availability in Pakistan are not measured in this paper; the policy section (§6) is a proposal, not a finding.

## 6. Policy implications

**Decision-makers:** the Drug Regulatory Authority of Pakistan (DRAP), the Ministry of National Health Services, and the oncology departments of Pakistan's public tertiary hospitals (Shaukat Khanum, Aga Khan University Hospital, Jinnah Postgraduate Medical Centre).

**The exact changes:**
1. **Test first, drug second.** Add RET fusion testing (immunohistochemistry as a screen, confirmed by NGS or RT-PCR) to the diagnostic pathway for every advanced NSCLC, papillary thyroid and medullary thyroid cancer patient at public tertiary centres — before any targeted-therapy decision is made. A drug nobody is tested for helps nobody; the test is the bottleneck, not the drug. If the test is not funded, the drug is irrelevant.
2. **Do not buy the drug at import price for a handful of patients.** Negotiate pooled procurement or a voluntary licence for selpercatinib and pralsetinib (and, when available, a G810-active next-generation inhibitor) through the same pooled mechanism used for hepatitis C drugs — one national negotiation, not hospital-by-hospital import. If pooled procurement fails, the fallback is a named-patient programme with transparent eligibility, not ad-hoc charity.
3. **At progression, test again — and switch by mutation, not by habit.** Fund ctDNA or re-biopsy at progression on selpercatinib: V804E/M → switch to pralsetinib; G810C/D/S, Y806N or E732K → neither approved drug, enrol in a next-generation inhibitor trial (vepafestinib, HSN748) or a registry. Blind switching wastes the one switch that works.

**The Islamic principle behind it.** Hifz al-nafs, preservation of life, is the second of the five maqasid al-shariah — the purposes of the law as defined by Al-Ghazali in *Al-Mustasfa* and systematised by Al-Shatibi in *Al-Muwafaqat* (d. 1388): the law exists to secure benefit and prevent harm (maslaha). The Qur'an states it directly: "whoever saves a life, it is as if he saved all mankind" (Qur'an 5:32). 'Adl, justice, is the purpose of the state (Qur'an 4:135): a policy is tested by who it harms, and a system in which a life-saving drug exists but only the rich are tested for the mutation that unlocks it fails that test. Where the Islamic source and the modern evidence point the same way, say so: here they do — the test-first, pooled-procurement policy serves hifz al-nafs and 'adl at once. **If evidence Z appears** — a lead with a wild-type IC50 below 0.56 nM *and* G810R activity in the same assay — reverse the procurement priority toward that scaffold's development path. Until then, the recommendation is to build the testing pathway and run the trial, not to buy the drug.

## 7. Conclusion

Among the 23 most potent ChEMBL RET records, nothing binds RET better than selpercatinib beyond Vina noise — on 7DUA (−10.10 vs −9.76 for the best genuine lead) and on selpercatinib's own structure 7JU6 (−9.88 vs −8.59). The one apparent win was selpercatinib docked against itself, caught by the duplicate audit. The real problem is not wild-type potency, where selpercatinib is already at 0.56 nM; it is G810, which weakens the drug up to 561-fold. The next experiment is a RET enzyme assay of the two pyrrolo-pyrimidine leads against wild-type and G810R RET — and the next policy step in Pakistan is RET testing for every advanced lung and thyroid cancer patient, before any drug is bought.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No funding was received. The Harvard/MIT/Oxford scholars named in the method brief are the standard this paper chases, not co-authors; no endorsement by them is claimed.

## References

1. Drilon A, Oxnard GR, Tan DSW, et al. Efficacy of selpercatinib in RET fusion-positive non-small-cell lung cancer. *N Engl J Med.* 2020;383(9):813–824. doi:10.1056/NEJMoa2005653.
2. Wirth LJ, Sherman E, Robinson B, et al. Efficacy of selpercatinib in RET-altered thyroid cancers. *N Engl J Med.* 2020;383(9):825–835. doi:10.1056/NEJMoa2005651.
3. Subbiah V, Shen T, Terzyan SS, et al. Structural basis of acquired resistance to selpercatinib and pralsetinib mediated by non-gatekeeper RET mutations. *Ann Oncol.* 2021;32(2):261–268. doi:10.1016/j.annonc.2020.10.599. PMID: 33161056.
4. Solomon BJ, Tan L, Lin JJ, et al. RET solvent front mutations mediate acquired resistance to selective RET inhibition in RET-driven malignancies. *J Thorac Oncol.* 2020;15(4):541–549. doi:10.1016/j.jtho.2020.01.006.
5. Liu X, et al. Drug-specific resistance mechanisms to RET inhibitors in RET fusion-positive NSCLC. *Clin Cancer Res.* 2026;32(6):1157–1168. doi:10.1158/1078-0432.CCR-25-4382. PMID: 42848316.
6. Identification of alkynyl nicotinamide HSN748 as a RET solvent-front mutant inhibitor with intracranial efficacy. *RSC Med Chem.* 2025;16:3541–3550. doi:10.1039/D5MD00245A.
7. Mechanisms of resistance to RET-directed therapies. *Endocr Relat Cancer.* 2025;32(2):e240224.
8. Cancer burden epidemiological patterns and healthcare disparities across five major cancers in Pakistan. *Discover Public Health.* 2026. doi:10.1186/s12982-026-02844-8. (GLOBOCAN 2022: Pakistan 185,748 new cancer cases, 118,631 deaths; lung cancer 9,464 new cases, 8,307 deaths.)
9. RCSB Protein Data Bank. 7DUA: Crystal structure of human Proto-oncogene tyrosine-protein kinase receptor Ret in complex with 4-amino-7-(1-methylcyclopropyl)-N-(5-methyl-1H-pyrazol-3-yl)pyrrolo[2,3-d]pyrimidine-5-carboxamide. Resolution 1.64 Å. https://www.rcsb.org/structure/7DUA (accessed 1 December 2026).
10. RCSB Protein Data Bank. 7JU6: Structure of RET protein tyrosine kinase in complex with selpercatinib. Resolution 2.06 Å. https://www.rcsb.org/structure/7JU6 (accessed 1 December 2026).
11. ChEMBL. Target CHEMBL2041 (Proto-oncogene tyrosine-protein kinase receptor Ret); molecules CHEMBL4559134 (selpercatinib), CHEMBL24828 (vandetanib), CHEMBL5936500, CHEMBL6034872. European Bioinformatics Institute. https://www.ebi.ac.uk/chembl/ (queried 1 December 2026; 25,044 activity records with pChEMBL ≥ 5).
12. UniProtKB. P07949 — Proto-oncogene tyrosine-protein kinase receptor Ret, *Homo sapiens*. https://www.uniprot.org/uniprotkb/P07949/entry (accessed 1 December 2026).
13. Kardeh S, Kardeh B. Avicenna's concepts on cancer metastasis from the 11th century. *Galen Med J.* 2019. PMCID: PMC8344088. PMID: 34466487.
14. Zaid H, Rayan A, Said O, Saad B. Cancer treatment by Greco-Arab and Islamic herbal medicine. *Open Nutraceuticals J.* 2010;3:203–212.
15. Ibn Sina. *Al-Qanun fi al-Tibb* (Canon of Medicine). c. 1025, Book IV. (Primary source; consulted through refs. 13–14.)
16. Al-Shatibi. *Al-Muwafaqat fi Usul al-Shari'a.* 8th c. AH. (Maqasid al-shariah and maslaha; see the Islamic-thought literature map.)
17. The Qur'an. 5:32 (preservation of life); 4:135 (justice). (Primary source.)
18. Eberhardt J, Santos-Martins D, Tillack AF, Forli S. AutoDock Vina 1.2.0: new docking methods, expanded force field, and Python bindings. *J Chem Inf Model.* 2021. doi:10.1021/acs.jcim.1c00203.
19. Trott O, Olson AJ. AutoDock Vina: improving the speed and accuracy of docking with a new scoring function, efficient optimization and multithreading. *J Comput Chem.* 2010. doi:10.1002/jcc.21334.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-086-2026-12-01.json` (LeadForge pipeline: UniProtKB P07949, ChEMBL CHEMBL2041, 23 unique ligands, Vina 1.2.7 on PDB 7DUA, centre 7.69/0.53/−2.52) and `hidden_files/dock-HP-086-7JU6-2026-12-01.json` (control re-dock on PDB 7JU6, centre 8.09/2.49/−5.26); run logs in `hidden_files/run-HP-086-2026-12-01.log` and `hidden_files/run-HP-086-7JU6-2026-12-01.log`. Compound identities: selpercatinib (PubChem CID 134436906; ChEMBL CHEMBL4559134), vandetanib (ChEMBL CHEMBL24828), CHEMBL5936500, CHEMBL6034872. No additional data were generated. All claims require independent verification.
