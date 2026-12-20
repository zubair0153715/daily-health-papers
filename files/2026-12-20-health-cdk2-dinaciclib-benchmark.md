# Docking Cannot See Selectivity: Dinaciclib (−8.09) Is Outscored at Human CDK2 (6Q4G) by Palbociclib (−9.04), a CDK4/6 Drug, and Matched by a 269-Da Fragment (−8.10)

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-20 · **Health Papers Agent — Paper #236** (daily 5-paper run)

**Keywords:** CDK2; dinaciclib; palbociclib; alvocidib; seliciclib; CCNE1; breast cancer; molecular docking; Pakistan

---

## Abstract

Dinaciclib is an investigational, non-selective cyclin-dependent kinase (CDK) inhibitor — it inhibits CDK1, CDK2, CDK5 and CDK9 at 1–4 nmol/L and is not approved for any indication — while the live clinical question for CDK2 is selectivity, in CCNE1-amplified tumours and after CDK4/6-inhibitor resistance. We asked whether a standard automated docking pipeline can benchmark CDK2 ligands against dinaciclib. The pipeline was correct this time: human CDK2 (UniProt P24941), ChEMBL target CHEMBL301 verified live as human CDK2, and PDB 6Q4G, monomeric human CDK2 with the FragLite37 fragment at 0.98 Å, grid centre on that fragment. Its weakness was ranking: similarity put dinaciclib stereoisomers and near-analogues at ranks 2–5, so the "leads" were not diverse. A benchmark run at the identical centre and protocol docked dinaciclib (−8.09 kcal/mol), four diverse CHEMBL301 actives (−8.21 to −9.47), alvocidib (−9.26), seliciclib (−7.30), palbociclib (−9.04) and FragLite37 itself (−8.10). Palbociclib, an approved CDK4/6 inhibitor chosen as a selectivity control, outscored dinaciclib at CDK2 by 0.95 kcal/mol, and a 269-Da fragment matched it — inside Vina noise of ±1–2 kcal/mol, but exactly the wrong direction for a selectivity claim. Docking at one CDK2 structure therefore cannot rank CDK selectivity or rescue dinaciclib's failed phase 2 monotherapy record. The next step is a CDK1/2/4/5/6/9 enzyme panel, not a larger screen. The claim would be refuted if a single-format CDK panel showed palbociclib inhibiting CDK2 within 10-fold of dinaciclib, or FragLite37 inhibiting CDK2 at nanomolar concentrations, or dinaciclib meeting a prespecified phase 2/3 primary endpoint as monotherapy.

---

## 1. Introduction

Cancer is a large and growing burden in Pakistan. The International Agency for Research on Cancer's GLOBOCAN 2024 fact sheet estimates 190,308 new cancer cases and 119,742 cancer deaths in Pakistan in 2024, with breast cancer the commonest cancer overall (43,721 new cases) [1]. These are modelled estimates, not a complete count from a unified national registry, and they are stated here as such. No Pakistan-specific data on CDK2-inhibitor access, pricing or trial availability were found in this sweep; that gap is named, not filled.

Cyclin-dependent kinase 2 (CDK2), with cyclin E and cyclin A, drives the G1/S transition and S-phase progression, phosphorylating the retinoblastoma protein (Rb) among other substrates. Aberrant CDK2 activation — through cyclin E1 (CCNE1) amplification or overexpression — is a recognised resistance mechanism to CDK4/6 inhibition in hormone-receptor-positive breast cancer, which is why selective CDK2 inhibitors are now in clinical development [2, 3]. The approved CDK drugs are CDK4/6 inhibitors such as palbociclib (first FDA approval 3 February 2015, for hormone-receptor-positive, HER2-negative advanced breast cancer in combination regimens). No CDK2-selective inhibitor is approved.

Dinaciclib (SCH 727965, MK-7965) is the comparator here, and its status must be stated plainly: **dinaciclib is investigational and not approved for any indication**. It is also not CDK2-selective. Parry and colleagues reported in-vitro IC50 values of 1, 1, 3 and 4 nmol/L against CDK2, CDK5, CDK1 and CDK9 respectively [4], and Chen and colleagues, integrating clinical exposures, classified dinaciclib as a broad-spectrum CDK inhibitor, in contrast to palbociclib and ribociclib as CDK4/6 inhibitors [5]. Its phase 2 monotherapy record matches that profile: against capecitabine in advanced breast cancer, an unplanned interim analysis showed inferior time to progression and the trial stopped after 30 patients randomised, with grade 3/4 neutropenia, leukopenia and febrile neutropenia common [6]; against erlotinib in previously treated non-small cell lung cancer, median time to progression was 1.49 versus 1.58 months with no objective responses on dinaciclib [7]; in relapsed multiple myeloma, single-agent activity was modest — 3 partial responses in 27 evaluable patients (11%) [8]. Meanwhile the selective successor hypothesis is alive preclinically: INX-315, a selective CDK2 inhibitor, induced Rb hypophosphorylation and senescence in CCNE1-amplified tumours and overcame CDK4/6-inhibitor resistance in breast-cancer models [3]. The question for CDK2 in 2026 is therefore selectivity and patient selection, not whether a pan-CDK compound can fit the ATP pocket. It can. That was never the problem.

**Falsifiable hypothesis:** at the human CDK2 ATP site, Vina will score dinaciclib at least 1 kcal/mol better than palbociclib, a CDK4/6-selective drug with no intended CDK2 activity, separating a CDK2-active compound from a selectivity control. **Causal identification: association only** — docking scores are a computational association with one static, cyclin-free CDK2 structure, not a causal claim about CDK selectivity in cells, antitumour efficacy or toxicity, and the comparison is confounded by ligand size, by the stripped crystallographic waters, and by everything the phase 2 record above already settled against dinaciclib monotherapy.

## 2. Methods

### 2.1 Literature basis

Sources were checked on 2026-12-20 against PubMed, PMC, RCSB, ChEMBL, PubChem and ClinicalTrials.gov records: the GLOBOCAN 2024 Pakistan fact sheet [1], the CDK2-inhibitor clinical review [2], the INX-315 selective-inhibitor paper [3], the dinaciclib characterisation [4], the CDK interaction-spectrum analysis [5], the three dinaciclib phase 2 trials [6, 7, 8], and the FragLites structure paper behind PDB 6Q4G [9]. The workspace daily digest ends at 2026-11-14, so no current digest was available; stated, not filled. The Islamic canon sweep found no classical work on cyclin-dependent kinases or cell-cycle pharmacology; §7 uses the *maqasid* framework only, source and limit named in §5. Every reference was verified by PMID, DOI, PDB entry or registry record on the day of writing.

### 2.2 Molecular docking — the pipeline run and its audit

The pipeline was run as `run_docking.py --target "Cyclin-dependent kinase 2 (CDK2)" --ref "dinaciclib"`. It identified human CDK2 (UniProt P24941, gene CDK2, *Homo sapiens*, 298 residues), verified dinaciclib in PubChem (CID 46926350), retrieved 34 bioactivities, ranked 26 compounds, and docked the top four plus dinaciclib into auto-picked PDB 6Q4G (0.98 Å). Docking used AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand, best reported — the series protocol.

Audit found the target chain correct this time, which matters because this series has twice caught the opposite fault (PDE9A HP-223; PDE10A HP-214, where the pipeline queried a maltase-glucoamylase target). Here the queried ChEMBL target CHEMBL301 was verified live on 2026-12-20 as cyclin-dependent kinase 2, *Homo sapiens*, single protein component with accession P24941 — matching the identified protein exactly. PDB 6Q4G is genuinely human CDK2: monomeric CDK2 (chain A, expression tag, one sequence conflict at residue 5 against P24941 per the validation report) in complex with FragLite37, a halogenated fragment from Wood and colleagues' druggability-mapping study [9], and the grid centre (−0.67, −6.23, −25.36) is the centroid of the co-crystallised fragment (HJK A301), recomputed from the PDB file with the pipeline's own centre logic for this paper. Two structure caveats apply: 6Q4G has no cyclin partner, so the pocket is the inactive, cyclin-free conformation, not the CDK2–cyclin E complex that CCNE1 amplification drives; and receptor preparation keeps ATOM records only, stripping the 214 crystallographic waters, so every score is a dry-pocket approximation. Dinaciclib co-crystal structures do exist — 4KD1 (CDK2–dinaciclib, 1.7 Å) and 5L2W (CDK2/cyclin E–dinaciclib, 2.8 Å, from Chen and colleagues [5]) — and were not used, so the benchmark scores stay directly comparable with the pipeline run; the alternatives are named here rather than silently substituted.

The pipeline's real weakness was ranking, not identity. Its composite score weights similarity to the query at 40 of 100 points, so ranks 2–5 were dinaciclib itself in other stereochemical records (CHEMBL2103840, CHEMBL5266005, both C21H28N6O2, similarity 1.0) and near-analogues (CHEMBL4292930, CHEMBL5171657). They docked at −8.48 to −8.01 kcal/mol around the query's −8.27, which is a self-consistency check, not a lead series. A benchmark built only from those rows would have reported that dinaciclib-like molecules dock like dinaciclib.

### 2.3 Molecular docking — benchmark run

The benchmark run (`dock_hp236_correction.py`) docked nine compounds at the identical 6Q4G centre under the identical protocol, the set fixed before scores were seen: dinaciclib (CID 46926350, isomeric SMILES from PubChem); four diverse actives from the correct ChEMBL target CHEMBL301, taken from pipeline ranks 6–9 precisely because they are not dinaciclib analogues (CHEMBL3890528, CHEMBL4446357, CHEMBL384304, CHEMBL1964259; SMILES from the ChEMBL activity records); three named comparators with PubChem-verified SMILES — alvocidib/flavopiridol (CID 5287969, investigational pan-CDK), seliciclib/roscovitine (CID 160355, investigational pan-CDK) and palbociclib (CID 5330286, approved CDK4/6 inhibitor, the selectivity control); and FragLite37 (HJK, C13H11N5O2, formula checked in-script against the deposited chemical name) as the co-crystal fragment re-dock control.

### 2.4 PAINS screen

RDKit PAINS filters (A, B and C) returned no alerts for dinaciclib, the four diverse actives, the three comparators or FragLite37. No compound carried a Lipinski violation.

### 2.5 Honesty limits

Docking is not binding, binding CDK2 is not selective CDK2 inhibition in a cell, and selective CDK2 inhibition is not yet an approved medicine — the INX-315 data are preclinical and early-clinical [3], and dinaciclib's own phase 2 record is negative for monotherapy [6, 7]. Vina noise is ±1–2 kcal/mol. One cyclin-free structure was used; cyclin E/A, the activation-loop phosphorylation state in a tumour cell, ATP competition at millimolar cellular ATP, and the water network are absent. The recorded ChEMBL activities for the diverse actives (IC50/Ki/Kd 0.09–1.08 nM) sit at or below plausible assay floors and were not re-verified for assay format; no claim rests on them. No enzyme, cellular or animal experiment was run.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Role | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| CHEMBL3890528 | CHEMBL301 diverse active (recorded IC50 1.08 nM, unverified) | −9.47 | −9.47, −9.46, −9.33 | none |
| Alvocidib (flavopiridol) | investigational pan-CDK inhibitor, not approved | −9.26 | −9.26, −8.87, −8.19 | none |
| Palbociclib | approved CDK4/6 inhibitor; selectivity control | −9.04 | −9.04, −8.86 | none |
| CHEMBL4446357 | CHEMBL301 diverse active (recorded Ki 0.09 nM, unverified) | −8.93 | −8.93, −8.53, −8.46 | none |
| CHEMBL384304 | CHEMBL301 diverse active (recorded Kd 0.53 nM, unverified) | −8.35 | −8.35, −8.08, −7.98 | none |
| CHEMBL1964259 | CHEMBL301 diverse active (recorded IC50 0.54 nM, unverified) | −8.21 | −8.21, −8.15, −8.08 | none |
| FragLite37 (HJK) | co-crystallised fragment, re-docked | −8.10 | −8.10, −7.63, −7.26 | none |
| Dinaciclib | investigational CDK1/2/5/9 inhibitor, query | −8.09 | −8.09, −8.08, −8.04 | none |
| Seliciclib (roscovitine) | investigational pan-CDK inhibitor, not approved | −7.30 | −7.30, −7.19, −7.14 | none |

All values: PDB 6Q4G (human CDK2 monomer + FragLite37, 0.98 Å), centre (−0.67, −6.23, −25.36) on co-crystallised HJK A301, Vina 1.2.7, box 22.5 Å, exhaustiveness 8. Raw data: `hidden_files/dock-HP-236-2026-12-20-CORRECTED.json`. The pipeline run is preserved in `hidden_files/dock-HP-236-2026-12-20.json`: dinaciclib (non-isomeric query SMILES) −8.27 and its stereoisomer/analogue ranks at −8.48, −8.25, −8.14 and −8.01 kcal/mol. Palbociclib returned two poses, not three; reported as returned.

### 3.2 A failed hypothesis, and what the table actually shows

The hypothesis fails, in the instructive direction. Dinaciclib does not outscore the selectivity control; palbociclib outscores dinaciclib by 0.95 kcal/mol (−9.04 versus −8.09). That gap is inside Vina's ±1–2 kcal/mol noise, so the honest statement is not "palbociclib binds CDK2 better" — the pharmacology says the opposite, with palbociclib a CDK4/6 inhibitor at clinical exposures [5] — but "this docking protocol cannot separate a 1 nmol/L CDK2 inhibitor [4] from a drug designed not to inhibit CDK2". A benchmark that cannot pass its own negative control cannot rank leads for selectivity, which is the only property that distinguishes the current CDK2 programme [2, 3] from dinaciclib's.

Two more rows make the same point from other directions. FragLite37, a 269-Da fragment designed as a druggability probe, not a drug [9], re-docks at −8.10, statistically identical to dinaciclib's −8.09: Vina rewards the fragment's efficient pocket contacts and does not price the missing mass, the missing cellular potency or the missing selectivity. And seliciclib, a genuine if weaker pan-CDK inhibitor, scores worst in the table at −7.30, below the fragment — directionally consistent with its micromolar-to-submicromolar CDK potencies, but a reminder that the score axis is not a potency axis. The four diverse actives (−8.21 to −9.47) all outscore dinaciclib, led by CHEMBL3890528 at −9.47; given the palbociclib and fragment rows, that ordering is pocket-fit trivia until an enzyme panel says otherwise, and their recorded sub-nanomolar activities are flagged unverified, not used.

What did work should also be recorded. Target identification, ChEMBL matching and structure choice were all correct and reproducible (dinaciclib −8.27 in the pipeline run with non-isomeric SMILES, −8.09 in the benchmark with isomeric SMILES — a 0.18 kcal/mol stereochemistry/protocol wobble, well inside noise). After two wrong-target runs in this series, a correct-target run whose failure mode is subtler — similarity-ranked near-duplicates presented as leads, and a selectivity-blind score — is progress of a specific, limited kind.

### 3.3 Comparison with published work

No published Vina table for this exact set at 6Q4G was found in the sweep, so no numerical cross-check is claimed. The published structural record is consistent with dinaciclib occupying this pocket: CDK2–dinaciclib co-crystals exist at 1.7 Å (4KD1) and as the CDK2/cyclin E complex at 2.8 Å (5L2W) [5]. What the published record adds, and docking cannot, is the spectrum: at clinical exposures dinaciclib is broad-spectrum across CDKs while palbociclib is CDK4/6-restricted [5], and that spectrum, not pocket fit, tracks the clinical outcomes — approval for the selective drugs, phase 2 monotherapy failure for dinaciclib [6, 7].

## 4. Discussion

### 4.1 The reframe: the negative control is the result

Read as drug discovery, this benchmark says little: diverse actives and alvocidib fit the CDK2 pocket well, inside noise, for a target whose selective inhibitors are already in the clinic [2, 3]. Read as methods, it says something usable. A docking benchmark for a selectivity-driven programme must include a selectivity control — a compound that should score badly — and must report it when it does not. Here palbociclib scored second-best among the named drugs. Any pipeline that had docked only dinaciclib analogues (the pipeline's own top ranks) would have produced a clean, confident, meaningless table. The fix is mechanical: deduplicate stereoisomer records before ranking, cap similarity's weight so diverse scaffolds surface, and require one named negative/selectivity control per benchmark.

### 4.2 Why the "win" must not be over-read

CHEMBL3890528 at −9.47 kcal/mol is not a lead. It is 0.21 kcal/mol ahead of alvocidib, a decades-old pan-CDK compound that has never been approved, inside noise of palbociclib, which is not a CDK2 drug at all. Its recorded 1.08 nM activity is unverified for assay format. Docking is triage, not proof — and for CDK2, the triage question that matters (selective over CDK1/4/5/6/9, active in CCNE1-amplified or CDK4/6-resistant cells, tolerable) is one this protocol cannot even pose, because it docks one kinase, without cyclin, without ATP competition and without cells.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

No PAINS alerts were returned, but a CDK2 enzyme assay still needs aggregation and fluorescence-interference controls, and — decisively — a counter-screen panel across CDK1, CDK4, CDK5, CDK6 and CDK9 in the same format, because selectivity is the claim. Dinaciclib's history is the warning: potent against four CDKs at 1–4 nmol/L [4], broad at clinical exposure [5], myelosuppressive and ineffective as monotherapy in phase 2 [6, 7]. A single-kinase IC50 for any compound in §3.1 would repeat that mistake in miniature.

### 4.4 Testable hypotheses

1. In a single-format enzyme panel (CDK1, CDK2/cyclin E, CDK4, CDK5, CDK6, CDK9), palbociclib will inhibit CDK2 at least 100-fold more weakly than dinaciclib, confirming that its −9.04 docking score was pocket-fit noise with no pharmacology behind it. Measurement: IC50, one format, three replicates.
2. FragLite37 will show no CDK2 inhibition below 10 µM, confirming that a fragment matching dinaciclib's docking score (−8.10 versus −8.09) carries no nanomolar activity. Measurement: CDK2/cyclin E IC50 up to 10 µM.
3. The recorded ChEMBL activities for the four diverse actives (0.09–1.08 nM) will not reproduce; measured CDK2 values will be at least 10-fold weaker, and none will show 50-fold selectivity over CDK1 and CDK9. Measurement: independent IC50 determination across the panel against the recorded values.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Weeks 1–2: implement stereoisomer deduplication and a mandatory selectivity-control slot in the pipeline; re-run HP-223, HP-214 and this case as regression tests. Weeks 3–6: establish CDK2/cyclin E and counter-screen enzyme assays (commercial recombinant kinases if budget allows, otherwise a documented collaboration), validated with dinaciclib and palbociclib controls. Weeks 7–10: dose–response for the nine compounds in §3.1 across the six-kinase panel, three replicates, aggregation controls. Weeks 11–12: analysis against hypotheses 1–3 including nulls, with the docking-versus-IC50 Spearman correlation and confidence interval. Expected in advance: real dinaciclib-versus-palbociclib separation on CDK2, no fragment activity, recorded lead activities not reproducing, no selective lead. No clinical claim follows; that question belongs to the selective-inhibitor trials [2, 3].

## 5. Limitations

1. Docking only. No enzyme, cellular or animal data were generated.
2. Noise: the palbociclib–dinaciclib gap (0.95 kcal/mol) and every rank gap in §3.1 sit inside Vina error (±1–2 kcal/mol). No rank order among the top compounds is claimed; the claim is the control's failure to separate, which is a statement about the protocol.
3. One structure, cyclin-free and water-stripped: 6Q4G is monomeric CDK2 with a fragment bound [9]; no cyclin E/A, no ATP competition, no molecular dynamics or free-energy refinement. Dinaciclib co-crystals 4KD1 and 5L2W exist [5] and were not docked.
4. Recorded ChEMBL lead activities (0.09–1.08 nM) are at or below plausible assay floors and unverified; they are flagged, not used. Lead selection (pipeline ranks 6–9) is a convenience sample of four diverse scaffolds, not a systematic screen. FragLite37's SMILES was constructed from its deposited chemical name and formula-checked (C13H11N5O2), not taken from a curated database record.
5. The pipeline's similarity-ranking weakness is reported from this run; the root cause inside the ranking weights was not re-engineered here, only its effect and the deduplication/control fixes.
6. Literature limits: workspace digest ends 2026-11-14; later coverage is targeted checks only. Pakistan cancer figures are GLOBOCAN modelled estimates [1], not registry counts. The Islamic canon sweep found no classical work relevant to CDK pharmacology; the *maqasid* passage in §7 was read in translated excerpt in an earlier paper in this series, not a full critical edition, named here.
7. No Pakistan-specific data on CDK-inhibitor trial access, pricing or formulary status were collected; §7 recommends decision procedures, not purchases.

## 6. Conclusion

At the human CDK2 ATP site (6Q4G), dinaciclib scored −8.09 kcal/mol, trailing four diverse ChEMBL301 actives (−8.21 to −9.47), alvocidib (−9.26) and — decisively — palbociclib (−9.04), an approved CDK4/6 inhibitor included as a selectivity control, while the 269-Da co-crystal fragment FragLite37 matched it at −8.10. The pipeline's target chain was correct this time (P24941, CHEMBL301, 6Q4G); its ranking surfaced dinaciclib near-duplicates as leads, and its score cannot see the selectivity that separates the live CDK2 programme from dinaciclib's failed phase 2 monotherapy record. The next experiment is a six-kinase enzyme panel including the failed control, not a larger screen and not a clinical claim.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and provincial health departments.** Decision: whether dinaciclib or other pan-CDK inhibitors belong in Pakistani oncology formularies or trial priorities. **Exact change: spend nothing on dinaciclib procurement — it is approved nowhere, and its randomised phase 2 monotherapy trials were inferior to capecitabine in breast cancer [6] and inactive against erlotinib in lung cancer [7] — and direct funds to uninterrupted supply of approved breast-cancer therapy (including CDK4/6 inhibitors where indicated), pathology and biomarker testing, against an estimated 190,308 new cancer cases and 119,742 deaths in Pakistan in 2024 [1]; any future CDK2-inhibitor registration must require patient-level benefit in a randomised trial in a biomarker-defined population (for example CCNE1-amplified or post-CDK4/6-inhibitor disease), not docking scores or single-kinase potency.** Reversal condition: if a selective CDK2 inhibitor meets a prespecified primary endpoint in an adequately powered randomised trial at a deliverable price, reconsider with myelosuppression monitoring. **Decision-maker: university pharmacy departments (including SMBBMU) and anyone running automated docking pipelines.** Decision: reporting and validation standards. **Exact change: require every docking manuscript to state the ChEMBL target ID and its UniProt accession, to deduplicate stereoisomer records before ranking, and to include one named selectivity/negative control compound whose score is reported even when it embarrasses the table.** The Islamic principles behind both recommendations are *hifz al-nafs* (preservation of life) and *hifz al-mal* (preservation of property) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). CDK2 biology has no classical precedent and none is claimed; the principle governs the spending and reporting decisions, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No human contributors, no funding, and no laboratory work are claimed.

## References

1. International Agency for Research on Cancer. Pakistan — Global Cancer Observatory (GLOBOCAN 2024) fact sheet. gco.iarc.who.int/media/globocan/factsheets/populations/586-pakistan-fact-sheet.pdf.
2. Gerosa R, De Sanctis R, Jacobs F, Benvenuti C, Gaudio M, Saltalamacchia G, et al. Cyclin-dependent kinase 2 (CDK2) inhibitors and others novel CDK inhibitors (CDKi) in breast cancer: clinical trials, current impact, and future directions. Crit Rev Oncol Hematol. 2024;196:104324. doi:10.1016/j.critrevonc.2024.104324. PMID: 38462150.
3. Dietrich C, Trub A, Ahn A, Taylor M, Ambani K, Chan KT, et al. INX-315, a selective CDK2 inhibitor, induces cell cycle arrest and senescence in solid tumors. Cancer Discov. 2024;14(3):446–467. doi:10.1158/2159-8290.CD-23-0954. PMID: 38047585.
4. Parry D, Guzi T, Shanahan F, Davis N, Prabhavalkar D, Wiswell D, et al. Dinaciclib (SCH 727965), a novel and potent cyclin-dependent kinase inhibitor. Mol Cancer Ther. 2010;9(8):2344–2353. doi:10.1158/1535-7163.MCT-10-0324. PMID: 20663931.
5. Chen P, Lee NV, Hu W, Xu M, Ferre RA, Lam H, et al. Spectrum and degree of CDK drug interactions predicts clinical performance. Mol Cancer Ther. 2016;15(10):2273–2281. doi:10.1158/1535-7163.MCT-16-0300. PMID: 27496135.
6. Mita MM, Joy AA, Mita A, Sankhala K, Jou YM, Zhang D, et al. Randomized phase II trial of the cyclin-dependent kinase inhibitor dinaciclib (MK-7965) versus capecitabine in patients with advanced breast cancer. Clin Breast Cancer. 2014;14(3):169–176. doi:10.1016/j.clbc.2013.10.016. PMID: 24393852.
7. Stephenson JJ, Nemunaitis J, Joy AA, Martin JC, Jou YM, Zhang D, et al. Randomized phase 2 study of the cyclin-dependent kinase inhibitor dinaciclib (MK-7965) versus erlotinib in patients with non-small cell lung cancer. Lung Cancer. 2014;83(2):219–223. doi:10.1016/j.lungcan.2013.11.020. PMID: 24388167.
8. Kumar SK, LaPlant B, Chng WJ, Zonder J, Callander N, Fonseca R, et al. Dinaciclib, a novel CDK inhibitor, demonstrates encouraging single-agent activity in patients with relapsed multiple myeloma. Blood. 2015;125(3):443–448. doi:10.1182/blood-2014-05-573741. PMID: 25395429.
9. Wood DJ, Lopez-Fernandez JD, Knight LE, Al-Khawaldeh I, Gai C, Lin S, et al. FragLites — minimal, halogenated fragments displaying pharmacophore doublets. An efficient approach to druggability assessment and hit generation. J Med Chem. 2019;62(8):3741–3752. doi:10.1021/acs.jmedchem.9b00304. PMID: 30860382.
10. UniProt Consortium. P24941 · Cyclin-dependent kinase 2 (CDK2), Homo sapiens. Accessed 2026-12-20 via the pipeline run.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-236-2026-12-20-CORRECTED.json` (benchmark run, script `health-papers-agent/dock_hp236_correction.py`, log `hidden_files/dock-HP-236-2026-12-20-corrected.log`) and `hidden_files/dock-HP-236-2026-12-20.json` (pipeline run, log `hidden_files/dock-HP-236-2026-12-20.log`), preserved as audit evidence; no additional data were generated. Target: human CDK2, UniProt P24941, ChEMBL CHEMBL301 (verified live 2026-12-20, component accession P24941). Structure: PDB 6Q4G (0.98 Å, human CDK2 monomer + FragLite37 HJK A301, centre −0.67, −6.23, −25.36). Compounds: dinaciclib PubChem CID 46926350; alvocidib CID 5287969; seliciclib CID 160355; palbociclib CID 5330286; ChEMBL actives CHEMBL3890528, CHEMBL4446357, CHEMBL384304, CHEMBL1964259. Docking protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand.
