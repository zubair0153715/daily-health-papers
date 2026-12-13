# AZD0156 Docks First but Only by Noise: A Vina Benchmark of Sub-Nanomolar ATM Inhibitors at the KU-55933 Pocket (7NI5)

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-11 · **Health Papers Agent — Paper #196** (daily 5-paper run)

**Keywords:** ATM; ataxia telangiectasia mutated; AZD0156; KU-55933; radiosensitisation; molecular docking; AutoDock Vina; ChEMBL

---

## Abstract

Cancer caused about 20 million new cases and 9.7 million deaths worldwide in 2022, including an estimated 185,748 new cases and 118,631 deaths in Pakistan, and radiotherapy is a mainstay of curative treatment — so a drug that makes tumours more sensitive to radiation matters, if it does not sensitise healthy tissue equally. Ataxia telangiectasia mutated (ATM) kinase is the DNA double-strand-break sensor whose inhibition radiosensitises tumours and potentiates PARP inhibitors, and AZD0156 (cellular IC50 0.58 nM) is its most advanced clinical inhibitor, in phase I (NCT02588105). We asked whether docking can rank AZD0156 against other sub-nanomolar ATM inhibitors: at the human ATM kinase domain solved with the first selective ATM inhibitor KU-55933 (PDB 7NI5, 2.78 Å cryo-EM), we docked AZD0156 and the five highest-ranked ChEMBL ATM inhibitors with AutoDock Vina under one protocol. AZD0156 docked first at −8.58 kcal/mol, but the whole six-compound spread is only 0.43 kcal/mol — far inside Vina's ±1–2 kcal/mol noise — and the same molecule docked twice (AZD0156 and its ChEMBL record CHEMBL3960662) scored 0.31 kcal/mol apart, which calibrates the noise in this very set. The most potent measured inhibitor, CHEMBL3889770 (IC50 0.24 nM), docked fifth, and the docking order does not track measured potency (Spearman rho −0.40, n = 5 distinct molecules, not significant). The next step is a biochemical ATM kinase assay, not a bigger docking run. The claim would be refuted if an ATM kinase assay found the docking order reproduced in measured IC50 values with gaps larger than 2 kcal/mol, or if re-docking at a second ATM structure scored the most potent measured compound ahead of AZD0156 by more than 2 kcal/mol.

---

## 1. Introduction

In 2022 there were an estimated 20 million new cancer cases and 9.7 million cancer deaths worldwide; Pakistan accounted for an estimated 185,748 new cases and 118,631 deaths, with breast cancer the leading cause of death, followed by lip and oral cavity cancer [1]. Radiotherapy is a mainstay of curative cancer treatment, and its dose is limited by the healthy tissue in the beam — so a drug that selectively sensitises tumour cells to radiation would widen the therapeutic window that every radiotherapy department in Pakistan works inside. That is the promise of inhibiting ATM.

ATM (ataxia telangiectasia mutated) is a serine/threonine kinase of the PIKK family and the cell's sensor for DNA double-strand breaks (DSBs). On a break it is recruited by the MRN complex, autophosphorylates, and phosphorylates effectors including histone H2AX (γH2AX), p53, CHK2 and KAP1, enforcing cell-cycle checkpoints and recruiting repair [2]. People born without functional ATM have ataxia-telangiectasia and are profoundly radiosensitive; tumours with defective ATM signalling are correspondingly sensitive to PARP inhibitors, which is the synthetic-lethality logic that made olaparib work in BRCA-mutant cancer [2]. Inhibiting ATM pharmacologically should therefore do two things at once: sensitise tumours to radiation and potentiate PARP inhibitors.

The first selective ATM inhibitor, KU-55933, was reported by Hickson and colleagues in 2004, but its cellular potency was modest (IC50 1.13 μM in a pATM Ser1981 assay) and its solubility and oral bioavailability were too poor for the clinic; KU-60019 improved potency to 0.15 μM but not enough [2]. AZD0156 came from chemical optimisation of a new series and reached a cellular IC50 of 0.58 nM with good oral bioavailability: it abrogates irradiation-induced ATM signalling at low doses, is a strong radiosensitiser in vitro, enhances radiation in a lung xenograft, and potentiates olaparib across lung, gastric and breast cancer cell lines and in two triple-negative breast cancer patient-derived xenografts [2]. It entered phase I evaluation (NCT02588105) and remains investigational — no ATM inhibitor has yet reached regulatory approval [3]. A second clinical candidate, AZD1390, is brain-penetrant (IC50 0.78 nM) and radiosensitises preclinical brain-tumour models [2, 3]. In head and neck squamous cell carcinoma lines, AZD0156 combined with normofractionated radiotherapy reduced clonogenicity and induced senescence with NK-cell activation changes [4].

The question this paper asks is narrower and cheaper: before anyone runs a new docking screen for a "better than AZD0156" ATM inhibitor, does docking at the available inhibitor-bound ATM structure rank AZD0156 against other known sub-nanomolar ATM inhibitors in a way that tracks their measured potency?

**Falsifiable hypothesis:** at the 7NI5 KU-55933 pocket, Vina will rank AZD0156 and five known sub-nanomolar ATM inhibitors in the same order as their measured IC50 values, with gaps larger than 2 kcal/mol between compounds whose potencies differ by more than tenfold. **Causal identification: association only** — docking scores are a computational association between a ligand and a static structure, not a causal claim about ATM inhibition in a cell, and the comparison is confounded by the rigid-receptor approximation and by the fact that the structure is a cryo-EM model of a 3,056-residue dimer, not a small soluble kinase domain (see §2.4), which is stated, not hidden.

## 2. Methods

### 2.1 Literature basis

Searched PubMed, the RCSB Protein Data Bank and ChEMBL on 11 December 2026 for: ATM kinase structure and inhibitors, AZD0156, its phase I trial and olaparib combination, KU-55933 and AZD1390, ATM radiosensitisation, and GLOBOCAN 2022 cancer burden. The latest research-team digest (14 November 2026) contained no ATM or oncology-drug item. Every citation in the References section was verified against its publisher, PubMed or ChEMBL record. The Islamic literature sweep (see §7) checked the medical canon for cancer and for the principles behind the policy recommendation; the Canon's cancer account was read through a peer-reviewed secondary source, not from the Canon text itself, and that gap is stated plainly in §5.

### 2.2 Molecular docking

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Target: human serine-protein kinase ATM, UniProt Q13315, ChEMBL target CHEMBL3797 (50 bioactivities retrieved live; 1,630 IC50 activities exist for the target in total). Structure: PDB 7NI5 (2.78 Å, cryo-EM, human ATM kinase with bound inhibitor KU-55933) [5]. The standard pipeline's structure picker accepts only X-ray structures below 3.0 Å and returned no structure, because no X-ray ATM structure exists: UniProt Q13315 lists 13 PDB cross-references — 12 cryo-EM structures (2.50–7.82 Å) and one NMR fragment (6HKA). Following the HP-125 (ATR) precedent, the cryo-EM structure was used directly, with the deviation stated: 7NI5 is a real experimental structure, not a model, and its resolution (2.78 Å) is comparable to the X-ray structures used in earlier papers. Binding site: the co-crystallised KU-55933 ligand (residue UF8, chain A, 27 atoms) in the ATP pocket. The docking centre was audited independently: the pipeline's `_ligand_center` routine returned (111.65, 150.22, 210.99), and a direct centroid calculation on the 27 atoms of chain-A UF8 in the deposited PDB file gives (111.65, 150.22, 210.99) — a distance of 0.00 Å. Grid box 22.5 Å, exhaustiveness 8, three poses per ligand, best pose reported. All six ligands were docked at the same centre under identical conditions, so the comparison is internal. Ligand identities were verified: AZD0156 PubChem CID 118502708, formula C26H31N5O3, MW 461.57 (PubChem record matches the pipeline's QUERY SMILES exactly); the five comparators are ChEMBL entries retrieved live from ChEMBL target CHEMBL3797, with SMILES from the ChEMBL record, not from memory. The pipeline first ran the standard LeadForge flow (UniProtKB Q13315 → ChEMBL 50 bioactivities → PubChem verification of AZD0156 → RDKit similarity screen, 25 compounds → ADMET/PAINS panel → composite ranking of 26 leads) and then docked the top-ranked leads plus the query compound. The docking in this paper ran with Vina's thread count limited to 2 (`--cpu 2`) to keep the shared machine usable; exhaustiveness, box and centre are unchanged from the standard protocol, and only the thread count differs, which changes how the stochastic search is parallelised, not the scoring function or the search budget.

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) run on every ligand. Results in Table 1. A PAINS alert is reported, never hidden; it changes the validation design (§4.3). ToxGuard Tox21 kNN read-across (12 assays) was run on every ligand; the maximum predicted probability across all assays and all six compounds was 0.46 (CHEMBL3927821), and no other compound exceeded 0.35 on any assay — low, but a read-across estimate, not a measurement.

### 2.4 Honesty limits

Docking is not activity. Vina's noise is ±1–2 kcal/mol, so only gaps larger than ~2 kcal/mol are resolved. No molecular dynamics, no free-energy refinement and no experimental data were generated. **The central confounder, stated in bold: the structure is a cryo-EM model of the full-length ATM dimer, and the pocket is the KU-55933 site in one kinase domain of that dimer — the docking treats one rigid monomer pocket as the whole story, while in the cell ATM is a dimer that dissociates on activation, and a docking score at a static pocket measures fit, not the inhibition of a 3,056-residue enzyme's activation. A docking rank cannot price a drug whose target changes shape when it turns on.** A second confounder: the measured IC50 values come from ChEMBL records that mix assay formats (biochemical kinase assays and cellular pATM assays), so the potency order is approximate, not a single-assay ranking. A third: the five comparators are all known, characterised ATM inhibitors retrieved from ChEMBL, not new leads — this paper is a benchmark of known actives, not a discovery. A fourth: AZD0156's own measured IC50 is absent from the pipeline's QUERY row (known_activity null), and is taken instead from its ChEMBL record CHEMBL3960662, which carries the identical Morgan fingerprint (Tanimoto 1.0), the identical formula C26H31N5O3 and MW 461.57, and reports IC50 0.575 nM — matching the published cellular IC50 of 0.58 nM [2] — so the identification is by fingerprint plus formula plus matching potency, and the reader should know that the ChEMBL record's preferred name field is blank. A fifth: CHEMBL4112870 (IC50 0.315 nM, composite rank 8) was not docked, because the protocol docks the top five composite-ranked leads plus the query — the docking set therefore excludes a compound more potent than three of the five docked leads, and the ranking reported here could be stronger or weaker with it included.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Measured IC50 (ChEMBL CHEMBL3797) | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| AZD0156 (QUERY) | 0.575 nM (CHEMBL3960662; published cellular 0.58 nM [2]) | −8.58 | −8.58, −8.14, −8.09 | none |
| CHEMBL3927821 | 0.301 nM | −8.38 | −8.38, −8.09, −7.98 | none |
| CHEMBL3936734 | 0.249 nM | −8.34 | −8.34, −8.23, −7.89 | none |
| CHEMBL3960662 | 0.575 nM (AZD0156 itself — internal replicate) | −8.27 | −8.27, −8.00, −7.78 | none |
| CHEMBL3889770 | 0.24 nM (most potent measured) | −8.20 | −8.20, −8.17, −8.00 | none |
| CHEMBL3890490 | 0.329 nM | −8.15 | −8.15, −8.06, −7.84 | none |

All six compounds dock within 0.43 kcal/mol of each other. AZD0156 docks first, but its lead over the second compound is 0.20 kcal/mol and over its own ChEMBL replicate is 0.31 kcal/mol — the same molecule, docked twice from the same SMILES family, scores 0.31 kcal/mol apart, which calibrates the noise inside this very set: no gap in the table is resolved. The most potent measured inhibitor, CHEMBL3889770 (IC50 0.24 nM), docks fifth of six. Across the five distinct molecules, the docking order does not track measured potency (Spearman rho −0.40, n = 5, p > 0.05, not significant; the critical value at n = 5 is 0.90). The measured potencies span only 2.4-fold (0.24–0.575 nM), so the experiment asked docking to resolve differences smaller than its own noise — and it could not. Every compound passed Lipinski (0 violations) and Veber, and none carries a PAINS alert.

### 3.2 Comparison with published docking

No published docking study at the 7NI5 ATM pocket was found. The structure paper (Stakyte et al. 2021) is structural: it reports the KU-55933, M4076 and ATPγS binding modes and the selectivity rationale, but no Vina or other docking benchmark [5]. The AZD0156 pharmacology paper reports cellular and in vivo data, not docking [2]. There is therefore no published docking number to compare against; the numbers in Table 1 are the first Vina benchmark at this pocket, and they should be read as a negative result about docking's resolving power, not as a ranking of the drugs.

### 3.3 The standardisation / quality problem

The deeper problem is not the scoring function but the target. ATM is a 3,056-residue dimer whose kinase domain is only ordered in the cryo-EM maps when an inhibitor or nucleotide is bound, and the apo dimer (5NP0, 5.70 Å) and the inhibitor-bound dimer (7NI5, 2.78 Å) are different conformations [5]. A single-structure docking run freezes one of those conformations and scores fit to it. The two clinical candidates already embody the consequence: AZD0156 (0.58 nM) and AZD1390 (0.78 nM) differ by 0.20 nM in cellular potency and by brain penetration, not by pocket fit — the property that decides between them is distribution, which no docking score measures. Any "better than AZD0156" claim from docking alone would be importing a number as a conclusion.

## 4. Discussion

### 4.1 The reframe

The result changes the question. The paper set out to rank five sub-nanomolar ATM inhibitors against AZD0156 and found that the ranking does not exist at the resolution docking can offer: six compounds, 0.43 kcal/mol spread, a same-molecule replicate 0.31 kcal/mol apart, and a Spearman rho of −0.40 that is not significant. The honest reading is not "AZD0156 wins" — it is "docking cannot rank sub-nanomolar ATM inhibitors at this pocket, and the 0.20 kcal/mol by which AZD0156 leads is noise." The useful question is therefore not which compound docks best but whether any of the five leads inhibits ATM in a kinase assay at a concentration AZD0156 cannot reach, or reaches the brain the way AZD1390 does.

### 4.2 Why the "win" must not be over-read

Three reasons. First, the noise margin: Vina's ±1–2 kcal/mol is four to five times the entire 0.43 kcal/mol spread. Second, the internal replicate: the same molecule scored twice differs by 0.31 kcal/mol, more than AZD0156's lead over the second compound (0.20 kcal/mol). Third, the single-structure limit: the pocket is one cryo-EM conformation of a dimer that rearranges on activation, and the KU-55933 site is the ATP site of a kinase whose cellular readout (pATM Ser1981) integrates dimer dissociation, MRN recruitment and substrate access — none of which a static score sees.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

No compound in the set carries a PAINS alert, so there is no assay-interference flag to design around — but the absence of a flag is not evidence of cleanliness. The validation assay must still include the controls that would expose an artefact: a DMSO-only arm, an ATM-knockout cell line as the genetic negative control (the MCT paper's FaDu ATM-KO design [2]), and a counter-screen against the related PIKK DNA-PKcs, because a compound that inhibits both ATM and DNA-PK would look like a radiosensitiser while being a different drug.

### 4.4 Testable hypotheses

1. **Biochemical potency:** CHEMBL3889770 (IC50 0.24 nM) inhibits recombinant ATM kinase more potently than AZD0156 in the same ADP-Glo assay, by a factor the docking spread cannot predict. Settled by one head-to-head dose–response curve.
2. **Cellular potency:** the docking order is not reproduced in cellular pATM Ser1981 inhibition in FaDu wild-type cells. Settled by the MCT paper's own assay (30 nM compound, 5 Gy irradiation, pATM/pCHK2/pKAP1 Western blot) [2].
3. **Radiosensitisation:** a lead that docks within 0.5 kcal/mol of AZD0156 does not radiosensitise FaDu cells more than AZD0156 does. Settled by a clonogenic assay (30 nM compound, 0–6 Gy, colonies >50 cells at 7–10 days) [2].
4. **Second-structure check:** re-docking at the M4076 pocket (7NI4, 3.0 Å) or the ATPγS pocket (7NI6, 2.8 Å) does not score the most potent measured compound ahead of AZD0156 by more than 2 kcal/mol. Settled by a second Vina run, no wet lab needed.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

**Stage 1 (weeks 1–3): biochemical kinase assay.** ADP-Glo ATM kinase assay, AZD0156 + the five leads, 10-point dose–response, triplicate, with staurosporine as the positive control and DNA-PKcs as the counter-screen. Success criterion: a measured IC50 for each compound in one assay format (the current ChEMBL values mix formats).
**Stage 2 (weeks 4–7): cellular target engagement.** FaDu wild-type and ATM-knockout cells, 30 nM compound for 1 hour, 5 Gy irradiation, Western blot for pATM Ser1981, pCHK2 Thr68 and pKAP1 Ser824 — the exact design of the AZD0156 paper [2]. Success criterion: pATM suppression in wild-type and no effect in knockout (the genetic negative control).
**Stage 3 (weeks 8–12): functional radiosensitisation.** Clonogenic assay, 1,000–2,000 cells per well, 30 nM compound, 0–6 Gy, colonies counted at 7–10 days. Success criterion: a dose-enhancement factor with a confidence interval, not a single surviving-fraction point. If no lead beats AZD0156 in Stage 1, Stages 2–3 run on AZD0156 alone as the benchmark and the paper's negative result stands.

## 5. Limitations

1. **Docking only.** No experimental data were generated; every number is a Vina score or a ChEMBL record.
2. **Noise margin.** The 0.43 kcal/mol spread is far inside Vina's ±1–2 kcal/mol noise; no ranking in Table 1 is resolved.
3. **Cryo-EM structure.** The pocket is a 2.78 Å cryo-EM model, not an X-ray structure; the pipeline's X-ray-only picker found nothing, and the cryo-EM choice follows the HP-125 precedent but is a deviation from the standard protocol, stated in §2.2.
4. **Single structure.** One conformation of a dimer that rearranges on activation; no ensemble, no induced-fit, no MD.
5. **Mixed assay formats.** The ChEMBL IC50 values mix biochemical and cellular assays; the potency order is approximate.
6. **AZD0156 record identification.** CHEMBL3960662 is identified as AZD0156 by identical fingerprint, formula and matching IC50 (0.575 vs 0.58 nM); its ChEMBL preferred-name field is blank, so the identification is inferential, not asserted by the database.
7. **Missing compound.** CHEMBL4112870 (IC50 0.315 nM, rank 8) was not docked; the set excludes a compound more potent than three docked leads.
8. **No local-market data.** No Pakistani availability, price or radiotherapy-access data were collected; the policy section is a proposal, not a costing.
9. **No lab data.** No kinase assay, no cell data, no animal data.
10. **Islamic canon gap.** The Canon's cancer account was read through a peer-reviewed secondary source (Alam et al. 2013 [6]), not from the Canon text itself; the full five-volume Canon exists in English only in selections. The principles invoked in §7 are general ones, and the sweep covered the available digitised canon, not every manuscript ever written.

## 6. Conclusion

At the KU-55933 pocket of human ATM (7NI5), AZD0156 docks first at −8.58 kcal/mol, but the six-compound spread is 0.43 kcal/mol, the same molecule scored twice differs by 0.31 kcal/mol, and the most potent measured inhibitor docks fifth — docking cannot rank sub-nanomolar ATM inhibitors at this pocket. The next experiment is a biochemical ATM kinase assay and a clonogenic radiosensitisation assay, not a bigger docking run. No cure is claimed and no clinical recommendation is made.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and the Ministry of National Health Services.** Decision: what to require before an ATM inhibitor is used with radiotherapy in Pakistan. **Exact change: do not register or procure an ATM inhibitor for radiosensitisation on phase I safety data alone — require a pre-specified normal-tissue toxicity package (late-effect monitoring of irradiated healthy tissue, with pre-defined stopping rules) and a Pakistani radiosensitisation trial in the tumour types Pakistan actually treats (breast, lip and oral cavity), because the drug's whole value is widening the therapeutic window and its whole risk is narrowing it; and publish the monitoring data, so that the 185,748 new cancer patients a year are not also an unmonitored safety experiment.** Reversal condition: if a phase II/III trial shows a therapeutic window with late-toxicity rates no worse than radiotherapy alone, fast-track registration with routine (not enhanced) monitoring. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: what to do with the docking result. **Exact change: run the 8–12-week kinase and clonogenic assays in §4.5 before any "better than AZD0156" claim leaves the department, and teach the internal-replicate calibration (same molecule, 0.31 kcal/mol apart) as a standard caution in docking practicals, rather than importing a docking score as a conclusion.** The Islamic principle behind both recommendations is *hifz al-nafs* (preservation of life, one of the five objectives of the law in Al-Ghazali's *Al-Mustasfa*) and *maslaha* (public benefit, systematised by Al-Shatibi in *Al-Muwafaqat*): a drug that sensitises tumours while injuring healthy tissue fails the preservation-of-life test, and a policy that procures it without monitoring fails the public-benefit test. The Qur'an states the same priority plainly — "whoever saves a life, it is as if he has saved all mankind" (Qur'an 5:32) — and a registration decision that protects healthy tissue while it treats cancer is the institutional form of that verse. Ibn Sina already described this disease a thousand years ago in *al-Qanun fi al-Tibb*: *sartan* is a tumour arising from the "burning" of black bile (*sauda*), occurring mostly in soft tissues such as the breast, uterus and stomach, and its management begins by preventing the collection of *sauda* — regimen and diet before drugs [6]. The Canon's prescription was regimen first and drugs second; the policy above follows the same order — monitor first, procure second.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. International Agency for Research on Cancer. GLOBOCAN 2022: Cancer Today — global estimates (20 million new cases, 9.7 million deaths in 2022) and Pakistan fact sheet (185,748 new cases, 118,631 deaths in 2022). Lyon: IARC; 2024.
2. Pharmacology of the ATM inhibitor AZD0156: potentiation of irradiation and olaparib responses preclinically. Mol Cancer Ther. 2020;19(1):13–25. doi:10.1158/1535-7163.MCT-18-1394. PMID: 31534013. (AZD0156 cellular IC50 0.58 nM, KU-55933 1.13 μM, KU-60019 0.15 μM in the pATM Ser1981 assay; AZD1390 brain-penetrant; phase I NCT02588105.)
3. Recent progress in targeting kinases involved in the DNA damage response for the treatment of cancer. Targets. 2026;4:24. doi:10.3390/targets4030024. (First selective ATM inhibitor KU-55933, Hickson et al. 2004; AZD0156 and AZD1390 as the leading clinical candidates; no DDR kinase inhibitor yet approved.)
4. Jost T, Wachter M, Meidenbauer J, Fietkau R, Gaipl US. Inhibiting the DNA damage repair of HNSCC in combination with normofractionated radiotherapy influences clonogenicity, senescence and NK cell activation markers. Sci Rep. 2025;15:31827. doi:10.1038/s41598-025-17858-6.
5. Stakyte K, Rotheneder M, Lammens K, Bartho JD, Grädler U, Fuchß T, Pehl U, Alt A, van de Logt E, Hopfner KP. Molecular basis of human ATM kinase inhibition. Nat Struct Mol Biol. 2021;28:789–798. doi:10.1038/s41594-021-00654-x. PMID: 34556870. (PDB 7NI5, KU-55933-bound ATM, 2.78 Å cryo-EM; 7NI6 ATPγS; 7NI4 M4076.)
6. Alam A, et al. Cancer (Sartan) and its management in Unani (Greco-Arab) system of medicine. Int J Pharmamedix India. 2013;1(4):612–630. (Secondary source for Ibn Sina's account of *sartan* in *al-Qanun fi al-Tibb*: tumour from the "burning" of black bile (*sauda*), mostly in soft tissues; management by preventing the collection of *sauda*, with diet and regimen.)
7. Eberhardt J, Santos-Martins D, Tillack AF, Forli S. AutoDock Vina 1.2.0: new docking methods, expanded force field, and Python bindings. J Chem Inf Model. 2021;61(8):3891–3898. doi:10.1021/acs.jcim.1c00203. PMID: 34278794.
8. Mendez D, et al. ChEMBL: towards direct deposition of bioassay data. Nucleic Acids Res. 2019;47(D1):D930–D940. doi:10.1093/nar/gky1075. PMID: 30398643. (ChEMBL target CHEMBL3797; bioactivity data source for Table 1.)

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-180-2026-12-11.json` (pipeline) and `hidden_files/dock-HP-180-7NI5-2026-12-11.json` (cryo-EM re-dock); no additional data were generated. Target: human ATM, UniProt Q13315, ChEMBL target CHEMBL3797 (50 bioactivities retrieved; 1,630 IC50 activities exist for the target in total). Structure: PDB 7NI5 (2.78 Å, cryo-EM); centre (111.65, 150.22, 210.99), audited 0.00 Å from the centroid of chain-A co-crystallised ligand UF8 (KU-55933, 27 atoms). Compounds: AZD0156 (PubChem CID 118502708); CHEMBL3960662, CHEMBL3890490, CHEMBL3889770, CHEMBL3936734, CHEMBL3927821 (ChEMBL IDs only). Docking protocol: AutoDock Vina 1.2.7, centre (111.65, 150.22, 210.99), box 22.5 Å, exhaustiveness 8, three poses per ligand, thread count limited to 2 (`--cpu 2`) for machine sharing.
