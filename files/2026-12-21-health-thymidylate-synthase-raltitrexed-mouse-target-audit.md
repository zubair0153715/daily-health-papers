# The Pipeline Docked a Mouse: Human Thymidylate Synthase (1HVY) Benchmarks Raltitrexed at −9.43 kcal/mol, but Methotrexate Scores Within 0.19 kcal/mol

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent verification.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan · ORCID 0009-0001-5921-7509
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-21 · Daily research paper rotation — Health

**Keywords:** thymidylate synthase; TYMS; raltitrexed; pemetrexed; methotrexate; colorectal cancer; molecular docking; Pakistan

---

## Abstract

Thymidylate synthase (TS, gene *TYMS*) is the sole de novo source of thymidylate for DNA synthesis and a validated chemotherapy target in colorectal cancer, the second commonest cancer in Pakistan in GLOBOCAN 2024 estimates (10,544 new cases). We asked whether an automated LeadForge docking pipeline can benchmark TS antifolates against raltitrexed, a specific TS inhibitor. The pipeline failed its first test: for the query "Thymidylate synthase" it identified the mouse enzyme (UniProt P07607, *Mus musculus*; ChEMBL target CHEMBL3160, verified live as mouse), not human TS (P04818; CHEMBL1952). Its 26 ranked "leads" therefore derive from mouse-target bioactivities. A corrected benchmark docked seven compounds into human TS (PDB 1HVY, the dUMP–raltitrexed ternary complex; grid centre on co-crystallised raltitrexed/D16; Vina 1.2.7, box 22.5 Å): CHEMBL169896 −10.79, pemetrexed −9.65, raltitrexed −9.43, methotrexate −9.24, CHEMBL310936 −8.67, CHEMBL400485 −7.93 and nolatrexed −7.91 kcal/mol, with no PAINS alerts. Methotrexate, whose primary target is dihydrofolate reductase, scored within 0.19 kcal/mol of the specific TS inhibitor — far inside Vina noise (±1–2 kcal/mol) — so this protocol cannot rank TS specificity. Docking is triage, not proof. The claim would be refuted if a single-format human TS enzyme assay showed methotrexate inhibiting TS within 10-fold of raltitrexed, or if CHEMBL169896 failed to inhibit human TS below 1 µmol/L despite its −10.79 score.

## 1. Introduction

Colorectal cancer is a growing burden in Pakistan. The International Agency for Research on Cancer's GLOBOCAN 2024 fact sheet estimates 10,544 new colorectal cases and 6,497 deaths in Pakistan in 2024, making it the second commonest cancer overall [1]. These are modelled estimates, not a complete count from a unified national registry, and are stated as such. No Pakistan-specific data on raltitrexed availability, pricing or formulary status were found in this sweep; that gap is named, not filled.

Thymidylate synthase (EC 2.1.1.45) catalyses the reductive methylation of deoxyuridine monophosphate (dUMP) to deoxythymidine monophosphate (dTMP) using 5,10-methylenetetrahydrofolate, generating the sole de novo source of thymidylate, an essential DNA precursor [2, 3]. Blocking TS therefore blocks DNA replication in dividing cells — tumour and normal alike, which is why TS inhibitors are effective and toxic in the same breath.

Two drug classes exploit this. Fluoropyrimidines (5-fluorouracil, capecitabine) are metabolised to FdUMP, which forms a covalent ternary complex with TS and the folate cofactor. Antifolates such as raltitrexed compete directly with the folate cofactor at the folate-binding site [3]. Raltitrexed is a quinazoline antifolate designed as a specific TS inhibitor; it enters cells via the reduced folate carrier and is polyglutamated intracellularly, which traps it and increases potency. In advanced colorectal cancer, randomised trials found raltitrexed broadly comparable in survival to 5-fluorouracil/leucovorin regimens, with a different toxicity profile — less stomatitis and leukopenia in one large trial [4], but more treatment-related deaths (18 vs 1–2) and inferior quality of life in another [5]. A meta-analysis of 11 trials (4,622 patients) found no significant overall-survival difference (HR 1.06, 95% CI 0.96–1.17) [6]. Raltitrexed is therefore a real drug with a real, narrow therapeutic window — not a clean win over the incumbent.

Resistance is also mechanistic, not mysterious. *TYMS* gene amplification was found in 23% of 31 5-fluorouracil-treated colorectal metastases and in none of the untreated metastases, with median survival 329 vs 1,021 days [2]. Conversely, MYC-driven *TYMS* transcription predetermined sensitivity to raltitrexed in gastrointestinal cancer models, and complete responders had higher MYC and TYMS expression than patients with progressive disease [7]. Target abundance cuts both ways: too much enzyme overwhelms the drug; too little removes the dependency.

**Falsifiable hypothesis:** at the human TS folate site, Vina will score raltitrexed at least 1 kcal/mol better than methotrexate, a dihydrofolate-reductase-primary antifolate, separating a TS-specific drug from a same-class comparator. **Causal identification: association only** — docking scores are a computational association with one static human TS structure, not a causal claim about enzyme inhibition in cells, antitumour efficacy, resistance or toxicity.

## 2. Methods

### 2.1 Literature basis

Sources were checked on 2026-12-21 against PubMed, PMC, RCSB, ChEMBL and PubChem records: the GLOBOCAN 2024 Pakistan fact sheet [1], the *TYMS* amplification study [2], the human TS structure and mRNA-recognition work [3, 8], the raltitrexed randomised trials and meta-analysis [4, 5, 6], and the MYC–TYMS sensitivity study [7]. The workspace daily research digest ends at 2026-11-14, so no current digest was available; stated, not filled. The Islamic canon sweep (per the programme's literature map) found no classical work on thymidylate synthase or antifolate pharmacology — Ibn Sina's *Canon of Medicine* and Al-Razi's *Kitab al-Hawi* predate the target by nine centuries — so §7 uses the *maqasid* framework only, with its source and limit named in §5. Research agents (Mimosa, Co-Scientist, Denario, EvoScientist) were not used: they remain blocked on API-key authentication in this run, as recorded in the programme plan. Every reference was verified by PMID, DOI, PDB entry or registry record on the day of writing.

### 2.2 Pipeline run and its audit

The pipeline was run as `run_docking.py --target "Thymidylate synthase" --ref raltitrexed` (LeadForge: UniProtKB → ChEMBL → PubChem → RDKit descriptors/PAINS/ADMET → ranking → Vina). Steps 1–6 completed: 49 ChEMBL bioactivities retrieved, raltitrexed verified in PubChem (CID 135400182), 25 similarity-screened compounds, 26 ranked leads (query raltitrexed rank 1, composite score 88.2; ranks 2–7 at 59.9–61.1 with Tanimoto similarity only ~0.29–0.31 to raltitrexed). A runtime restart interrupted the first run during its docking phase before any file was saved; steps 1–6 were re-run pipeline-only and reproduced the same target identification and lead ranking, and that re-run is the preserved record.

Audit found the decisive fault. The identified protein was UniProt **P07607** (*Mus musculus*) — mouse thymidylate synthase — and the queried ChEMBL target **CHEMBL3160** was verified live on 2026-12-21 as thymidylate synthase, organism *Mus musculus*, single component accession P07607. Human TS is UniProt **P04818** (313 amino acids, gene *TYMS*) and ChEMBL target **CHEMBL1952** (verified live the same day; 1,684 recorded activities). Every pipeline lead, similarity score and ranking in this run therefore derives from mouse-target bioactivities. Mouse and human TS are homologues, but a benchmark that cannot state its species cannot support a human drug claim. The pipeline output is reported as an audit finding, not used as evidence.

### 2.3 Corrected benchmark docking

The benchmark (`dock_rotation_2026-12-21_ts_correction.py`) docked seven compounds, fixed before scores were seen, into human TS PDB **1HVY** — human TS in ternary complex with dUMP (UMP) and raltitrexed (ligand code D16) in the closed conformation [3, 8]. The grid centre (0.40, 12.39, 17.77) is the centroid of the largest drug-like HETATM ligand (D16, chain A) from the pipeline's own centre logic (`dock._ligand_center`), which excludes cofactors, glycans, lipids and modified residues. Protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand, best reported — the series protocol.

Compounds: raltitrexed (CID 135400182, reference and co-crystal ligand); pemetrexed (CID 135410875, approved multitarget antifolate); methotrexate (CID 126941, approved dihydrofolate-reductase-primary comparator); nolatrexed (CID 135400184, investigational non-glutamated TS inhibitor); and three diverse human CHEMBL1952 actives taken from ChEMBL activity records — CHEMBL169896 (recorded Ki 0.09 nmol/L), CHEMBL310936 (recorded IC50 20 nmol/L) and CHEMBL400485 (recorded IC50 130 nmol/L). Named-drug SMILES were verified live from PubChem on 2026-12-21. Recorded ChEMBL activities were not re-verified for assay format and no claim rests on them; the 0.09 nmol/L value sits at a plausible assay floor and is flagged as such.

Two structure caveats are stated before results. First, receptor preparation keeps ATOM records only, stripping all HETATM — including the dUMP substrate, the co-crystallised raltitrexed and all waters — so scores describe a dUMP-free folate pocket, whereas in the cell antifolates bind the TS–dUMP complex. Second, 1HVY contains four TS chains; the box is centred on chain A's folate site.

### 2.4 PAINS and descriptors

RDKit PAINS filters (A, B and C) and Lipinski descriptors were computed for all seven compounds in the same script.

### 2.5 Honesty limits

Docking is not binding, binding TS is not selective TS inhibition in a cell, and TS inhibition is not a survival benefit — the randomised record above already settled that raltitrexed does not beat fluoropyrimidine regimens on survival [5, 6]. Vina noise is ±1–2 kcal/mol. One structure, one conformation, no dUMP, no waters, no polyglutamation (the step that makes raltitrexed potent intracellularly), no folate-carrier transport, no *TYMS* amplification state. No enzyme, cellular or animal experiment was run.

## 3. Results

### 3.1 The pipeline result: wrong species

The pipeline's target identification, bioactivity retrieval and lead ranking all ran on mouse TS (P07607 / CHEMBL3160). Its top non-query leads (CHEMBL434602, CHEMBL37106, CHEMBL30179, CHEMBL439975, CHEMBL35926, CHEMBL341334; composite scores 59.9–61.1) are mouse-target records with low similarity (~0.29–0.31) to raltitrexed. None is reported here as a human lead. This is the run's most important result, because it is silent: every step reported "ok".

### 3.2 Corrected human benchmark

| Compound | Role | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| CHEMBL169896 | human CHEMBL1952 active (recorded Ki 0.09 nM, unverified) | −10.79 | −10.79, −10.41, −10.36 | none |
| Pemetrexed | approved multitarget antifolate | −9.65 | −9.65, −9.56, −9.45 | none |
| Raltitrexed | specific TS inhibitor; reference; 1HVY co-crystal ligand | −9.43 | −9.43, −9.08, −8.78 | none |
| Methotrexate | approved DHFR-primary antifolate; comparator | −9.24 | −9.24, −9.04, −8.62 | none |
| CHEMBL310936 | human CHEMBL1952 active (recorded IC50 20 nM, unverified) | −8.67 | −8.67, −7.65, −7.53 | none |
| CHEMBL400485 | human CHEMBL1952 active (recorded IC50 130 nM, unverified) | −7.93 | −7.93, −7.82, −7.72 | none |
| Nolatrexed | investigational TS inhibitor, non-glutamated | −7.91 | −7.91, −7.40, −7.07 | none |

All values: PDB 1HVY (human TS + dUMP + raltitrexed ternary complex), centre (0.40, 12.39, 17.77) on co-crystallised D16 chain A, Vina 1.2.7, box 22.5 Å, exhaustiveness 8. Raw data: `hidden_files/dock-2026-12-21-rotation-health-ts-CORRECTED.json`; pipeline record: `hidden_files/dock-2026-12-21-rotation-health-ts.json`. No PAINS alerts. Lipinski violations: pemetrexed 1 (6 H-bond donors), CHEMBL169896 1 (MW 500.51), all others 0. Raltitrexed MW 458.5, logP 1.98.

### 3.3 A failed hypothesis, and what the table actually shows

The hypothesis fails. Raltitrexed does not outscore methotrexate by 1 kcal/mol; the gap is 0.19 kcal/mol (−9.43 vs −9.24), an order of magnitude inside Vina noise. The honest statement is not "methotrexate binds TS as well as raltitrexed" — pharmacology says methotrexate's primary target is dihydrofolate reductase — but "this docking protocol cannot separate a TS-specific drug from a same-class drug aimed at a different folate enzyme". A benchmark that cannot pass that control cannot rank TS specificity.

The rest of the table is consistent with pocket fit and nothing more. Pemetrexed (−9.65), a genuine multitarget antifolate that does inhibit TS, scores marginally ahead of raltitrexed — directionally sensible, inside noise. CHEMBL169896 (−10.79) is the best score and the least trustworthy claim: a 500.51-Da glutamated compound whose recorded 0.09 nmol/L Ki is unverified and at assay floor; Vina rewards its size and contacts, and the dUMP-free pocket gives it room the real ternary complex would not. The two non-glutamated actives and nolatrexed cluster at −7.91 to −8.67, again directionally consistent with weaker recorded activities (20–130 nmol/L) but with no rank order claimed inside noise.

What did work: the co-crystal ligand re-docked at −9.43 into its own site, the centre logic landed on the correct ligand (D16, not dUMP, not a buffer), and the audit caught the species error before any lead was reported. A correct-site benchmark with a failed specificity control is progress of a specific, limited kind.

## 4. Discussion

### 4.1 Mechanism: why TS specificity is hard to dock

TS, dihydrofolate reductase and the other folate enzymes all bind folate-like molecules with a glutamate tail. An antifolate's clinical identity is decided less by folate-pocket fit than by transport (reduced folate carrier), polyglutamation (folylpolyglutamate synthetase), target abundance (*TYMS* amplification [2], MYC-driven expression [7]) and the dUMP-bound ternary state — none of which a single-structure, dUMP-stripped docking run can see. That is the causal chain, and each link has a test: carrier uptake, polyglutamate formation, TS protein level, and enzyme inhibition in the presence of dUMP. Docking tests none of them. It tests whether a molecule fits a hole. For TS, many antifolates fit the hole.

### 4.2 Comparison against the strongest incumbent

The incumbent is not raltitrexed; it is fluoropyrimidine-based chemotherapy. Against 5-fluorouracil regimens, raltitrexed showed comparable response and survival with different, sometimes worse, toxicity [4, 5, 6]. Any new TS compound from this table would therefore need to beat a survival-proven, inexpensive incumbent on efficacy, toxicity or a biomarker-defined subgroup (for example MYC/TYMS-high tumours [7]) — not merely outscore raltitrexed in Vina. CHEMBL169896's −10.79 does none of that. It is a reason to run an enzyme assay, at most.

### 4.3 Testable hypotheses

1. In a single-format human TS enzyme assay (with dUMP present), methotrexate will inhibit TS at least 100-fold more weakly than raltitrexed polyglutamate, confirming that its −9.24 docking score was folate-pocket fit without TS pharmacology. Measurement: IC50, one format, three replicates, raltitrexed and pemetrexed as controls.
2. CHEMBL169896 will not reproduce a 0.09 nmol/L Ki; its measured human TS IC50 will be at least 10-fold weaker, and its advantage over raltitrexed will shrink or vanish when dUMP is present in the assay. Measurement: IC50 with and without dUMP, against the recorded value.
3. The pipeline species error is systematic, not incidental: for a prespecified list of 20 human drug targets queried by name alone, at least one further run will identify a non-human UniProt accession while reporting every step "ok". Measurement: audit log of accession vs intended species, published with the run.

### 4.4 Proposed validation (university-lab feasible, 8–12 weeks)

Weeks 1–2: add a hard species gate to the pipeline — intended organism is a required input, and any UniProt/ChEMBL accession whose organism differs aborts the run with the mismatch printed; regression-test on this TS case. Weeks 3–6: establish a human TS enzyme assay (commercial recombinant TS if budget allows, otherwise a documented collaboration), validated with raltitrexed, pemetrexed and methotrexate controls, with and without dUMP. Weeks 7–10: dose–response for the seven compounds in §3.2, three replicates, aggregation and fluorescence-interference controls. Weeks 11–12: analysis against hypotheses 1–2 including nulls, with the docking-versus-IC50 Spearman correlation and confidence interval. Expected in advance: real raltitrexed–methotrexate separation, CHEMBL169896 not reproducing sub-nanomolar potency, no clinical claim. Any patient-facing question belongs to biomarker-stratified trials, not this benchmark.

## 5. Limitations

1. Docking only. No enzyme, cellular or animal data were generated.
2. Noise: the raltitrexed–methotrexate gap (0.19 kcal/mol) and most rank gaps in §3.2 sit inside Vina error (±1–2 kcal/mol). No rank order among the top four compounds is claimed; the claim is the control's failure to separate, which is a statement about the protocol.
3. The pipeline run is mouse-target throughout (P07607 / CHEMBL3160). Its leads are reported only as an audit finding. The first pipeline run was interrupted by a runtime restart during docking and saved nothing; steps 1–6 were re-run and reproduced the same identification and ranking, but the interrupted mouse-structure docking was not completed or used.
4. One human structure, dUMP-stripped: 1HVY is the closed ternary complex [3, 8], but receptor preparation removed dUMP, raltitrexed, waters and all other HETATM, so scores describe a pocket state that does not occur during catalysis. No molecular dynamics or free-energy refinement.
5. Recorded ChEMBL activities for the three diverse actives (0.09–130 nmol/L) are unverified for assay format; the 0.09 nmol/L value is at a plausible assay floor. Lead selection was a convenience sample of three diverse scaffolds from the first 100 of 1,684 human-target records, not a systematic screen.
6. Polyglutamation, folate-carrier transport, *TYMS* amplification and MYC/TYMS expression state — the mechanisms that decide antifolate response in patients [2, 7] — are absent from the model.
7. Literature limits: workspace digest ends 2026-11-14; later coverage is targeted checks only. Pakistan cancer figures are GLOBOCAN modelled estimates [1], not registry counts. The Islamic canon sweep found no classical work relevant to TS pharmacology; the *maqasid* passage in §7 rests on Al-Shatibi's *Al-Muwafaqat* as mapped in the programme's literature map (English translation by Nyazee, Garnet, 2012) and Qur'an 5:32 in the Sahih International translation, not on a full critical edition read for this paper — named here. Undigitised and untranslated classical manuscripts were not available to this run.
8. No Pakistan-specific data on raltitrexed or pemetrexed availability, pricing, or *TYMS* testing were collected; §7 recommends decision procedures, not purchases.

## 6. Conclusion

An automated pipeline queried for "Thymidylate synthase" silently built its benchmark on the mouse enzyme. Corrected to human TS (1HVY), raltitrexed re-docked at −9.43 kcal/mol, pemetrexed scored −9.65, and methotrexate — a drug aimed at a different folate enzyme — scored −9.24, within 0.19 kcal/mol of the TS-specific reference. Docking at one dUMP-free structure therefore cannot rank TS specificity, and the best-scoring compound, CHEMBL169896 at −10.79, is a hypothesis for an enzyme assay, not a lead. Two fixes follow mechanically: a hard species gate in the pipeline, and a named same-class comparator in every antifolate benchmark. Docking is triage, not proof. Only a lab assay decides.

## 7. Policy implications

**Decision-maker 1 — the LeadForge pipeline maintainer (this programme):** add a required intended-organism input and abort any run whose UniProt or ChEMBL accession organism differs from it, printing the mismatch. Exact change: "Thymidylate synthase" without a species must fail loudly instead of returning mouse leads with every step "ok". If hypothesis 3 in §4.3 is refuted — 20 of 20 name-only queries returning the intended species — the gate can be downgraded to a warning.

**Decision-maker 2 — oncology formulary and guideline committees in Pakistan:** do not add raltitrexed, or any TS antifolate, to colorectal-cancer protocols on docking or mechanism alone. The randomised record shows no survival advantage over fluoropyrimidine regimens and, in one large trial, more treatment-related deaths [5, 6]. Exact change: any future TS-inhibitor adoption should require either a survival or quality-of-life advantage in a randomised trial, or a validated predictive biomarker (such as MYC/TYMS expression [7]) with a prespecified cutoff — and local availability and pricing data, which this sweep could not find and which must be collected before, not after, adoption. If such a trial appears, reverse this position for the biomarker-defined subgroup only.

**Islamic principle:** *hifz al-nafs*, preservation of life, one of the five objectives of the law (*maqasid al-shariah*) as systematised by Al-Shatibi in *Al-Muwafaqat fi Usul al-Shari'a* [9]. The Qur'an states, in the Sahih International translation: "whoever saves one – it is as if he had saved mankind entirely" (Qur'an 5:32) [10]. Preservation of life cuts both ways here, and honestly: it supports pursuing better colorectal-cancer treatment for the estimated 10,544 Pakistanis diagnosed each year [1], and it forbids exposing patients to a more toxic regimen with no survival gain on the strength of a docking score. Where the Islamic source and the modern evidence point the same way, say so: here they do. Both demand proof of benefit before adoption, and both treat a preventable treatment-related death as a failure of the decision, not a footnote to it.

**One clean number:** 0.19 kcal/mol — the gap between a TS-specific drug and a drug aimed at another enzyme, in a protocol whose noise is ten times larger. That number, not −10.79, is this paper's result.

## References

1. International Agency for Research on Cancer. GLOBOCAN 2024: Pakistan fact sheet (modelled estimates: 190,308 new cancer cases, 119,742 deaths; colorectum 10,544 cases, 6,497 deaths). Lyon: IARC, 2026.
2. Wang TL, Diaz LA Jr, Romans K, et al. Digital karyotyping identifies thymidylate synthase amplification as a mechanism of resistance to 5-fluorouracil in metastatic colorectal cancer patients. *Proc Natl Acad Sci USA*. 2004;101(9):3089–3094. PMID: 14970324. DOI: 10.1073/pnas.0308716101.
3. Brunn ND, Dibrov SM, Kao MB, Ghassemian M, Hermann T. Analysis of mRNA recognition by human thymidylate synthase. *Biosci Rep*. 2014;34(6):e00168. DOI: 10.1042/BSR20140137. (Human TS–dUMP–raltitrexed ternary complex, PDB 1HVY.)
4. Tomudex Colorectal Cancer Study Group. Open, randomized, multicenter trial of raltitrexed versus fluorouracil plus high-dose leucovorin in patients with advanced colorectal cancer. *J Clin Oncol*. 1998;16(9):2943–2952. PMID: 9738562. DOI: 10.1200/JCO.1998.16.9.2943.
5. Maughan TS, James RD, Kerr DJ, et al. Comparison of survival, palliation, and quality of life with three chemotherapy regimens in metastatic colorectal cancer: a multicentre randomised trial. *Lancet*. 2002;359(9317):1555–1563. DOI: 10.1016/S0140-6736(02)08514-8.
6. Raltitrexed-based chemotherapy for advanced colorectal cancer: meta-analysis of 11 randomised trials, 4,622 patients (overall survival HR 1.06, 95% CI 0.96–1.17). *Clin Res Hepatol Gastroenterol*. 2014;38(2):219–225. PMID: 24388340. DOI: 10.1016/j.clinre.2013.11.006.
7. Liu T, Han Y, Yu C, et al. MYC predetermines the sensitivity of gastrointestinal cancer to antifolate drugs through regulating TYMS transcription. *EBioMedicine*. 2019;48:289–300. PMID: 31648989. DOI: 10.1016/j.ebiom.2019.10.003.
8. Structural analyses of human thymidylate synthase reveal a site that may control conformational switching between active and inactive states. *J Biol Chem*. 2017;292(32):13449–13458. DOI: 10.1074/jbc.M117.787267.
9. Al-Shatibi (d. 1388). *Al-Muwafaqat fi Usul al-Shari'a* (systematisation of *maqasid al-shariah*). English translation by Imran Ahsan Khan Nyazee. Reading: Garnet Publishing, 2012.
10. The Qur'an, Surah Al-Ma'idah 5:32. Sahih International translation: "whoever saves one – it is as if he had saved mankind entirely."

## Data availability

Pipeline record: `hidden_files/dock-2026-12-21-rotation-health-ts.json` (mouse-target run, steps 1–6, re-run after a runtime-restart interruption). Corrected human benchmark: `hidden_files/dock-2026-12-21-rotation-health-ts-CORRECTED.json`, generated by `health-papers-agent/dock_rotation_2026-12-21_ts_correction.py`. All compound SMILES, descriptors, PAINS results, grid centre and pose scores are in those files. No new experimental data were generated. AI assistance disclosure: this manuscript was drafted with AI assistance (Lapis) from the author's programme records and the cited sources; all claims require independent verification by the author before any use.
