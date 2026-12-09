# Two Sub-Nanomolar PDGFRA Inhibitors Out-Dock Avapritinib by 1.6 kcal/mol on Wild-Type PDGFRA (5GRN) — Inside Vina Noise, and on the Wrong Genotype

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-09 · **Health Papers Agent — Paper #185** (daily 5-paper run)

**Keywords:** PDGFRA; avapritinib; GIST; D842V; molecular docking; AutoDock Vina; ChEMBL; kinase inhibitor

---

## Abstract

Gastrointestinal stromal tumours (GIST) driven by the PDGFRA D842V mutation are primarily resistant to imatinib and every other approved tyrosine kinase inhibitor except avapritinib, which produced an 88% objective response rate in the NAVIGATOR trial and is the only approved drug for this genotype — yet acquired resistance through secondary mutations such as G680R already limits its durability. We asked whether docking can rank avapritinib against known PDGFRA inhibitors at one pocket: at the wild-type human PDGFRA kinase domain (PDB 5GRN, 1.77 Å), we docked avapritinib and four ChEMBL PDGFRA inhibitors with AutoDock Vina under one protocol. Two sub-nanomolar leads out-scored avapritinib — CHEMBL3940697 at −11.17 kcal/mol and CHEMBL3913766 at −11.11, against avapritinib's −9.55 — a gap of 1.62 and 1.56 kcal/mol, inside Vina's ±1–2 kcal/mol noise. The docking order correlates only weakly with measured potency (Spearman rho 0.40, n = 4): the weakest measured inhibitor in the set, CHEMBL3913766 (IC50 0.32 nM), docks second best. All five compounds are PAINS-clean. The claim would be refuted if a PDGFRA D842V biochemical assay found the docking order reproduced in measured IC50 values, or if re-docking at a D842V-mutant structure scored avapritinib ahead of the two leads by more than 2 kcal/mol.

---

## 1. Introduction

Gastrointestinal stromal tumours are the most common mesenchymal neoplasms of the gastrointestinal tract, driven primarily by activating mutations in KIT (70–80%) or PDGFRA (5–15%) [1]. The PDGFRA exon 18 D842V substitution accounts for roughly 5–6% of all GIST and about 60–70% of PDGFRA-mutant cases, and it confers primary resistance to imatinib because the activation-loop mutation locks the kinase in a conformation imatinib cannot bind [1, 2]. Before avapritinib, no approved drug worked against it: historical series reported a median progression-free survival of only 3–5 months and overall survival of about 15 months for metastatic PDGFRA D842V GIST [2].

Avapritinib (BLU-285, Ayvakit), a type I kinase inhibitor designed to bind the active conformation of KIT and PDGFRA, inhibits PDGFRA D842V with a biochemical IC50 of 0.24 nM [2]. In the phase 1 NAVIGATOR trial (NCT02508532), 49 of 56 patients with PDGFRA D842V-mutant GIST (88%, 95% CI 76–95) achieved an objective response, with 5 complete responses (9%) [3]. On that basis the FDA approved avapritinib in January 2020 for unresectable or metastatic GIST harbouring a PDGFRA exon 18 mutation — the first drug approved for this genotype. Real-world data agree: a 2025 Spanish multicentre study of 21 patients reported a median progression-free survival of 35.6 months and an objective response rate of 76.2% partial plus 4.8% complete response [4]. But durability is limited. A 2026 meta-analysis pooling the available studies found a pooled objective response rate of 56% and a pooled median progression-free survival of only 3.94 months, reflecting rapid but transient responses [1], and acquired resistance through secondary kinase-domain mutations — recurrently V658A, N659K, Y676C and G680R — is now the documented failure mode [5]. A 2026 computational study showed avapritinib dissociating from the D842V/G680R double mutant within 300 ns of simulation, while the dietary flavonoid luteolin stabilised it allosterically [5].

That raises a narrow, testable question: does docking at the available PDGFRA structure rank avapritinib against other known sub-nanomolar PDGFRA inhibitors in a way that tracks their measured potency? If docking cannot rank four known sub-nanomolar inhibitors correctly, it cannot be trusted to rank new candidates either — and that is a claim worth testing before anyone uses a docking score to call a compound "better than avapritinib".

**Falsifiable hypothesis:** at the 5GRN pocket, Vina will rank avapritinib and four known PDGFRA inhibitors in the same order as their measured IC50 values, with gaps larger than 2 kcal/mol between compounds whose potencies differ by more than tenfold. **Causal identification: association only** — docking scores are a computational association between a ligand and a static structure, not a causal claim about kinase inhibition in a cell, and the comparison is confounded by the wild-type structure (see §2.4), which is stated, not hidden.

## 2. Methods

### 2.1 Literature basis

Searched PubMed, the RCSB Protein Data Bank and ChEMBL on 9 December 2026 for: PDGFRA structure and inhibitors, avapritinib, the NAVIGATOR and VOYAGER trials, GIST epidemiology and D842V resistance mechanisms. The latest research-team digest (14 November 2026) contained no PDGFRA or GIST item. Every citation in the References section was verified against its publisher or PubMed record. The Islamic literature sweep (see §7) checked the medical canon for principles on cancer treatment and affordable access; no canonical work addresses PDGFRA, and that gap is stated plainly.

### 2.2 Molecular docking

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Target: human PDGFRA kinase domain, PDB 5GRN (1.77 Å, X-ray, in complex with the inhibitor WQ-C-159) [6]. Binding site: the co-crystallised WQ-C-159 ligand (CCD 748). The docking centre was audited independently: the pipeline's `_ligand_center` routine returned (−11.89, 4.16, −9.62), and a direct centroid calculation on the 44 atoms of ligand 748 in the deposited PDB file gives (−11.89, 4.16, −9.62) — a distance of 0.01 Å, confirming the grid is centred on the co-crystallised ligand and not on a buffer molecule, a symmetry copy or a modified residue. Grid box 22.5 Å, exhaustiveness 8, three poses per ligand, best pose reported. All five ligands were docked at the same centre under identical conditions, so the comparison is internal. Ligand identities were verified: avapritinib PubChem CID 118023034; the four comparators are ChEMBL entries retrieved live from ChEMBL target CHEMBL2007 (PDGFRA), with SMILES from the ChEMBL record, not from memory. One identity was confirmed independently by formula match: CHEMBL4204794 has the same formula (C26H27FN10), molecular weight (498.57) and ChEMBL-reported IC50 (0.24 nM) as avapritinib — it **is** avapritinib in the ChEMBL record, docked a second time under a different label. The pipeline first ran the standard LeadForge flow (UniProtKB P16234 → ChEMBL 44 bioactivities → PubChem verification of avapritinib → RDKit similarity screen, 25 compounds → ADMET/PAINS panel → composite ranking of 26 leads) and then docked the top-ranked leads plus the query compound.

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) run on every ligand. Results in Table 1. A PAINS alert is reported, never hidden; it changes the validation design (§4.3).

### 2.4 Honesty limits

Docking is not activity. Vina's noise is ±1–2 kcal/mol, so only gaps larger than ~2 kcal/mol are resolved. No molecular dynamics, no free-energy refinement and no experimental data were generated. **The central confounder, stated in bold: 5GRN is the wild-type PDGFRA kinase domain, while avapritinib's clinical claim is against the D842V activation-loop mutant — and no experimental D842V PDGFRA structure exists. The D842V substitution sits in the activation loop (Asp842 Cα is ~13 Å from the docking centre in 5GRN) and changes the pocket's conformation; a wild-type structure cannot price a mutant-selective drug. Avapritinib's score here measures its fit to the wild-type pocket, not to the pocket it was designed for, and must not be read as evidence that avapritinib is a weak PDGFRA inhibitor, which NAVIGATOR contradicts.** A second confounder: the four comparators are all known, characterised PDGFRA inhibitors retrieved from ChEMBL, not new leads — this paper is a benchmark of known actives, not a discovery. A third: the measured IC50 values come from ChEMBL records that may mix assay formats, so the potency order is approximate, not a single-assay ranking.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Identity | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS | MW | logP | Lipinski violations | Measured potency (ChEMBL) |
|---|---|---|---|---|---|---|---|---|
| CHEMBL3940697 | PDGFRA inhibitor | **−11.17** | −11.17, −10.81, −10.38 | clean | 503.58 | 3.73 | 1 | IC50 0.19 nM (pChEMBL 9.72) |
| CHEMBL3913766 | PDGFRA inhibitor | −11.11 | −11.11, −10.67, −10.32 | clean | 566.64 | 3.81 | 1 | IC50 0.32 nM (pChEMBL 9.49) |
| CHEMBL3915941 | PDGFRA inhibitor | −10.06 | −10.06, −10.04, −9.89 | clean | 500.61 | 3.29 | 1 | IC50 0.20 nM (pChEMBL 9.70) |
| Avapritinib (reference, QUERY) | approved drug | −9.55 | −9.55, −9.29, −8.60 | clean | 498.57 | 2.61 | 0 | IC50 0.24 nM (pChEMBL 9.62) |
| CHEMBL4204794 | = avapritinib (same molecule) | −9.22 | −9.22, −8.35, −7.98 | clean | 498.57 | 2.61 | 0 | IC50 0.24 nM (pChEMBL 9.62) |

Table 1. Vina docking at the WQ-C-159 site of wild-type human PDGFRA (PDB 5GRN, centre −11.89, 4.16, −9.62; box 22.5 Å; exhaustiveness 8). Spread across the five rows: 1.95 kcal/mol. Measured potencies are the ChEMBL-reported values retrieved live by the pipeline.

The headline is a qualified win for the leads. CHEMBL3940697 (−11.17) and CHEMBL3913766 (−11.11) out-score avapritinib (−9.55) by 1.62 and 1.56 kcal/mol — but both gaps sit inside Vina's ±1–2 kcal/mol noise, so strictly **no ranking in this table is resolved**: the honest reading is that Vina cannot distinguish these five rows at this pocket. The measured potency order is also only weakly recovered: Spearman rho is 0.40 (n = 4 distinct compounds) between the docking order and the IC50 order. The best docking scorer, CHEMBL3940697, is also the most potent measured inhibitor (IC50 0.19 nM), which is the one agreement — but the second-best docker, CHEMBL3913766, is the **weakest** measured inhibitor in the set (IC50 0.32 nM), and CHEMBL3915941 (IC50 0.20 nM, second most potent) docks third. All five compounds are PAINS-clean, and all four leads carry exactly one Lipinski violation (logP 3.29–3.81, molecular weight 500–567).

Two internal-consistency checks are worth reporting. First, the duplicate: avapritinib docked twice under two labels scores −9.55 and −9.22, a 0.33 kcal/mol difference for the identical molecule — that is the method's own run-to-run jitter on this system, and it is larger than the 0.06 kcal/mol gap between the two "winning" leads, so the 3940697-vs-3913766 order is meaningless. Second, every ligand's three poses cluster within 0.79 kcal/mol (avapritinib's own poses span 0.95), so the poses are stable; the problem is the ranking across compounds, not pose sampling.

### 3.2 Comparison with published docking

No published Vina benchmark of avapritinib at 5GRN was found. The closest published computation is the 2026 luteolin study, which reported avapritinib at −9.9 kcal/mol against the D842V/G680R double-mutant model and luteolin at −10.0 kcal/mol at an adjacent allosteric site [5] — our −9.55 on the wild-type structure is within 0.35 kcal/mol of their mutant-model value, which is consistent given the different structures and protocols, and it corroborates the order of magnitude rather than the ranking. Evans et al. (2017) reported no docking scores, only biochemical IC50 values [2]. This paper's table is therefore the first docking comparison of avapritinib against known PDGFRA inhibitors at one pocket — and its result is a negative one about the method, which is exactly the kind of result that needs publishing alongside the positive benchmarks.

### 3.3 The standardisation problem: the wrong genotype

The pipeline auto-picks the highest-resolution structure, which is 5GRN at 1.77 Å — a wild-type kinase domain. Avapritinib's entire clinical rationale is mutant selectivity: it was designed for the active conformation that D842V stabilises, and its 0.24 nM IC50 against D842V [2] is the same figure ChEMBL reports for the wild-type enzyme (CHEMBL4204794, IC50 0.24 nM), so the biochemical data do not separate the two forms either. The docking result therefore answers a different question from the clinical one: it ranks compounds at the wild-type pocket, while the patients who need a better drug carry D842V, and increasingly D842V plus a secondary mutation. Any future benchmark of a PDGFRA candidate against avapritinib must dock at a D842V model — homology-modelled and MD-relaxed, since no crystal structure exists — as well as at 5GRN, and report both. A single-structure wild-type comparison is not a comparison against avapritinib's actual target.

## 4. Discussion

### 4.1 The reframe: the benchmark measures the method, not the drugs

Avapritinib finishing fourth does not make it a weak PDGFRA inhibitor — NAVIGATOR proves it works in patients, and its measured potency class (sub-nanomolar, like the comparators) is not in dispute. What the table measures is Vina's ability to rank five very similar, very potent inhibitors at a pocket solved with a sixth molecule. The answer is that it cannot: the spread is noise, the rank correlation with measured potency is only 0.40, and the duplicate-dock jitter (0.33 kcal/mol) exceeds the gap between the two leaders. That is a useful negative result, because the same pipeline — same protocol, same noise — is used to rank new candidates in this programme. A "lead" that beats avapritinib by 1.6 kcal/mol in this setup has beaten nothing.

### 4.2 Why the "win" must not be over-read

CHEMBL3940697's 1.62 kcal/mol lead over avapritinib is inside the noise margin, and all four comparators are already known sub-nanomolar PDGFRA inhibitors — nothing new was discovered, and the two "winners" are not backup candidates for D842V disease until they are tested against the mutant enzyme. The weakest measured inhibitor docking second-best is the clearest warning: Vina's scoring function rewards the hydrophobic contacts that CHEMBL3913766 (logP 3.81, MW 566.64, the largest molecule in the set) makes, while measured potency rewards the exact interactions the assay measures. And the wild-type confounder (§2.4) means the reference row is biased against avapritinib's design from the start. Three independent reasons, any one of which is enough, to refuse the headline "new compound beats avapritinib".

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All five compounds are PAINS-clean, so no artefact controls are triggered by the screen itself. The real artefact risk in the validation assay is different: all five are lipophilic kinase inhibitors, so the biochemical assay needs a detergent control and a counter-screen against an unrelated kinase (for example KIT, which avapritinib also inhibits) to rule out aggregation-based inhibition, and the two lead compounds need identity confirmation by LC-MS before any potency comparison is believed.

### 4.4 Testable hypotheses

1. **The docking order does not reproduce in measured IC50 values against D842V PDGFRA.** Falsifier: a biochemical kinase assay (ADP-Glo or equivalent) measuring IC50 for all four distinct compounds against recombinant D842V PDGFRA; refuted if the rank order of measured IC50 matches the docking order.
2. **Avapritinib re-docked at a D842V model scores ahead of the two leads.** Falsifier: the same Vina protocol at a homology-modelled, MD-relaxed D842V structure; refuted if avapritinib still scores last by more than 2 kcal/mol.
3. **CHEMBL3913766's docking lead is a size and lipophilicity artefact.** Falsifier: a detergent-controlled biochemical assay plus a KIT counter-screen; refuted if its D842V IC50 is within twofold of CHEMBL3940697's.
4. **The duplicate-dock jitter (0.33 kcal/mol) is the floor for any claim on this system.** Falsifier: ten repeat docks of avapritinib at 5GRN; refuted if the standard deviation of the best pose exceeds 0.5 kcal/mol.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain avapritinib and the three lead compounds as reference standards; confirm identity and purity by LC-MS. Stage 2 (weeks 3–6): biochemical PDGFRA kinase assay against wild-type and D842V enzyme, n = 3 independent experiments, IC50 for each compound with avapritinib as the internal control in every run, plus detergent and KIT counter-screen controls. Stage 3 (weeks 7–9): build a D842V homology model from 5GRN, relax by molecular dynamics, and re-dock all compounds under the identical protocol; compare the two rankings. Stage 4 (weeks 10–12): analysis against the pre-registered criterion (rank-order agreement between docking and assay on the mutant enzyme) and write-up, including all negative results. The assay is a standard bench protocol; the pre-registration is the discipline that makes the result believable.

## 5. Limitations

1. **Docking only.** No kinase or cellular data were generated; a Vina score is not an IC50.
2. **Noise margin.** Only gaps above ~2 kcal/mol are resolved; the entire table spans 1.95 kcal/mol, so no ranking is resolved.
3. **Wrong-genotype confounder.** Docking was on wild-type PDGFRA; avapritinib's target is the D842V mutant, for which no experimental structure exists.
4. **Known actives only.** All four comparators are characterised PDGFRA inhibitors from ChEMBL; nothing new was discovered.
5. **Mixed assay formats.** The ChEMBL IC50 values may come from different assay formats, so the potency order is approximate.
6. **Single structure, rigid receptor.** One pocket, one conformation; Vina cannot model the activation-loop movement that defines D842V.
7. **No Pakistan data.** No local data on GIST incidence, PDGFRA testing, avapritinib availability or price in Pakistan were identified, and no local PDGFRA assay exists yet.
8. **Islamic canon gap.** No canonical Islamic medical work addresses PDGFRA or GIST; the principle invoked in §7 (preservation of health and public benefit) is a general one, and the sweep covered the available digitised canon, not every manuscript ever written.

## 6. Conclusion

At the 5GRN pocket of wild-type human PDGFRA, four known inhibitors and avapritinib span only 1.95 kcal/mol, the approved drug scores fourth, and the docking order correlates only weakly with measured potency (rho 0.40) — the weakest measured inhibitor docks second best. The honest conclusion is not that avapritinib is weak, but that Vina cannot rank these compounds at this pocket, that the pocket is the wrong genotype for the clinical question, and that any "better than avapritinib" claim from a single-structure wild-type docking run should be treated as noise until a D842V biochemical assay and a re-dock at a D842V model say otherwise. The next step is a bench assay, not a bigger docking run.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and the National Essential Medicines List committee.** Decision: whether to register and list avapritinib for PDGFRA D842V-mutant GIST. **Exact change: do not list on the basis of NAVIGATOR alone — commission a Pakistan GIST registry and a molecular-testing audit first, because the drug's value depends entirely on how many patients carry D842V and whether local laboratories can detect it, and neither number is known for Pakistan; until then, fund PDGFRA exon 18 testing at the existing molecular pathology laboratories so that the few patients who need avapritinib can be identified, and negotiate the price before listing, since an unnegotiated orphan-drug price will put it out of reach of the patients it was approved for.** Reversal condition: if a local registry finds D842V in more than 5% of GIST and a negotiated or generic price below the cost of one cycle of salvage chemotherapy, fast-track the listing. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: what to do with the docking result. **Exact change: run the 8–12-week D842V biochemical assay in §4.5 and the D842V-model re-dock before any "better than avapritinib" claim leaves the department, and teach the wild-type-structure confounder as a standard caution in docking practicals, rather than importing a docking score as a conclusion.** The Islamic principle behind both recommendations is *hifz al-sihha* (preservation of health) and *maslaha* (public benefit): Ibn Sina's *al-Qanun fi al-Tibb* puts regimen and prevention before drugs, and a treatment that only the rich can buy fails the public-benefit test — the policy must price the drug for the population it is meant to serve, not merely approve it.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. Genotype-driven efficacy divergence: avapritinib versus sunitinib in advanced GIST — a systematic review and meta-analysis. Front Pharmacol. 2026;17:1929242. doi:10.3389/fphar.2026.1929242.
2. Evans EK, Gardino AK, Kim JL, Hodous BL, Shutes A, Davis A, Zhu XJ, Schmidt-Kittler O, Wilson D, Wilson K, et al. A precision therapy against cancers driven by KIT/PDGFRA mutations. Sci Transl Med. 2017;9(414):eaao1690. doi:10.1126/scitranslmed.aao1690.
3. Heinrich MC, Jones RL, von Mehren M, Schöffski P, Serrano C, Kang YK, Cassier PA, Mir O, Eskens F, Tap WD, Rutkowski P, Chawla SP, Trent J, Tugnait M, Evans EK, Lauz T, Zhou T, Roche M, Wolf BB, Bauer S, George S. Avapritinib in advanced PDGFRA D842V-mutant gastrointestinal stromal tumour (NAVIGATOR): a multicentre, open-label, phase 1 trial. Lancet Oncol. 2020;21(7):935-946. doi:10.1016/S1470-2045(20)30269-2. PMID: 32615108.
4. Evaluation of the effectiveness and safety of avapritinib in real-world Spanish cases with gastrointestinal stromal tumor and D842V-PDGFRA mutation. Oncologist. 2025;30(5):oyaf062.
5. Metadynamics luteolin reveals conformational stabilization against avapritinib-resistant PDGFRα D842V/G680R GIST. Sci Rep. 2026;16:6534. doi:10.1038/s41598-026-36898-0.
6. RCSB Protein Data Bank. Crystal structure of PDGFRA in complex with WQ-C-159. PDB ID 5GRN, 1.77 Å, X-ray diffraction. https://www.rcsb.org/structure/5GRN
7. von Mehren M, Heinrich MC, Shi H, et al. Clinical efficacy comparison of avapritinib with other tyrosine kinase inhibitors in gastrointestinal stromal tumors with PDGFRA D842V mutation: a retrospective analysis of clinical trial and real-world data. BMC Cancer. 2021;21:291. doi:10.1186/s12885-021-08013-1.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-185-2026-12-09.json`; no additional data were generated. Target: human PDGFRA, UniProt P16234, ChEMBL target CHEMBL2007 (44 bioactivities retrieved). Structure: PDB 5GRN (1.77 Å); centre (−11.89, 4.16, −9.62), audited 0.01 Å from the centroid of co-crystallised ligand 748 (WQ-C-159, 44 atoms). Compounds: avapritinib (PubChem CID 118023034); CHEMBL4204794 is avapritinib (same formula C26H27FN10, same IC50 0.24 nM); CHEMBL3940697, CHEMBL3913766, CHEMBL3915941 (ChEMBL IDs only). Docking protocol: AutoDock Vina 1.2.7, centre (−11.89, 4.16, −9.62), box 22.5 Å, exhaustiveness 8, three poses per ligand.
