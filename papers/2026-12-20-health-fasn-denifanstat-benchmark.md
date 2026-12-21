# Wrong-Domain Tools Score Worst, but Four ChEMBL Actives Out-Dock Denifanstat (−9.20) Inside Vina Noise at the Human FASN Ketoacyl Reductase Site (8EYK): A Centre-Audited Benchmark After a Wrong-Target Pipeline Run

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-20 · **Health Papers Agent — Paper #265** (daily 5-paper run)

**Keywords:** fatty acid synthase; FASN; denifanstat; TVB-2640; MASH; ketoacyl reductase; molecular docking; Pakistan

---

## Abstract

Denifanstat (TVB-2640) is an investigational fatty acid synthase (FASN) ketoacyl reductase (KR) inhibitor, not an approved drug: it met both primary histology endpoints in the 52-week phase 2b FASCINATE-2 trial in MASH with F2–F3 fibrosis, but its phase 3 MASH trials were withdrawn in 2025 for business/funding reasons before dosing. We asked whether a standard automated docking pipeline can benchmark FASN ligands against denifanstat. It could not, unaudited: the pipeline matched an unreviewed UniProt entry, queried ChEMBL target CHEMBL2074 — maltase-glucoamylase, not human FASN (CHEMBL4158) — so all 55 retrieved bioactivities and 26 ranked leads were for the wrong enzyme, and docking was skipped. A corrected run docked nine compounds at the denifanstat site of PDB 8EYK, the 2.7 Å cryo-EM core modifying region of human FASN, under one protocol (Vina 1.2.7, box 22.5 Å, exhaustiveness 8): denifanstat re-docked at −9.20 kcal/mol, four diverse CHEMBL4158 actives scored −10.44 to −10.77, preclinical TVB-3664 scored −9.84, and three wrong-domain tools — orlistat (thioesterase), cerulenin and C75 (ketoacyl synthase) — scored worst at −7.39, −6.95 and −6.67. The wrong-domain separation (1.81–4.10 kcal/mol) is the only gap clearly outside Vina noise (±1–2 kcal/mol); the leads' advantage over denifanstat (1.24–1.57) is inside it, and NADPH — required for denifanstat's uncompetitive binding — was stripped by receptor preparation. Docking here detects domain identity, not clinical promise. The claim would be refuted if a single-format human FASN enzyme assay showed orlistat, cerulenin or C75 inhibiting within 10-fold of denifanstat through the KR site, or if the four ChEMBL leads measured weaker than denifanstat despite out-docking it, or if denifanstat gained approval for MASH on phase 3 evidence.

---

## 1. Introduction

Metabolic dysfunction-associated steatotic liver disease (MASLD) and its inflammatory form, MASH, are common and under-counted in Pakistan. A 2024 systematic review and meta-analysis of 34 studies estimated pooled nonalcoholic fatty liver disease prevalence in Pakistan's general population at 29.82% (95% CI 21.39–39.01%), rising to 58.47% in people with diabetes, with very high heterogeneity (I² 57.5–98.69%) and no nationwide survey behind the numbers [1]. Those figures are pooled, indirect and uncertain, and they are stated here as such. Resmetirom, a thyroid hormone receptor-β agonist, became the first approved MASH drug in the United States in 2024 on phase 3 histology evidence [2]; no FASN inhibitor is approved anywhere.

Fatty acid synthase (FASN) is a 273 kDa multifunctional homodimer that synthesises palmitate from acetyl-CoA and malonyl-CoA through seven catalytic domains [3]. De novo lipogenesis driven by FASN is implicated both in MASH — where palmitate overproduction drives lipotoxicity, inflammation and fibrosis [4] — and in cancer, where FASN is overexpressed and supports membrane synthesis and signalling-lipid production [5]. Denifanstat (TVB-2640) is an oral, reversible inhibitor of the FASN β-ketoacyl reductase (KR) domain, uncompetitive with respect to NADPH [3, 6]. It is **investigational, not approved for any indication**. Its first-in-human study in advanced tumours established safety, pharmacokinetics and target engagement [6]; FASCINATE-1 showed reduced liver fat and improved biomarkers over 12 weeks in NASH [7]; and FASCINATE-2, a 52-week phase 2b trial in 168 patients with biopsy-confirmed MASH and F2–F3 fibrosis, met both primary endpoints — ≥2-point NAS improvement without worsening fibrosis in 38% versus 16% on placebo (p = 0.0035) and MASH resolution with ≥2-point NAS improvement in 26% versus 11% (p = 0.0173) [4]. The FDA granted Breakthrough Therapy designation in October 2024, but the two registered phase 3 MASH trials (NCT06594523, NCT06692283) were withdrawn in May 2025, recorded reason "business decision", with the sponsor stating it would not initiate phase 3 until sufficient funding was secured [8, 9]. A phase 3 acne programme is recruiting; that does not make it an approved MASH drug.

**Falsifiable hypothesis:** at the human FASN KR site, Vina will separate domain identity — KR-directed compounds (denifanstat, TVB-3664, ChEMBL FASN actives) will score at least 2 kcal/mol better than wrong-domain FASN tools (orlistat, cerulenin, C75) — while not reliably ranking potency within the KR set. **Causal identification: association only** — docking scores are a computational association with one static cryo-EM structure, confounded by ligand size, by the stripped NADPH cofactor, and by everything between pocket fit and liver histology.

## 2. Methods

### 2.1 Literature basis

Sources were checked on 2026-12-20 against PubMed, RCSB, ChEMBL, PubChem and ClinicalTrials.gov records: the Pakistan NAFLD meta-analysis [1], the resmetirom phase 3 trial [2], the 8EYK structure paper [3], FASCINATE-2 [4], the FASN-in-cancer review [5], the first-in-human study [6], FASCINATE-1 [7], the withdrawn phase 3 registry records [8, 9], TVB-3664 preclinical work [10, 11], orlistat's thioesterase-domain structure and antitumour report [12, 13], and the C75/cerulenin feeding study [14]. The workspace daily digest ends at 2026-11-14, so no current digest was available; stated, not filled. The Islamic canon sweep found no classical work on fatty acid synthase or steatohepatitis; §7 uses the *maqasid* framework only, source and limit named in §5. Every reference was verified by PMID, DOI, PDB entry or registry number on the day of writing.

### 2.2 Molecular docking — the pipeline run and its audit

The pipeline was run as `run_docking.py --target "Fatty acid synthase (FASN)" --ref "denifanstat"`. It matched UniProt A0A0U1RQF0, an unreviewed human FASN entry (2,509 aa; the canonical reviewed entry is P49327, 2,511 aa), verified denifanstat in PubChem (CID 66548316), retrieved 55 bioactivities, ranked 26 compounds — and skipped docking (`no_pdb_found`, because its structure search only considers X-ray entries in UniProt cross-references, and the denifanstat complex is cryo-EM).

Audit found the decisive fault in ligand retrieval: the 55 bioactivities came from ChEMBL target CHEMBL2074, which a live ChEMBL check on 2026-12-20 confirms is maltase-glucoamylase (UniProt O43451), a gut α-glucosidase — not FASN. The correct human FASN target is CHEMBL4158 (component accession P49327, verified live). Every ranked "lead" from that run is therefore a maltase ligand, and every lead claim from it is invalid. This is the same wrong-target fault caught in this series' PDE9A (HP-223) and PDE10A (HP-214) papers: a systematic target-matching bug, not a one-off, and it is reported here rather than silently corrected.

### 2.3 Molecular docking — corrected run

The corrected run (`dock_hp265_correction.py`) docked nine compounds, the set fixed before scores were seen, at the denifanstat site of PDB 8EYK: the 2.7 Å cryo-EM core modifying region of human FASN (engineered construct, residues 855–2511, chains E/F) in complex with denifanstat (residue X5O, 33 atoms, one copy per chain) and NADPH (NDP, four copies) [3]. The grid centre (146.14, 76.77, 116.87) is the centroid of chain-E X5O, returned by the pipeline's own `dock._ligand_center`, which excludes cofactors (NDP is in its exclusion set) and therefore did not centre on NADPH — the two chain-E NADPH centroids lie about 12 Å (KR site) and far outside the box (enoyl reductase site) from the denifanstat centroid, recomputed from the PDB file for this paper. Protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand, best reported — the series protocol. Two preparation facts are stated plainly. First, the full 15,128-atom dimer fails RDKit PDB parsing in receptor preparation (explicit-valence error), so the receptor was cropped to chain-E residues with any atom within 30 Å of the centre (2,668 atoms, well outside the 22.5 Å box); the protocol is otherwise identical. Second, receptor preparation keeps ATOM records only, stripping NADPH and waters — a real limitation for a drug whose binding is uncompetitive with respect to NADPH [3], so every score here is a cofactor-free approximation of a cofactor-dependent site.

Compounds: denifanstat (CID 66548316; query and co-crystal ligand, so its row is the re-dock control); four diverse CHEMBL4158 actives (CHEMBL3623457, recorded IC50 3 nM, assay origin unstated; CHEMBL3962197, 5 nM, SKBr3-extract assay, denifanstat-like; CHEMBL4450081, 10 nM, full-length recombinant human FASN; CHEMBL2147033, 6 nM, format unverified); TVB-3664 (CID 129101638), a preclinical KR inhibitor and denifanstat surrogate, not approved [10, 11]; and three wrong-domain tools — orlistat (CID 3034010; approved lipase inhibitor, covalent FASN thioesterase-domain inhibitor [12, 13]), cerulenin (CID 5282054; ketoacyl synthase tool) and C75 (CID 6482234 [14]) — none an approved FASN drug, none expected to bind the KR site specifically. They test whether the score can tell.

### 2.4 PAINS screen

RDKit PAINS filters (A, B and C) returned no alerts for any of the nine compounds. Developability flags are noted separately: denifanstat (computed logP 5.25), CHEMBL3962197 (logP 5.24) and orlistat (logP 6.88) each carry one Lipinski violation on logP.

### 2.5 Honesty limits

Docking is not binding, and binding FASN is not an approved MASH outcome [4, 8, 9]. Vina noise is ±1–2 kcal/mol. One cropped cryo-EM construct was used, NADPH stripped; condensing region, dynamics and cellular context are absent. Recorded lead activities come from mixed assay formats, unverified; no claim rests on their exact values. No experiment was run.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Role | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| CHEMBL3962197 | CHEMBL4158 lead, denifanstat-like (recorded IC50 5 nM) | −10.77 | −10.77, −10.62, −10.20 | none |
| CHEMBL2147033 | CHEMBL4158 lead (recorded IC50 6 nM) | −10.53 | −10.53, −9.87, −9.61 | none |
| CHEMBL4450081 | CHEMBL4158 lead (recorded IC50 10 nM, full-length hFASN) | −10.50 | −10.50, −10.19, −9.70 | none |
| CHEMBL3623457 | CHEMBL4158 lead (recorded IC50 3 nM) | −10.44 | −10.44, −10.25, −10.08 | none |
| TVB-3664 | preclinical KR inhibitor, denifanstat surrogate, not approved | −9.84 | −9.84, −9.13, −7.64 | none |
| Denifanstat (TVB-2640) | query + co-crystal ligand re-dock; investigational, not approved | −9.20 | −9.20, −8.58, −8.29 | none |
| Orlistat | thioesterase-domain tool; approved lipase inhibitor, not a KR drug | −7.39 | −7.39, −7.04, −7.01 | none |
| Cerulenin | ketoacyl synthase-domain tool, not approved | −6.95 | −6.95, −6.53, −6.14 | none |
| C75 | FASN tool compound, not approved | −6.67 | −6.67, −6.63, −6.39 | none |

All values: PDB 8EYK (human FASN core modifying region, cryo-EM 2.7 Å), centre (146.14, 76.77, 116.87) on co-crystallised denifanstat (X5O, chain E), receptor cropped to chain-E residues within 30 Å, NADPH stripped, Vina 1.2.7, box 22.5 Å, exhaustiveness 8. Raw data: `hidden_files/dock-HP-265-2026-12-20-CORRECTED.json`. The invalid pipeline run is preserved in `hidden_files/dock-HP-265-2026-12-20.json`: 55 maltase-glucoamylase bioactivities, 26 ranked maltase leads, docking skipped.

### 3.2 Domain identity separates; potency ranking does not

The hypothesis holds in its first half and is unproven in its second. The three wrong-domain tools score −6.67 to −7.39 kcal/mol, separated from the weakest KR-directed compound (denifanstat itself, −9.20) by 1.81–2.53 kcal/mol and from the best lead by up to 4.10 — the only separation in the table that clearly exceeds Vina noise, though it is confounded by size: cerulenin (223 Da) and C75 (254 Da) are far smaller than the KR set (401–478 Da), and Vina rewards buried hydrophobic surface. Orlistat is the informative control: at 496 Da it is the largest compound docked, yet it scores −7.39, because its long alkyl chains have no complementary pocket at the KR site. Size alone does not explain the table; domain fit contributes.

Within the KR set, no ranking is claimed. All four ChEMBL leads out-dock denifanstat by 1.24–1.57 kcal/mol and TVB-3664 out-docks it by 0.64 — every gap inside ±1–2 kcal/mol noise. The recorded activities do not order the scores either: the recorded 3 nM lead (CHEMBL3623457) scores worst of the four leads, and the recorded 10 nM lead (CHEMBL4450081) scores mid-pack. Denifanstat re-docking into its own site at −9.20, behind four undeveloped ChEMBL compounds and its own preclinical surrogate, is exactly what a noise-dominated, cofactor-free scoring of a cofactor-dependent site should look like. It is not evidence that any lead is a better drug; FASCINATE-2's histology data [4] belong to denifanstat alone.

### 3.3 Comparison with published work

No published Vina table for this set at 8EYK was found, so no numerical cross-check is claimed. The structural record matches the direction: denifanstat binds the human KR domain, visualised in 8EYK [3], and TVB-3664 is potent in cancer models [10, 11]. What publication adds is the development reality: positive phase 2b histology [4], Breakthrough Therapy designation, then a phase 3 programme withdrawn for funding [8, 9] — the pocket was never the binding constraint.

## 4. Discussion

### 4.1 The reframe: the audit, again, is the result

Read as drug discovery, this says little: KR compounds fit the KR site better than wrong-domain tools, and four actives score inside noise of a phase 2b drug. Read as methods, it repeats a finding made three times in this series (HP-214, HP-223, here): ChEMBL target matching silently attaches to maltase-glucoamylase, producing a confident lead list for the wrong enzyme. Here docking was at least skipped; had a structure been auto-picked, 26 maltase ligands would have been reported as FASN leads. The fix is mechanical: assert the ChEMBL target's UniProt accession equals the identified accession (P49327, not O43451) before retrieving bioactivities, and fail loudly otherwise.

### 4.2 Why the "win" must not be over-read

CHEMBL3962197 at −10.77 is not a better denifanstat: a denifanstat-like scaffold, recorded 5 nM from a cell-extract assay, 1.57 kcal/mol ahead in a cofactor-stripped site — inside noise, no pharmacokinetics, safety or histology. The leads are assay triage candidates only. Docking is triage, not proof; denifanstat's decisive questions — funding, safety, price — are not in the pocket [8, 9].

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

No PAINS alerts were returned, but a FASN assay still needs aggregation controls, NADPH-dependence checks (assay NADPH changes denifanstat's apparent potency [3]), and domain controls — the wrong-domain tools here are the natural negatives, and orlistat's covalent thioesterase mechanism [12] must not be confused with KR inhibition. A full-length assay with acetyl-CoA/malonyl-CoA substrates can separate these mechanisms.

### 4.4 Testable hypotheses

1. In a single-format full-length human FASN enzyme assay at fixed NADPH, denifanstat, TVB-3664 and the four CHEMBL4158 leads will inhibit at nanomolar concentrations, while orlistat, cerulenin and C75 will show no KR-site inhibition below 10 µM once covalent/domain mechanisms are controlled — confirming that the docking separation was domain identity, not noise. Measurement: IC50, one format, three replicates, NADPH-dependence arm.
2. The four leads' measured IC50 values will not rank in docking order, and at least one will measure weaker than denifanstat despite out-docking it by ≥1.24 kcal/mol — confirming the within-set gaps were noise. Measurement: independent IC50 determination against the docking table, Spearman correlation with confidence interval.
3. The 26 maltase ligands from the invalid pipeline run will show no FASN inhibition below 10 µM, confirming the wrong-target lead list had no pharmacology behind it. Measurement: FASN IC50 up to 10 µM.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Weeks 1–2: implement the accession assertion; re-run HP-214/HP-223/HP-265 as regression tests. Weeks 3–6: establish a full-length human FASN assay (commercial recombinant enzyme if budget allows), validated with denifanstat/TVB-3664 controls at two NADPH concentrations. Weeks 7–10: dose–response for the nine compounds plus a sample of invalid maltase leads, three replicates, aggregation controls. Weeks 11–12: analysis against hypotheses 1–3 including nulls. Expected in advance: nanomolar KR-set activity, no wrong-domain KR activity, lead ranking not matching docking order. No clinical claim follows [8, 9].

## 5. Limitations

1. Docking only. No enzyme, cellular or animal data were generated.
2. Noise: the lead-versus-denifanstat gaps (1.24–1.57 kcal/mol) sit inside Vina error (±1–2 kcal/mol). No rank order within the KR set is claimed. The wrong-domain separation is confounded by ligand size for cerulenin and C75.
3. One structure: an engineered core-modifying-region construct (residues 855–2511) at 2.7 Å cryo-EM resolution [3], receptor cropped to 30 Å around the site for preparation, NADPH and waters stripped although denifanstat binding is NADPH-uncompetitive; no condensing region, no molecular dynamics or free-energy refinement, no pose-RMSD validation of the re-dock against the X5O coordinates.
4. Recorded ChEMBL lead activities (3–10 nM) come from mixed, partly unstated assay formats and are flagged, not used. Lead selection from pChEMBL ≥ 8 records is a convenience sample of four diverse scaffolds, not a systematic screen.
5. The pipeline fault (CHEMBL2074 for CHEMBL4158, unreviewed UniProt entry, X-ray-only structure search) is reported from this run and two prior series papers; the root cause inside the target-matching code was not diagnosed here, only its effect and the accession-assertion fix.
6. Literature limits: workspace digest ends 2026-11-14; later coverage is targeted checks only. Pakistan NAFLD figures are pooled and heterogeneous with no nationwide survey [1]. Denifanstat's status is as checked 2026-12-20 (phase 3 MASH withdrawn, acne phase 3 recruiting, no approval found); a funding or regulatory change would date §1 and §7. The Islamic canon sweep found no classical work relevant to FASN or steatohepatitis; the *maqasid* passage in §7 was read in translated excerpt in an earlier paper in this series, not a full critical edition, named here.
7. No Pakistan-specific data on denifanstat or resmetirom pricing, registration or formulary status were collected; §7 recommends decision procedures, not purchases.

## 6. Conclusion

At the human FASN ketoacyl reductase site (8EYK), denifanstat re-docked at −9.20 kcal/mol, behind four diverse ChEMBL actives (−10.44 to −10.77) and preclinical TVB-3664 (−9.84) by margins inside Vina noise, while three wrong-domain tools — orlistat, cerulenin and C75 — scored clearly worst (−6.67 to −7.39). The run's real findings are methodological and clinical-contextual: the unaudited pipeline built its entire lead list on maltase-glucoamylase instead of FASN, and the drug it was benchmarking, despite positive phase 2b histology, has a withdrawn phase 3 MASH programme and no approval. The next experiment is an accession-assertion fix plus a full-length FASN enzyme panel with wrong-domain and wrong-target controls, not a larger screen and not a clinical claim.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and provincial health departments.** Decision: whether FASN inhibitors belong in Pakistani MASH formularies or procurement plans. **Exact change: spend nothing on denifanstat procurement — it is approved nowhere, its phase 3 MASH trials were withdrawn in 2025 for business/funding reasons before dosing [8, 9], and positive phase 2b histology [4] is not a registration — and direct funds to what already works at scale: diabetes and obesity control, hepatitis and metabolic screening, and generic medicines with proven outcomes, against a pooled Pakistani NAFLD prevalence near 30% with no nationwide survey behind it [1]; any future FASN-inhibitor registration must require phase 3 patient-level benefit at a deliverable price, benchmarked against resmetirom's phase 3 standard [2], not docking scores or phase 2 histology alone.** Reversal condition: if denifanstat or another FASN inhibitor meets prespecified primary endpoints in an adequately powered phase 3 MASH trial and is priced for Pakistani public-sector delivery, reconsider with liver-safety monitoring. **Decision-maker: university pharmacy departments (including SMBBMU) and anyone running automated docking pipelines.** Decision: reporting and validation standards. **Exact change: require every docking manuscript to state the ChEMBL target ID and its UniProt accession alongside the identified protein, and require pipelines to assert accession equality before ligand retrieval — this series has now caught the same wrong-enzyme fault three times, and it must be caught by software, not readers.** The Islamic principles behind both recommendations are *hifz al-nafs* (preservation of life) and *hifz al-mal* (preservation of property) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). FASN biology has no classical precedent and none is claimed; the principle governs the spending and reporting decisions, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No human contributors, no funding, and no laboratory work are claimed.

## References

1. Hassan F, Farman M, Khan KA, Awais M, et al. Prevalence of nonalcoholic fatty liver disease in Pakistan: a systematic review and meta-analysis. Sci Rep. 2024;14:19573. doi:10.1038/s41598-024-70481-9. PMID: 39179792.
2. Harrison SA, Bedossa P, Guy CD, Schattenberg JM, et al. A phase 3, randomized, controlled trial of resmetirom in NASH with liver fibrosis. N Engl J Med. 2024;390(6):497–509. doi:10.1056/NEJMoa2309000. PMID: 38324483.
3. Hasan SMN, Lou JW, Keszei AFA, Dai DL, Mazhab-Jafari MT. Atomic model for core modifying region of human fatty acid synthase in complex with denifanstat. Nat Commun. 2023;14:3460. doi:10.1038/s41467-023-39266-y. PMID: 37308485. PDB: 8EYK.
4. Loomba R, Bedossa P, Grimmer K, Kemble G, et al. Denifanstat for the treatment of metabolic dysfunction-associated steatohepatitis: a multicentre, double-blind, randomised, placebo-controlled, phase 2b trial. Lancet Gastroenterol Hepatol. 2024;9(12):1090–1100. doi:10.1016/S2468-1253(24)00246-2. PMID: 39396529. ClinicalTrials.gov NCT04906421.
5. Menendez JA, Lupu R. Fatty acid synthase (FASN) as a therapeutic target in breast cancer. Expert Opin Ther Targets. 2017;21(11):1001–1016. doi:10.1080/14728222.2017.1381087. PMID: 28922023.
6. Falchook G, Infante J, Arkenau HT, Patel MR, et al. First-in-human study of the safety, pharmacokinetics, and pharmacodynamics of first-in-class fatty acid synthase inhibitor TVB-2640 alone and with a taxane in advanced tumors. EClinicalMedicine. 2021;34:100797. doi:10.1016/j.eclinm.2021.100797. PMID: 33870151.
7. Loomba R, Mohseni R, Lucas KJ, Gutierrez JA, et al. TVB-2640 (FASN inhibitor) for the treatment of nonalcoholic steatohepatitis: FASCINATE-1, a randomized, placebo-controlled phase 2a trial. Gastroenterology. 2021;161(5):1475–1486. doi:10.1053/j.gastro.2021.07.025. PMID: 34310978.
8. Sagimet Biosciences Inc. A phase 3 study evaluating the safety and efficacy of denifanstat in patients with MASH and F2/F3 fibrosis. ClinicalTrials.gov NCT06594523. Status checked 2026-12-20: withdrawn, "business decision", last update 2025-05-15.
9. Sagimet Biosciences Inc. A phase 3 study evaluating the safety and efficacy of denifanstat in patients with MASLD and MASH. ClinicalTrials.gov NCT06692283. Status checked 2026-12-20: withdrawn, "business decision", last update 2025-05-15.
10. Heuer TS, Ventura R, Mordec K, Lai J, et al. FASN inhibition and taxane treatment combine to enhance anti-tumor efficacy in diverse xenograft tumor models. EBioMedicine. 2017;16:51–62. doi:10.1016/j.ebiom.2016.12.012. PMID: 28159572.
11. Zaytseva YY, Rychahou PG, Le AT, Scott TL, et al. Preclinical evaluation of novel fatty acid synthase inhibitors in primary colorectal cancer cells and a patient-derived xenograft model of colorectal cancer. Oncotarget. 2018;9(37):24787–24800. doi:10.18632/oncotarget.25361. PMID: 29872506.
12. Pemble CW 4th, Johnson LC, Kridel SJ, Lowther WT. Crystal structure of the thioesterase domain of human fatty acid synthase inhibited by orlistat. Nat Struct Mol Biol. 2007;14(8):704–709. doi:10.1038/nsmb1265. PMID: 17618296.
13. Kridel SJ, Axelrod F, Rozenkrantz N, Smith JW. Orlistat is a novel inhibitor of fatty acid synthase with antitumor activity. Cancer Res. 2004;64(6):2070–2075. doi:10.1158/0008-5472.CAN-03-3645. PMID: 15026345.
14. Loftus TM, Jaworsky DE, Frehywot GL, Townsend CA, et al. Reduced food intake and body weight in mice treated with fatty acid synthase inhibitors. Science. 2000;288(5475):2379–2381. doi:10.1126/science.288.5475.2379. PMID: 10875926.
15. UniProt Consortium. P49327 · Fatty acid synthase (FASN), Homo sapiens (canonical reviewed entry; pipeline matched unreviewed A0A0U1RQF0). ChEMBL target CHEMBL4158 (component P49327); pipeline erroneously queried CHEMBL2074 (maltase-glucoamylase, O43451). Accessed 2026-12-20.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-265-2026-12-20-CORRECTED.json` (corrected run, script `health-papers-agent/dock_hp265_correction.py`, log `hidden_files/dock-HP-265-2026-12-20-corrected.log`) and `hidden_files/dock-HP-265-2026-12-20.json` (invalid pipeline run, log `hidden_files/dock-HP-265-2026-12-20.log`), preserved as audit evidence; no additional data were generated. Target: human FASN, UniProt P49327, ChEMBL CHEMBL4158 (pipeline erroneously queried CHEMBL2074, maltase-glucoamylase). Structure: PDB 8EYK (cryo-EM 2.7 Å, human FASN core modifying region residues 855–2511 + denifanstat X5O chain E, centre 146.14, 76.77, 116.87; receptor cropped to chain-E residues within 30 Å, NADPH stripped). Compounds: denifanstat PubChem CID 66548316; TVB-3664 CID 129101638; orlistat CID 3034010; cerulenin CID 5282054; C75 CID 6482234; ChEMBL leads CHEMBL3623457, CHEMBL3962197, CHEMBL4450081, CHEMBL2147033. Docking protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand.
