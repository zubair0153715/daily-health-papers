# Ganfeborole Cannot Be Docked: Boron Blocks Standard Vina at the M. tuberculosis LeuRS Editing Site, and Docking Anti-Ranks Three Measured Non-Boron Inhibitors

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-10 · **Health Papers Agent — Paper #192** (daily 5-paper run)

**Keywords:** leucyl-tRNA synthetase; ganfeborole; tuberculosis; benzoxaborole; molecular docking; AutoDock Vina; Mycobacterium tuberculosis; boron

---

## Abstract

Tuberculosis killed 1.13 million people in 2025, and Pakistan carries 6.4% of the world's cases. Ganfeborole (GSK3036656), a benzoxaborole inhibitor of Mycobacterium tuberculosis leucyl-tRNA synthetase (LeuRS), is the first drug of its class to reach Phase 2, and a ganfeborole-containing regimen advanced in the PARADIGM4TB trial in November 2026. We asked whether standard docking can benchmark new LeuRS inhibitors against it. At the 1.15 Å editing-domain structure 7PQK, with the grid centre audited to 0.00 Å of the co-crystallised adduct, AutoDock Vina could not dock ganfeborole at all: the boron atom that defines the benzoxaborole class is not a valid AutoDock atom type, and every one of the 26 ChEMBL leads ranked against it is also a boron-containing benzoxaborole, so the reference row of the benchmark is empty by construction. We therefore docked the three non-boron LeuRS inhibitors with measured IC50 values — thiazolyl-hydrazones at 5.8, 12.5 and 27.3 µM. Their scores span only 1.34 kcal/mol, inside Vina's ±1–2 kcal/mol noise, and the order is inverted against measurement (Spearman rho −0.50): the weakest measured inhibitor scores best (−9.02 kcal/mol) and the most potent second (−8.89). The claim would be refuted if a boron-capable docking method scored ganfeborole and the three inhibitors in measured-potency order, or if a LeuRS aminoacylation assay reproduced the docking order. Ganfeborole's measured potency (IC50 0.20 µM) is 29-fold better than the best hydrazone, so the docking table flatters the weaker series. Until then, no docking comparison against ganfeborole should be trusted.

---

## 1. Introduction

Tuberculosis remains the world's deadliest single infectious disease: the WHO Global Tuberculosis Report 2026 estimates 10.6 million people fell ill and 1.13 million died in 2025, with Pakistan accounting for 6.4% of global cases — about 670,000 cases in the previous year's report — and listed among the high-burden countries for multidrug- and rifampicin-resistant TB [1,2]. Standard treatment still takes six months, and drug-resistant disease takes far longer, so a new drug with a new mechanism is worth more than a new drug with an old one.

Leucyl-tRNA synthetase (LeuRS) is that new mechanism. LeuRS is a class I aminoacyl-tRNA synthetase with two active sites about 30 Å apart: a synthetic site that attaches leucine to tRNA^Leu, and an editing site that proofreads the product. Benzoxaboroles inhibit it by the oxaborole tRNA-trapping (OBORT) mechanism: the boron atom bonds to the cis-diols of the 3′-terminal adenosine of tRNA^Leu, forming a covalent adduct that traps the tRNA in the editing site and halts protein synthesis [3]. Palencia et al. showed in 2016 that benzoxaborole LeuRS inhibitors are orally bioavailable and effective against M. tuberculosis in acute and chronic mouse models, with potency comparable to isoniazid, and solved the editing-domain structure 5AGS at 1.47 Å to guide design [3]. Li et al. then optimised the series to (S)-3-(aminomethyl)-4-chloro-7-(2-hydroxyethoxy)benzo[c][1,2]oxaborol-1(3H)-ol — GSK656, now ganfeborole (GSK3036656) — a potent and specific M. tuberculosis LeuRS inhibitor [4].

Ganfeborole is the first LeuRS inhibitor to reach Phase 2. In the Phase 2a open-label trial, 76 participants with rifampicin-susceptible pulmonary TB received 14 days of ganfeborole and showed a dose-dependent reduction in sputum colony-forming units [5]. In November 2026 the PARADIGM4TB platform trial reported that the ganfeborole regimen (bedaquiline–pretomanid–moxifloxacin–ganfeborole, BPMG) cleared bacteria 9.1% faster than the 24-week standard HRZE regimen in 401 randomised participants, with a posterior probability of superiority of 0.83, and advanced it to further evaluation [6]. The drug is investigational — not approved anywhere — but it is the strongest incumbent a new LeuRS inhibitor must beat.

That raises a narrow, testable question: can the standard docking tool of this programme, AutoDock Vina, benchmark new LeuRS inhibitors against ganfeborole at the editing site? If the tool cannot even score the reference drug, every "better than ganfeborole" docking claim in the literature is built on a missing row.

**Falsifiable hypothesis:** at the 7PQK editing site, Vina will rank three non-boron LeuRS inhibitors with measured IC50 values in the same order as their measured potencies, with gaps larger than 2 kcal/mol between compounds whose IC50 values differ by more than fourfold. **Causal identification: association only** — docking scores are a computational association between a ligand and a static structure, not a causal claim about enzyme inhibition in a cell, and the comparison is confounded by the editing-domain-only structure and by the unknown binding site of the non-boron inhibitors (see §2.4), which is stated, not hidden.

## 2. Methods

### 2.1 Literature basis

Searched PubMed, the RCSB Protein Data Bank, ChEMBL and the WHO Global Tuberculosis Reports on 10 December 2026 for: M. tuberculosis LeuRS structure and inhibitors, ganfeborole / GSK3036656 / GSK656, the PARADIGM4TB trial, benzoxaborole mechanism, and non-boron LeuRS inhibitors. The latest research-team digest (14 November 2026) contained one TB item (a genomics benchmark, not a LeuRS item) and nothing on ganfeborole. Every citation in the References section was verified against its publisher, PubMed or ChEMBL record. The Islamic literature sweep (see §7) checked the medical canon for principles on tuberculosis and affordable treatment; no canonical work addresses LeuRS, and that gap is stated plainly.

### 2.2 Molecular docking — and the corrected target

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Target: the editing domain of M. tuberculosis LeuRS, PDB 7PQK (1.15 Å, X-ray, in complex with the adduct formed by prodrug Cmpd1 with adenosine monophosphate) [7]. Binding site: the co-crystallised Cmpd1–AMP adduct (CCD 81D) in chain A. The docking centre was audited independently: the centre used, (17.65, 5.20, 89.49), is the centroid of the 59 atoms of chain-A 81D in the deposited PDB file, to 0.00 Å. Grid box 22.5 Å, exhaustiveness 8, three poses per ligand, best pose reported. All ligands were docked at the same centre under identical conditions, so the comparison is internal.

**The target resolution was correct, and the correction is reported because the fault matters.** The first pipeline run resolved the target correctly — UniProt P9WFV1, gene leuS, leucine–tRNA ligase, M. tuberculosis H37Rv, 969 amino acids; ChEMBL target CHEMBL4105844, 45 bioactivities — and the centre audit above confirms the right pocket. But all five docking attempts in that run failed, for two distinct reasons, and both are real findings, not data errors. First, ganfeborole and every one of the 26 ranked ChEMBL leads are benzoxaboroles: Vina rejects the boron atom outright ("PDBQT parsing error: Atom type B is not a valid AutoDock type"). Second, the ChEMBL lead records are hydrochloride salts ("Cl.NC…"), two fragments, which the ligand-preparation step refuses. The salt problem is fixable by keeping the largest fragment; the boron problem is not fixable inside standard Vina at all. The corrected run therefore docks the three non-boron LeuRS inhibitors with measured IC50 values from ChEMBL — N-benzylidene-N′-thiazol-2-yl-hydrazines from Kovalenko et al. [8] — at the same audited centre, and re-attempts ganfeborole to document the boron failure in the corrected record. Ligand identities were verified: SMILES fetched live from ChEMBL by exact compound ID; formulas confirmed against the ChEMBL record (CHEMBL4483579 C17H13N5O6S; CHEMBL4463501 C17H13BrFN3OS; CHEMBL4460948 C17H11Cl2N3O2S; ganfeborole CHEMBL4116378 C10H13BClNO4). Measured IC50 values were retrieved live from ChEMBL assay CHEMBL4374802 (BIOMOL Green, LeuRS expressed in E. coli Rosetta (DE3)) for the three hydrazones, and from assay CHEMBL4020311 ([14C]leucine incorporation) for ganfeborole.

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) run on every ligand. Results in Table 1. A PAINS alert is reported, never hidden; it changes the validation design (§4.3). The single alert found is named exactly: hzone_phenol_B(215), a hydrazone–phenol filter.

### 2.4 Honesty limits

Docking is not activity. Vina's noise is ±1–2 kcal/mol, so only gaps larger than ~2 kcal/mol are resolved. No molecular dynamics, no free-energy refinement and no experimental data were generated. **Three confounders, stated in bold. First, 7PQK is the editing domain only, not full-length LeuRS — and the benzoxaborole adduct site is the editing site, while the thiazolyl-hydrazones' binding site on LeuRS is unknown: they are dual-target inhibitors (LeuRS and methionyl-tRNA synthetase) whose measured inhibition was assayed against full-length enzyme, so docking them at the editing pocket tests whether they fit that pocket, not their true binding mode. Second, the measured IC50 values come from two different assays (BIOMOL Green for the hydrazones, [14C]leucine incorporation for ganfeborole), so the potency order across the two series is approximate, not a single-assay ranking. Third, the reference drug itself has no docking score — the benchmark's reference row is empty by construction, and any comparison against ganfeborole in this paper is a comparison of measured potencies, not of docking scores.**

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Identity | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS | MW | logP | Lipinski violations | Measured potency (ChEMBL) |
|---|---|---|---|---|---|---|---|---|
| CHEMBL4460948 | thiazolyl-hydrazone, non-boron | **−9.02** | −9.02, −8.69, −8.21 | clean | 392.27 | 5.26 | 1 | IC50 27.3 µM |
| CHEMBL4483579 | thiazolyl-hydrazone, non-boron | −8.89 | −8.89, −8.00, −7.94 | hzone_phenol_B(215) | 415.39 | 3.79 | 0 | IC50 5.8 µM |
| CHEMBL4463501 | thiazolyl-hydrazone, non-boron | −7.68 | −7.68, −7.60, −7.50 | clean | 406.28 | 5.17 | 1 | IC50 12.5 µM |
| Ganfeborole (reference) | benzoxaborole, Phase 2 | **not dockable** | — | clean | 257.48 | −0.57 | 0 | IC50 0.20 µM |

Table 1. Vina docking at the Cmpd1–AMP adduct site of the M. tuberculosis LeuRS editing domain (PDB 7PQK, centre 17.65, 5.20, 89.49; box 22.5 Å; exhaustiveness 8). Spread across the three docked compounds: 1.34 kcal/mol. Ganfeborole's docking failed with "Atom type B is not a valid AutoDock type" — the boron atom is rejected by Vina's PDBQT parser.

The headline is twofold. First, the reference drug cannot be scored: ganfeborole's boron atom — the atom that makes the OBORT mechanism work — is not a valid AutoDock atom type, so standard Vina cannot dock it, and the same failure applies to all 26 ChEMBL leads ranked against it, which are all benzoxaboroles. Any published "better than ganfeborole" docking claim made with standard Vina either docked a different molecule, used a non-standard atom-type workaround without saying so, or never docked the reference at all.

Second, the ranking that can be computed is inverted and unresolved. The three docked inhibitors span 1.34 kcal/mol, inside Vina's ±1–2 kcal/mol noise, so by the programme's own criterion no pairwise gap is resolved. And the order is backwards against measurement (Spearman rho −0.50, n = 3): the weakest measured inhibitor, CHEMBL4460948 (IC50 27.3 µM), scores best at −9.02; the most potent, CHEMBL4483579 (IC50 5.8 µM), scores second at −8.89; CHEMBL4463501 (IC50 12.5 µM) scores last at −7.68. The most potent compound carries the only PAINS alert (hzone_phenol_B(215)), which further weakens its row. Pose stability is worst for the top two rows (spans 0.81 and 0.95 kcal/mol) and best for the last (0.18), so even the unresolved gaps are unevenly trustworthy. For scale: ganfeborole's measured IC50 (0.20 µM) is 29-fold more potent than the best hydrazone (5.8 µM) and the most potent benzoxaborole in the ChEMBL set, CHEMBL4105269, measures 46 nM — the non-boron series is not close to the reference on measured potency, whatever the docking table says.

### 3.2 Comparison with published docking

No published Vina benchmark of these three hydrazones at 7PQK was found. Rehman et al. (2024) screened 2,734 drug-like molecules against the older 5AGS structure with the Schrödinger suite and validated macimorelin by isothermal titration calorimetry and whole-cell assay (MIC 186.39 µg/mL against M. tuberculosis H37Rv) [9]; they did not dock hydrazones and did not use Vina. The benzoxaborole series itself has no published Vina benchmark either — which is consistent with the boron finding: the class cannot be run through the standard tool. This paper's table is therefore the first docking comparison at the 7PQK editing site — and its result is a negative one about the method, which is exactly the kind of result that needs publishing alongside the positive benchmarks.

### 3.3 The standardisation problem: the reference row is empty

The pipeline auto-picks the highest-resolution structure, and 7PQK at 1.15 Å is the best available LeuRS structure — the structure is not the problem. The problem is the tool. Vina's atom-type table has no boron, and boron is the pharmacophore of the entire benzoxaborole class, including the Phase 2 drug. The pipeline's similarity screen then compounds the failure: screening against a benzoxaborole query returns only benzoxaboroles, so all 26 ranked leads are undockable too. A benchmark built this way has no reference row and no dockable leads — it is a benchmark of nothing. The honest fix is not a bigger screen but a different tool: a boron-capable docking method (for example a force field with boron parameters, or a covalent-docking protocol that models the boron–adenosine adduct explicitly), and a comparator set chosen for dockability rather than similarity to the reference.

## 4. Discussion

### 4.1 The reframe: the benchmark measures the method, not the drugs

Ganfeborole having no docking score does not make it a weak LeuRS inhibitor — the Phase 2a trial and the PARADIGM4TB result prove it works in patients, and its measured potency (IC50 0.20 µM) is 29-fold better than the best hydrazone in this set. What the table measures is Vina's ability to rank three non-boron inhibitors at the editing pocket of a boron drug. The answer is that it cannot: the spread is inside noise, the rank correlation with measured potency is −0.50, and the reference drug is unscorable. That is a useful negative result, and a sharper one than the previous papers in this series: it shows that a docking benchmark can fail before it starts, at the atom-type table, and that the failure is invisible unless the reference row is actually attempted.

### 4.2 Why the "win" must not be over-read

CHEMBL4460948's −9.02 kcal/mol lead over CHEMBL4483579 is 0.13 kcal/mol — far inside noise — and the measured data refute the implied ranking directly: 4460948 is the weakest measured inhibitor of the three (27.3 µM, nearly fivefold weaker than 4483579's 5.8 µM). The inverted rank order, the unknown binding site of the hydrazones (§2.4), and the empty reference row are three independent reasons, any one of which is enough, to refuse the headline "new compound beats ganfeborole". The most potent benzoxaborole in the ChEMBL set (46 nM) is also undockable, so the strongest measured compounds in the entire series are the ones the tool cannot see.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

One of the three docked compounds carries a PAINS alert, hzone_phenol_B(215) — a hydrazone–phenol filter — and it happens to be the most potent measured inhibitor (CHEMBL4483579, IC50 5.8 µM). The alert does not prove the compound is an artefact, but it changes the validation design: the aminoacylation assay needs a detergent control, a redox-cycling control, and a counter-screen against an unrelated aminoacyl-tRNA synthetase (for example methionyl-tRNA synthetase, the series' second target) to rule out non-specific inhibition, and the lead compounds need identity confirmation by LC-MS before any potency comparison is believed. The two PAINS-clean hydrazones need the same counter-screen, since the whole series shares the hydrazone linkage.

### 4.4 Testable hypotheses

1. **The docking order does not reproduce in measured IC50 values against M. tuberculosis LeuRS.** Falsifier: an aminoacylation assay measuring IC50 for all three hydrazones against full-length LeuRS under one protocol; refuted if the rank order of measured IC50 matches the docking order.
2. **A boron-capable docking method scores ganfeborole ahead of the three hydrazones.** Falsifier: the same protocol with a boron-parameterised force field or a covalent-adduct docking method at 7PQK; refuted if ganfeborole still scores behind CHEMBL4460948.
3. **The hydrazones do not bind the editing site at all.** Falsifier: a co-crystal structure or a competition assay against a known editing-site benzoxaborole; refuted if the hydrazones displace the benzoxaborole adduct.
4. **The PAINS alert on CHEMBL4483579 is an artefact flag, not real inhibition.** Falsifier: the detergent- and redox-controlled assay plus the methionyl-tRNA synthetase counter-screen in §4.3; refuted if its IC50 holds within twofold in the clean assay and it shows no activity at the counter-screen.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain the three hydrazones and ganfeborole as reference standards; confirm identity and purity by LC-MS; strip salts to the free base before any computation. Stage 2 (weeks 3–6): LeuRS aminoacylation assay against full-length M. tuberculosis LeuRS, n = 3 independent experiments, IC50 for each compound with ganfeborole as the internal control in every run, plus detergent, redox-cycling and methionyl-tRNA synthetase counter-screen controls. Stage 3 (weeks 7–9): re-dock all four compounds with a boron-capable method at 7PQK under the identical protocol and compare the two rankings. Stage 4 (weeks 10–12): analysis against the pre-registered criterion (rank-order agreement between docking and assay) and write-up, including all negative results. The assay is a standard bench protocol; the pre-registration is the discipline that makes the result believable.

## 5. Limitations

1. **Docking only.** No binding or cellular data were generated; a Vina score is not an IC50.
2. **Reference drug undockable.** Ganfeborole has no docking score; the benchmark's reference row is empty by construction.
3. **Editing-domain-only structure.** Docking was at a 1.15 Å fragment of LeuRS, not the full-length enzyme the drugs meet in a patient.
4. **Unknown binding site for the hydrazones.** The three docked compounds may not bind the editing site at all; their measured inhibition was assayed against full-length enzyme.
5. **Mixed assay formats.** The hydrazone IC50 values and ganfeborole's IC50 come from two different assays, so the cross-series potency order is approximate.
6. **Small comparator set.** Three compounds, one chemotype; the negative rank correlation (rho −0.50, n = 3) is not statistically significant and is reported as a description, not a proof.
7. **No Pakistan data.** No local data on LeuRS inhibitor availability, price or resistance in Pakistan were identified, and no local LeuRS assay exists yet.
8. **Islamic canon gap.** No canonical Islamic medical work addresses LeuRS or tuberculosis drug targets; the principle invoked in §7 (preservation of life and public benefit) is a general one, and the sweep covered the available digitised canon, not every manuscript ever written — much of Al-Razi's Kitab al-Hawi exists in English only in selections, and Ibn al-Nafis's commentary survives only in partial translation.

## 6. Conclusion

At the 7PQK editing site of M. tuberculosis LeuRS, standard Vina cannot dock ganfeborole at all — boron is not a valid AutoDock atom type — and the three non-boron inhibitors that can be docked span only 1.34 kcal/mol, inside noise, in an order inverted against their measured potencies (rho −0.50). The honest conclusion is not that ganfeborole is weak — its measured potency and Phase 2 results say otherwise — but that no docking comparison against ganfeborole should be trusted until a boron-capable method exists, and that a resolved docking ranking is not evidence of anything until a bench assay on full-length LeuRS says otherwise. The next step is a bench assay and a better tool, not a bigger docking run.

## 7. Policy implications

**Decision-maker: Pakistan's National TB Programme and the Drug Regulatory Authority of Pakistan (DRAP).** Decision: whether to prepare for ganfeborole access. **Exact change: do not procure or list ganfeborole yet — it is investigational and its regimen is still in Phase 2 — but fund a LeuRS resistance-surveillance step now, because resistance mutations map to the editing domain and a drug whose target is a single enzyme will select for them: add leuS sequencing to the existing drug-resistance survey in the next survey round, and negotiate a price ceiling with the manufacturer before any listing, since an unnegotiated price will put the drug out of reach of the patients it was developed for.** Reversal condition: if Phase 3 confirms the BPMG regimen and a negotiated or generic price falls below the cost of one month of current drug-resistant TB treatment, fast-track the listing. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: what to do with the docking result. **Exact change: require a boron-capable docking method before any benzoxaborole claim leaves the department, and teach the empty-reference-row failure as the standard caution in docking practicals — a benchmark whose reference drug cannot be scored is not a benchmark — rather than importing a docking score as a conclusion.** The Islamic principle behind both recommendations is *hifz al-nafs* (preservation of life) and *maslaha* (public benefit): Ibn Sina's *al-Qanun fi al-Tibb* puts regimen and prevention before drugs, and Al-Razi's *Kitab al-Hawi* records medicine as observation of what actually works — a treatment that only the rich can buy, or a computational claim that was never tested, fails both tests.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. World Health Organization. *Global Tuberculosis Report 2026*. Geneva: WHO; 2026. 10.6 million people fell ill with tuberculosis and 1.13 million died in 2025; Pakistan accounted for 6.4% of global cases.
2. World Health Organization. *Global Tuberculosis Report 2025*. Geneva: WHO; 2025. 10.7 million people fell ill with tuberculosis and 1.23 million died in 2024; Pakistan recorded an estimated 670,000 cases (6.3% of the global burden).
3. Palencia A, et al. Discovery of Novel Oral Protein Synthesis Inhibitors of Mycobacterium tuberculosis That Target Leucyl-tRNA Synthetase. *Antimicrob Agents Chemother*. 2016. doi:10.1128/AAC.01339-16. PMID: 27503647.
4. Li X, et al. Discovery of a Potent and Specific M. tuberculosis Leucyl-tRNA Synthetase Inhibitor: (S)-3-(Aminomethyl)-4-chloro-7-(2-hydroxyethoxy)benzo[c][1,2]oxaborol-1(3H)-ol (GSK656). *J Med Chem*. 2017. doi:10.1021/acs.jmedchem.7b00631. PMID: 28953378.
5. Diacon AH, et al. A first-in-class leucyl-tRNA synthetase inhibitor, ganfeborole, for rifampicin-susceptible tuberculosis: a phase 2a open-label, randomized trial. *Nat Med*. 2024. doi:10.1038/s41591-024-02829-7. PMID: 38365949.
6. Esmail H, et al. Assessing Multiple Treatment Regimens for Tuberculosis. *N Engl J Med*. 2026. doi:10.1056/NEJMoa2611913. PMID: 43056221.
7. Hoffmann G, et al. Adenosine-Dependent Activation Mechanism of Prodrugs Targeting an Aminoacyl-tRNA Synthetase. *J Am Chem Soc*. 2023;145(2):800–810. doi:10.1021/jacs.2c04808. PMID: 36599057. Structure: PDB 7PQK.
8. Kovalenko OP, et al. Dual-target inhibitors of mycobacterial aminoacyl-tRNA synthetases among N-benzylidene-N′-thiazol-2-yl-hydrazines. *MedChemComm*. 2019;10(12):2161–2169. doi:10.1039/C9MD00347A. PMID: 32206244.
9. Rehman ZU, Najmi A, Zoghebi K. Insights into the Effects of Ligand Binding on Leucyl-tRNA Synthetase Inhibitors for Tuberculosis: In Silico Analysis and Isothermal Titration Calorimetry Validation. *Biomolecules*. 2024;14(6):711. doi:10.3390/biom14060711. PMID: 38927114.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-168-2026-12-10.json` (first pipeline run: target resolution, 26 ranked leads, five failed docking attempts) and `hidden_files/dock-HP-168-2026-12-10-corrected.json` (corrected run: three docked hydrazones, ganfeborole boron failure, centre audit, PAINS and descriptors). ChEMBL target CHEMBL4105844; ganfeborole CHEMBL4116378; hydrazones CHEMBL4483579, CHEMBL4463501, CHEMBL4460948; PDB 7PQK; UniProt P9WFV1. No additional data were generated.
