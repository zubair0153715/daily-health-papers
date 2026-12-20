# Docking Scores the Wrong Protein First, Then Cannot Separate the Right Ones: Seclidemstat (−9.84), Pulrodemstat (−9.79) and the Co-Crystal Ligand (−9.74) Tie at KDM1A/LSD1 (5LHH), While the Most Potent Irreversible Inhibitor Scores Last

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-19 · **Health Papers Agent — Paper #231** (daily 5-paper run)

**Keywords:** KDM1A; LSD1; seclidemstat; pulrodemstat; iadademstat; molecular docking; Ewing sarcoma; Pakistan

---

## Abstract

Seclidemstat is an investigational, reversible lysine-specific demethylase 1 (KDM1A/LSD1) inhibitor, not an approved medicine, and whether it directly inhibits LSD1 enzyme activity on nucleosomes is disputed. We asked whether a standard automated docking pipeline can benchmark LSD1 inhibitors. The pipeline correctly identified human KDM1A (UniProt O60341) but mapped it to the wrong ChEMBL target (CHEMBL2074, maltase-glucoamylase; correct: CHEMBL6136), retrieved zero bioactivities, and docked seclidemstat at −8.49 kcal/mol into PDB 5AFW — which audit showed is the CHD1 chromodomain bound to a methylated LSD1 peptide fragment, not the LSD1 catalytic domain. After correction to PDB 5LHH (human KDM1A/CoREST with a reversible inhibitor, 3.05 Å, centre audited to the co-crystal ligand, FAD excluded), seclidemstat scored −9.84, pulrodemstat −9.79, the co-crystal ligand 6X0 −9.74, three hydrazone ChEMBL analogues −9.49 to −8.96, bomedemstat −9.36 and iadademstat −7.92 kcal/mol under one Vina protocol. The top three are separated by 0.10 kcal/mol, far inside Vina's ±1–2 kcal/mol noise; iadademstat, the most potent irreversible inhibitor in head-to-head in-vitro characterisation, scored last because Vina cannot model its covalent FAD adduct and receptor preparation strips FAD. Seclidemstat and its analogues carry a PAINS alert. Docking here confirms pocket fit only; it cannot rank LSD1 inhibitors across reversible and covalent mechanisms. The claim would be refuted if a direct LSD1 demethylation assay on nucleosome substrates, run in one format for all eight compounds, reproduced this docking order with separations matching the score gaps, including seclidemstat inhibiting nucleosomal demethylation at nanomolar concentration.

---

## 1. Introduction

Pakistan's cancer burden is large and mostly treated late: GLOBOCAN 2022 estimates 185,748 new cancer cases and 118,631 cancer deaths in Pakistan in 2022, modelled estimates rather than a complete national registry count [1]. Rare cancers such as Ewing sarcoma sit inside that burden with few local treatment options, which makes exact statement of epigenetic drug claims a practical duty, not a stylistic one.

LSD1 (KDM1A) was the first histone lysine demethylase discovered: Shi and colleagues showed in 2004 that this nuclear homolog of FAD-dependent amine oxidases demethylates histone H3 lysine 4 via an oxidation reaction generating formaldehyde, and that its knockdown derepresses target genes [2]. LSD1 acts inside corepressor complexes such as CoREST, demethylating H3K4me1/2 (repressive) and, in other contexts, H3K9me1/2 (activating) [3, 4]. Because the catalytic chemistry is amine oxidation at an FAD cofactor, the inhibitor class splits in two. Irreversible inhibitors derived from tranylcypromine — iadademstat (ORY-1001), bomedemstat (IMG-7289), GSK2879552 and others — covalently modify the FAD cofactor and permanently inactivate the enzyme. Reversible inhibitors — pulrodemstat (CC-90011) and seclidemstat (SP-2577) are the two that reached clinical trials — bind non-covalently [3]. **No LSD1 inhibitor is an approved medicine; seclidemstat, pulrodemstat, iadademstat and bomedemstat are all investigational.**

Seclidemstat is an oral, reversible, reportedly noncompetitive LSD1 inhibitor studied in relapsed/refractory Ewing sarcoma (NCT03600649) and advanced solid tumours, with a recommended phase 2 dose of 900 mg twice daily reported from dose escalation [5]. Its mechanism is contested in a way that matters for this paper: a 2024 direct-assay study found SP-2577 inhibited activity on small peptide substrates in an indirect coupled assay (Ki 60 ± 20 nM) but did **not** inhibit demethylation of H3K4me2 peptides or nucleosomes by direct Western blot, concluding it is not an LSD1 enzyme inhibitor, though it may act independently of demethylation [6]. A head-to-head in-vitro characterisation of the whole class, by contrast, ranked iadademstat most potent among clinical compounds and confirmed seclidemstat and pulrodemstat as reversible by jump dilution [4]. Any computational benchmark that ignores this dispute, and the reversible-versus-covalent split, will manufacture confidence.

**Falsifiable hypothesis:** at the KDM1A catalytic pocket, Vina will rank the reversible inhibitors and the co-crystal ligand within noise of each other, and will rank the small covalent inhibitor iadademstat worst despite its measured potency, because covalent FAD chemistry is outside the scoring function. **Causal identification: association only** — docking scores are a computational association with one static KDM1A/CoREST structure, not a causal claim about demethylation, differentiation or tumour response, and the comparison is confounded by mechanism (reversible versus covalent), by FAD removal during receptor preparation, and by ligand size.

## 2. Methods

### 2.1 Literature basis

Sources were checked on 2026-12-19 against PubMed, publisher and RCSB records: GLOBOCAN 2022 for the Pakistan burden [1], the LSD1 discovery paper [2], a clinical-trials review separating covalent from non-covalent LSD1 inhibitors [3], the head-to-head in-vitro class characterisation [4], the SP-2577 reversible-inhibitor study [5], the 2024 direct nucleosome-assay challenge to seclidemstat's mechanism [6], and the 5LHH structure publication [7]. The workspace daily digest ends at 2026-11-14, so no current digest was available; stated, not filled. The Islamic canon sweep found no classical work on histone demethylases; §7 uses the *maqasid* framework only, source and limit named in §5. Every reference was verified by PMID, DOI or PDB entry on the day of writing.

### 2.2 Molecular docking — the pipeline run and its audit

The pipeline was run as `run_docking.py --target "Lysine-specific histone demethylase 1A (KDM1A)" --ref "seclidemstat"`. It identified human KDM1A correctly (UniProt O60341, 852 residues) and verified seclidemstat in PubChem (CID 135565033). It then failed twice. First, ChEMBL mapping: the pipeline's target search returned CHEMBL2074 (maltase-glucoamylase) as the top hit, so bioactivity retrieval returned zero records and no leads were ranked; the correct human KDM1A target, verified by ChEMBL preferred-name search for this paper, is CHEMBL6136, which carries thousands of activity records. Second, structure selection: the pipeline auto-picked PDB 5AFW at 1.6 Å and docked seclidemstat at −8.49 kcal/mol (poses −8.49, −8.24, −8.00). Audit of the PDB file shows 5AFW is the CHD1 chromodomain (chain A, residues 270–443) bound to a methylated LSD1 peptide fragment (chain B, residues 108–119 only); the grid centre (19.26, 4.04, 13.83) is the centroid of the N-dimethyl-lysine residue MLY B114 inside the CHD1 pocket. The centre picker excludes modified residues such as MLY, but falls back to the largest remaining group when nothing else qualifies, and MLY was the only group with six or more atoms. **The −8.49 score is docking into CHD1, not into the LSD1 catalytic domain, and is reported here only as an audit finding.** A high-resolution structure of the wrong protein is worse than a lower-resolution structure of the right one, because the number looks better.

### 2.3 Molecular docking — corrected run

The correction script (`health-papers-agent/dock_hp231_correction.py`) fetched CHEMBL6136 activities at pChEMBL ≥ 7 (1,000 records fetched of 2,421; 646 unique Ki/IC50 compounds after deduplication), ranked them by Morgan-fingerprint similarity to seclidemstat using the pipeline's own logic, and docked the top three analogues plus seclidemstat at PDB 5LHH. 5LHH is the human KDM1A (chain A) / CoREST RCOR1 (chain B) complex at 3.05 Å with a reversible thieno[3,2-b]pyrrole inhibitor, ligand 6X0 (37 atoms) [7]. Audit: the grid centre (−66.91, −37.52, −35.82), recomputed with `dock._ligand_center`, is exactly the 6X0 centroid; the FAD cofactor (A901, 53 atoms) and six glycerols were correctly excluded from centre selection. Four named comparators with PubChem- or RCSB-verified SMILES were docked at the same centre under the identical protocol, the set fixed before scores were seen: pulrodemstat (CID 118483201, reversible), iadademstat (CID 71543365, irreversible covalent), bomedemstat (CID 122460381, irreversible covalent) and 6X0 itself as a re-docking control (SMILES from the RCSB chemical-component record). Docking used AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand, best reported — the series protocol. Two protocol facts are stated plainly because they decide the interpretation: receptor preparation keeps ATOM records only, so **the FAD cofactor is stripped from the receptor** and poses may occupy volume that FAD occupies in reality; and **Vina scores non-covalent fit only — it cannot model the covalent FAD adduct** by which tranylcypromine-derived inhibitors inactivate LSD1. The iadademstat SMILES retrieved from PubChem carries no specified stereochemistry at the cyclopropylamine centres.

### 2.4 PAINS screen

RDKit PAINS filters returned an alert for seclidemstat and for all three hydrazone ChEMBL analogues, and no alert for pulrodemstat, iadademstat, bomedemstat or 6X0. The hydrazone linkage shared by the seclidemstat series is the likely trigger. A PAINS alert does not prove the reported activity is artefactual, but combined with the direct-assay failure in §1 [6] it changes what a validation experiment must control for (§4.3).

### 2.5 Honesty limits

Docking is not binding, binding the catalytic pocket is not inhibiting nucleosomal demethylation, and inhibiting demethylation is not a tolerable medicine. Vina noise is ±1–2 kcal/mol. One KDM1A/CoREST structure was used at 3.05 Å; the nucleosome substrate, the full corepressor complex, FAD and pocket waters are absent. No enzymatic, cellular or animal experiment was run.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Role / mechanism | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| Seclidemstat | query, reversible, investigational | −9.84 | −9.84, −9.37, −9.34 | alert |
| Pulrodemstat | reversible, investigational | −9.79 | −9.79, −9.00, −8.89 | none |
| 6X0 | co-crystal ligand, re-docked | −9.74 | −9.74, −9.59, −9.39 | none |
| CHEMBL4297641 | seclidemstat itself in ChEMBL (E/Z-specified), recorded IC50 13.0 nM | −9.49 | −9.49, −9.38, −8.97 | alert |
| CHEMBL3104250 | hydrazone analogue, similarity 0.82, recorded IC50 13.0 nM | −9.46 | −9.46, −9.40, −9.18 | alert |
| Bomedemstat | irreversible covalent, investigational | −9.36 | −9.36, −9.23, −8.94 | none |
| CHEMBL3682530 | hydrazone analogue, similarity 0.67, recorded IC50 13.0 nM | −8.96 | −8.96, −8.76, −8.43 | alert |
| Iadademstat | irreversible covalent, investigational | −7.92 | −7.92, −7.70, −7.63 | none |

All corrected values: PDB 5LHH (KDM1A/CoREST, 3.05 Å), centre (−66.91, −37.52, −35.82), Vina 1.2.7, box 22.5 Å, exhaustiveness 8. The uncorrected pipeline value, seclidemstat −8.49 at PDB 5AFW (CHD1, wrong protein), is not in this table. Raw data: `hidden_files/dock-HP-231-2026-12-19.json` and `hidden_files/dock-HP-231-2026-12-19-corrected.json`.

### 3.2 A tie at the top, a mechanism artefact at the bottom

The hypothesis holds. Seclidemstat, pulrodemstat and the co-crystal ligand 6X0 span 0.10 kcal/mol — no ranking among them exists at this precision. The re-dock control behaves as it should (6X0 scores near the top of its own pocket, unlike some earlier papers in this series), which validates the centre and protocol as a fit check while simultaneously showing that fit is all it validates: a disputed-mechanism hydrazone, a clean reversible inhibitor and the observed ligand are indistinguishable.

The bottom row is the instructive one. Iadademstat scored −7.92 kcal/mol, worst in the table by more than 1 kcal/mol, yet in the head-to-head in-vitro characterisation it was the most potent clinical LSD1 inhibitor, with the highest inactivation rate among the irreversible compounds [4]. The docking score is not wrong about non-covalent fit — iadademstat is small (MW 230, against 451–520 for the top scorers) and Vina rewards contact count — it is simply silent about the covalent FAD chemistry that makes the drug work, in a receptor from which FAD was removed. Bomedemstat, also irreversible, scored −9.36 largely because it is bigger (MW 520). A screen that ranked this table would promote the PAINS-alert hydrazones and demote the best-characterised covalent inhibitor. That is the benchmark result.

Two data-quality warnings attach to the analogue rows. CHEMBL4297641 is seclidemstat itself, deposited with specified hydrazone geometry; its score differs from the query run by 0.35 kcal/mol, a direct measure of run-to-run and geometry-specification variability inside the supposed ranking. And all three analogues carry an identical recorded IC50 of exactly 13.0 nM from three different assay records — a pattern consistent with one source value propagated across records rather than three independent measurements. These recorded activities were not re-verified against primary assay descriptions, so no claim rests on them.

### 3.3 Comparison with published work

The published record already contains the experiment docking cannot substitute for. Senanayaka and colleagues compared reversible (CC-90011, SP-2577) and irreversible (ORY-1001, tranylcypromine) inhibitors on peptide and nucleosome substrates and found SP-2577 active only in the indirect coupled assay, not in direct demethylation readouts [6]. Buesa and colleagues, using unified in-vitro conditions, found large potency and selectivity differences across the class with iadademstat most potent [4]. Our docking order — seclidemstat first, iadademstat last — is approximately the reverse of the measured enzymatic order, which is precisely what a mechanism-blind, FAD-free scoring function should be expected to produce. No published Vina table for this exact compound set at 5LHH was found in the sweep, so no numerical cross-check is claimed.

## 4. Discussion

### 4.1 The reframe: two failures, one lesson each

This run failed at setup twice before it failed at scoring. The ChEMBL mapping failure (maltase-glucoamylase for KDM1A) shows that a target-name search returning a plausible human protein is not verification; the accession-to-target link must be checked, because the pipeline proceeded happily with zero ligands. The 5AFW failure shows that resolution-sorted structure selection is dangerous for proteins that appear in structures as peptide fragments: the highest-resolution "KDM1A" structure in the list contained twelve residues of KDM1A. Both failures produced clean-looking numbers. Only audit — reading the PDB header, recomputing the centre, naming the ligand — caught them. After correction, the scoring failure is the familiar one from this series: differences among real ligands are smaller than scoring error, and here mechanism differences are larger than the scoring function entirely.

### 4.2 Why the "win" must not be over-read

Seclidemstat at −9.84 kcal/mol is not the best LSD1 inhibitor in this table in any actionable sense. It is 0.05 kcal/mol ahead of pulrodemstat, inside noise; it carries a PAINS alert; and the best direct evidence says it may not inhibit LSD1 demethylation on nucleosomes at all [6]. Its clinical activity in Ewing sarcoma, whatever its mechanism, cannot be explained or predicted by this score. Docking is triage, not proof — and for a covalent-versus-reversible class comparison, it is not even triage.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

The hydrazone PAINS alert plus the coupled-assay-only activity pattern [6] defines the validation design: any seclidemstat-series experiment must use a direct demethylation readout (mass spectrometry or antibody-based H3K4me2 detection on nucleosomes), include detergent and redox controls, a counter-screen against the coupling enzymes, and iadademstat and pulrodemstat as mechanism controls. An indirect coupled assay alone cannot settle the question, because that is exactly the format in which the disputed activity appeared.

### 4.4 Testable hypotheses

1. In a direct LSD1/CoREST nucleosome demethylation assay, iadademstat and pulrodemstat will inhibit at nanomolar concentration while seclidemstat will show no direct inhibition up to micromolar concentration, reversing the docking order. Measurement: H3K4me2 loss by quantitative Western blot or mass spectrometry, one format, three replicates, with pre-incubation to allow covalent inactivation.
2. Re-docking the eight compounds with FAD retained in the receptor will worsen seclidemstat-series scores more than pulrodemstat or 6X0 scores, because part of their current pose volume is FAD volume. Measurement: score change per compound between FAD-stripped and FAD-retained protocols.
3. The identical recorded IC50 values (13.0 nM) for the three hydrazone analogues will not reproduce as three equal values in an independent direct assay. Measurement: independent IC50 determination against the recorded values.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Weeks 1–3: establish or access an LSD1/CoREST demethylation assay with a direct readout; validate with iadademstat (covalent, time-dependent) and pulrodemstat (reversible) controls, including jump-dilution to confirm reversibility assignments. Weeks 4–7: dose–response for the eight compounds in §3.1 on nucleosome substrate, with and without pre-incubation, plus detergent/redox PAINS controls for the hydrazones. Weeks 8–10: repeat the FAD-retained re-docking (hypothesis 2) and a cellular H3K4me2 readout in an Ewing sarcoma line for compounds with confirmed direct activity. Weeks 11–12: analysis against hypotheses 1–3, including nulls, reporting the Spearman correlation between docking score and measured direct-assay potency with its confidence interval. The expected result, stated in advance, is a correlation near zero or negative across the full set, driven by the covalent compounds.

## 5. Limitations

1. Docking only. No enzymatic, cellular or animal data were generated.
2. FAD was stripped during receptor preparation; poses may occupy cofactor volume, and covalent FAD-adduct chemistry — the actual mechanism of iadademstat and bomedemstat — is not modelled at all. Cross-mechanism ranking is therefore invalid, which is a finding, not only a caveat.
3. Noise dominates the top of the table: the three best scores span 0.10 kcal/mol against Vina error of ±1–2 kcal/mol, and the same compound docked from two SMILES deposits differed by 0.35 kcal/mol.
4. One structure at 3.05 Å, no nucleosome, no full corepressor complex, no molecular dynamics or free-energy refinement. Iadademstat stereochemistry was unspecified in the retrieved SMILES.
5. Recorded ChEMBL analogue activities (three identical IC50 values of 13.0 nM) are unverified and probably propagated; they are flagged, not used. Only the first 1,000 of 2,421 CHEMBL6136 records at pChEMBL ≥ 7 were fetched for similarity ranking.
6. Literature limits: workspace digest ends 2026-11-14; later coverage is targeted checks only. The Islamic canon sweep found no classical work relevant to histone demethylases; the *maqasid* passage in §7 was read in translated excerpt in an earlier paper in this series, not a full critical edition, named here.
7. No Pakistan-specific data on Ewing sarcoma incidence, LSD1-inhibitor trial access or pricing were collected; §7 recommends decision procedures, not purchases.

## 6. Conclusion

The pipeline first docked seclidemstat into the wrong protein (CHD1, −8.49 kcal/mol) after mapping KDM1A to the wrong ChEMBL target; after correction to KDM1A/CoREST (5LHH), seclidemstat, pulrodemstat and the co-crystal ligand tied within 0.10 kcal/mol, the PAINS-alert hydrazones scored near the top, and iadademstat — the most potent irreversible inhibitor in measured head-to-head data — scored last because Vina cannot see covalent FAD chemistry in an FAD-stripped receptor. Standard docking cannot rank LSD1 inhibitors across mechanisms; audit catches setup failures, and only a direct nucleosome demethylation assay can settle seclidemstat's disputed mechanism.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and provincial health departments.** Decision: whether LSD1 inhibitors belong in Pakistani cancer formularies or trial priorities. **Exact change: spend nothing on LSD1-inhibitor procurement — none is approved anywhere, and seclidemstat's direct enzymatic mechanism is disputed in peer-reviewed direct assays [6] — and direct funds to early diagnosis, surgery, radiotherapy and generic chemotherapy supply against a burden of 185,748 estimated new cancer cases in 2022 [1]; any future LSD1-inhibitor registration or trial sponsorship must require direct target-engagement evidence on nucleosome substrates and patient-level survival benefit, not coupled-assay IC50 values or docking scores.** Reversal condition: if an LSD1 inhibitor completes a randomised trial showing overall-survival benefit in a defined population at a deliverable price, add it with haematological monitoring. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: reporting standards for docking. **Exact change: require every docking manuscript to state the PDB chain composition and centre ligand by name, to verify the ChEMBL target against the UniProt accession, to declare whether cofactors such as FAD were retained, and to forbid rank claims across reversible and covalent mechanisms or inside a 2 kcal/mol spread — a table docking into a peptide-fragment structure must be caught by the authors.** The Islamic principles behind both recommendations are *hifz al-nafs* (preservation of life) and *hifz al-mal* (preservation of property) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). Histone demethylase biology has no classical precedent and none is claimed; the principle governs the spending and reporting decisions, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No human contributors, no funding, and no laboratory work are claimed.

## References

1. Bray F, Laversanne M, Sung H, Ferlay J, Siegel RL, Soerjomataram I, Jemal A. Global cancer statistics 2022: GLOBOCAN estimates of incidence and mortality worldwide for 36 cancers in 185 countries. CA Cancer J Clin. 2024;74(3):229–263. doi:10.3322/caac.21834. PMID: 38572751. (Pakistan GLOBOCAN 2022: 185,748 new cases, 118,631 deaths — modelled estimates.)
2. Shi Y, Lan F, Matson C, Mulligan P, Whetstine JR, Cole PA, Casero RA, Shi Y. Histone demethylation mediated by the nuclear amine oxidase homolog LSD1. Cell. 2004;119(7):941–953. doi:10.1016/j.cell.2004.12.012. PMID: 15620353. (LSD1 discovery; FAD-dependent amine oxidase chemistry; H3K4 demethylation.)
3. Noce B, Di Bello E, Fioravanti R, Mai A. LSD1 inhibitors for cancer treatment: focus on multi-target agents and compounds in clinical trials. Front Pharmacol. 2023;14:1120911. doi:10.3389/fphar.2023.1120911. (Nine LSD1 inhibitors in clinical trials; seven covalently bind the FAD cofactor, pulrodemstat and seclidemstat are non-covalent.)
4. Buesa C, Dessanti P, Rodríguez-Gimeno A, Lufino MMP, Sacilotto N, Mascaró C, Maes T, Salas J, Soliva R, Ortega A. Comprehensive in vitro characterization of the LSD1 small molecule inhibitor class in oncology. ACS Pharmacol Transl Sci. 2021;4(6):1818–1834. doi:10.1021/acsptsci.1c00223. (Head-to-head class characterisation; iadademstat most potent; seclidemstat and pulrodemstat reversible by jump dilution.)
5. Soldi R, Ghosh Halder T, Weston A, Thode T, Drenner K, Lewis R, Kaadige MR, Srivastava S, Daniel Ampanattu S, Rodriguez Del Villar R, Lang J, Vankayalapati H, Weissman B, Trent JM, Hendricks WPD, Sharma S. The novel reversible LSD1 inhibitor SP-2577 promotes anti-tumor immunity in SWI/SNF complex mutated ovarian cancer. PLoS One. 2020;15(7):e0235705. doi:10.1371/journal.pone.0235705. PMID: 32649682. (SP-2577/seclidemstat as reversible LSD1 inhibitor; Ewing sarcoma trial NCT03600649.)
6. Senanayaka D, Zeng D, Deniz E, Priyankara IK, Helmbreck J, Schneider O, Mardikar A, Uren A, Reiter NJ. Anticancer drugs of lysine specific histone demethylase-1 (LSD1) display variable inhibition on nucleosome substrates. Biochemistry. 2024;63(11):1369–1375. doi:10.1021/acs.biochem.4c00090. PMID: 38742921. (SP-2577 active in indirect coupled assay, Ki 60 ± 20 nM, but no direct inhibition of H3K4me2 peptide or nucleosome demethylation.)
7. Vianello P, Sartori L, Amigoni L, Cappa A, Faga G, Fattori R, et al. Thieno[3,2-b]pyrrole-5-carboxamides as new reversible inhibitors of histone lysine demethylase KDM1A/LSD1. Part 2: structure-based drug design and structure-activity relationship. J Med Chem. 2017;60:1693–1715. doi:10.1021/acs.jmedchem.6b01019. PMID: 28186757. (Source publication for PDB 5LHH, KDM1A/CoREST + reversible inhibitor 6X0 at 3.05 Å, read from the PDB file header.)
8. UniProt Consortium. O60341 · lysine-specific histone demethylase 1A (KDM1A), Homo sapiens. Accessed 2026-12-19 via the pipeline run. (Target identity; FAD-dependent H3K4/H3K9 demethylation.)

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-231-2026-12-19.json` (pipeline run, log `hidden_files/dock-HP-231-2026-12-19.log`) and `hidden_files/dock-HP-231-2026-12-19-corrected.json` (corrected run, script `health-papers-agent/dock_hp231_correction.py`, log `hidden_files/dock-HP-231-2026-12-19-corrected.log`); no additional data were generated. Target: human KDM1A, UniProt O60341, correct ChEMBL target CHEMBL6136 (pipeline incorrectly used CHEMBL2074). Structures: PDB 5AFW (CHD1 + LSD1 peptide 108–119, wrong-protein audit finding, centre 19.26, 4.04, 13.83) and PDB 5LHH (3.05 Å, KDM1A/CoREST + 6X0, centre −66.91, −37.52, −35.82). Compounds: seclidemstat PubChem CID 135565033; pulrodemstat CID 118483201; iadademstat CID 71543365; bomedemstat CID 122460381; ChEMBL analogues CHEMBL4297641, CHEMBL3104250, CHEMBL3682530. Docking protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand, FAD stripped in receptor preparation.
