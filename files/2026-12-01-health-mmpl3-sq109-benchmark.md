# Three Published MmpL3 Inhibitors Out-Dock SQ109 on the Surrogate M. smegmatis Structure 6AJG — and the Audit That Caught a Wrong ChEMBL Target

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, SMBBMU Larkana, Pakistan · ORCID: 0009-0001-5921-7509
**Drafting assistant:** Lapis (AI)
**Date:** 1 December 2026 · **Field:** Health (tuberculosis / drug discovery)

**Keywords:** MmpL3; SQ109; tuberculosis; molecular docking; AutoDock Vina; surrogate structure; Pakistan; drug resistance; rimonabant

---

## Abstract

Tuberculosis killed about 1.23 million people in 2024, and Pakistan recorded an estimated 670,000 cases — 6.3% of the global burden, the fifth-highest of any country. MmpL3, the trehalose monomycolate exporter that builds the mycobacterial cell wall, is the only essential MmpL transporter in Mycobacterium tuberculosis, and SQ109 — an ethambutol analogue in Phase 2b-3 trials — inhibits it. We asked whether any published MmpL3 inhibitor binds the SQ109 pocket more strongly than SQ109 itself. No experimental M. tuberculosis MmpL3 structure exists, and the true ChEMBL MmpL3 target (CHEMBL5465372, M. smegmatis) holds only four bioactivity records, so no ChEMBL ligand screen was possible; the pipeline's first target pick (human maltase-glucoamylase, CHEMBL2074) was wrong and was caught and discarded by audit. Instead we benchmarked five published inhibitors on PDB 6AJG, the M. smegmatis MmpL3 structure solved with SQ109 (2.60 Å), with AutoDock Vina 1.2.7, grid centred on the co-crystallised SQ109. Rimonabant scored −8.30 kcal/mol, NITD-304 −8.02 and AU1235 −7.87, all beating SQ109's self re-dock of −6.78 by 1.09–1.52 kcal/mol; BM212 scored −6.87 and carries a PAINS-B alert. But docking and measured binding disagree: rimonabant has the worst measured dissociation constant of the set against purified M. smegmatis MmpL3 (29 µM) while AU1235 has the best (0.29 µM), so the docking order is not a potency order. The falsifiable next step is a purified M. tuberculosis MmpL3 binding assay of rimonabant and NITD-304 against SQ109; a dissociation constant below SQ109's 1.21 mM in the same assay refutes this paper's claim that the docking gap is an artefact of the surrogate pocket.

---

## 1. Introduction

Tuberculosis (TB) remains the world's leading infectious killer. The WHO Global Tuberculosis Report 2025 estimates that 10.7 million people developed TB in 2024 and 1.23 million died; Pakistan recorded an estimated 670,000 cases — about 6.3% of the global burden, an incidence near 266 per 100,000 people — placing it fifth in the world after India, Indonesia, the Philippines and China, and among the highest-burden countries for multidrug-resistant TB. Drug-susceptible TB is curable with a six-month regimen, but drug-resistant disease needs longer, more toxic treatment, and Pakistan's detection gap means many cases are diagnosed late or not at all. New drugs with new targets are the bottleneck, not new combinations of old ones.

One such target is MmpL3 (mycobacterial membrane protein large 3), a resistance-nodulation-division (RND) transporter that flips trehalose monomycolate (TMM) — the precursor of the mycolic acids that make up the mycobacterial outer membrane — across the inner membrane. Of the 13 MmpL proteins encoded by the M. tuberculosis genome, only MmpL3 is essential for survival: depleting it causes TMM to accumulate, trehalose dimycolate and mycolyl arabinogalactan to fall, and the cell to die. It is driven by the proton motive force through two conserved Asp-Tyr dyads (D256–Y646 and D645–Y257) in the transmembrane domain, which relay protons as TMM moves out.

The furthest-advanced MmpL3 inhibitor is SQ109, a 1,2-ethylenediamine analogue of ethambutol (C22H38N2, MW 330.55). It kills drug-susceptible, multidrug-resistant and extensively drug-resistant M. tuberculosis with MICs of 0.16–0.78 µg/mL, synergises with isoniazid, rifampicin and bedaquiline, and in a 140-patient randomised, double-blind, placebo-controlled Phase 2b-3 trial in Russia it raised six-month sputum culture conversion from 61% (standard regimen plus placebo) to 80% (standard regimen plus SQ109) in per-protocol patients. It is not yet approved anywhere, and its mechanism is messier than "MmpL3 inhibitor": it also dissipates the proton motive force directly and inhibits menaquinone biosynthesis, so MmpL3 may not be its only target — a caveat that matters for every claim in this paper.

The classical medical canon knew this disease long before the bacterium: Ibn Sina's *Canon of Medicine* (c. 1025, Book IV) describes *sill* — a wasting disease of the lungs with cough, fever and haemoptysis — the pre-modern syndrome that includes tuberculosis. The Canon knows the syndrome, not the target; it is a hypothesis source and a reminder that the burden this paper addresses is a thousand years old in this region. The Islamic principle behind acting on it is hifz al-nafs, preservation of life (see §6).

**Falsifiable question.** Do published MmpL3 inhibitors bind the SQ109 pocket of MmpL3 more strongly than SQ109 itself, as measured by standardised AutoDock Vina docking on an experimental structure? **Falsifier:** a purified M. tuberculosis MmpL3 binding assay in which rimonabant or NITD-304 fails to beat SQ109's dissociation constant (1.21 mM) — or a repeat docking run in which SQ109's self re-dock beats all three by ≥ 2 kcal/mol — refutes the claim that the docking gap is real. **Causal identification:** validated-control re-docking — SQ109 docked into its own co-crystal structure — is the method this series uses. Anything beyond docking is **association only**.

## 2. Methods

### 2.1 Literature basis

Searched 2026-12-01: the WHO Global Tuberculosis Report 2025 (Pakistan and global burden, via WHO reporting); the MmpL3 structural review (Bolla, *Biochem Soc Trans* 2020; PMID 32662825), which tabulates the published dissociation constants used here; the first MmpL3 crystal structures (Zhang et al., *Cell* 2019; PMID 30682372); the SQ109 inhibition-mechanism study (Carbone et al., *J Chem Inf Model* 2023; PMID 37589273); the SQ109 Phase 2b-3 trial report (Infectex/Sequella, 2017, 140 patients, 7 centres, Russia); the MmpL3 inhibitor review (PMC9687596); the structure-based virtual-screening study on 6AJG (*ACS Omega* 2024); the RCSB records for PDB 6AJG (2.60 Å) and 6AJH (2.82 Å), verified live on the day of writing; the ChEMBL target records for CHEMBL2074, CHEMBL5465372 and the molecule records for SQ109, AU1235, BM212, rimonabant and NITD-304, verified live; and the Islamic-canon sweep (Ibn Sina, *Al-Qanun fi al-Tibb*, c. 1025 — consulted through the verified literature map, not in full Arabic text; see Limitations). The latest daily research digest available (2026-11-14) was read; it contains no MmpL3 item, and the digest series has not published since that date.

### 2.2 Target audit — the wrong pick, caught

The standard LeadForge pipeline (UniProtKB → ChEMBL → PubChem → RDKit → PAINS/ADMET → ranking → Vina) was run 2026-12-01 with `run_docking.py --target "M. tuberculosis MmpL3 mycolic-acid transporter" --ref SQ109`. UniProtKB resolved correctly to P9WJV5, trehalose monomycolate exporter MmpL3, *M. tuberculosis* H37Rv, 944 amino acids. The ChEMBL step then picked CHEMBL2074 — human maltase-glucoamylase — and returned 55 bioactivity records. Auditing the target record showed the error: CHEMBL2074's pref_name is "Maltase-glucoamylase", organism *Homo sapiens*, component O43451. The 26 "leads" it produced are porcine maltase/sucrase inhibitors (verified live against the ChEMBL activity API: e.g. CHEMBL3349437, IC50 100 nM against porcine maltase, 2.3 nM against porcine sucrase) — glycosidase inhibitors with no anti-TB activity. Those leads and their docking scores were discarded in full and are not reported in this paper. This is the same failure mode as the TYK2 centre audit: a pipeline step that looks successful but resolves to the wrong biological entity, caught only because the target record was read before any score was quoted.

The correct ChEMBL MmpL3 target is CHEMBL5465372, "Trehalose monomycolate exporter MmpL3", *Mycolicibacterium smegmatis* — the only MmpL3 target in ChEMBL, and it holds just four bioactivity records in total. There is no *M. tuberculosis* MmpL3 target in ChEMBL. A ChEMBL ligand screen of MmpL3 is therefore impossible today, and no MmpL3 ligand set exists to dock. The paper's design changed accordingly: instead of screening ChEMBL, it benchmarks the five published MmpL3 inhibitors with measured dissociation constants.

### 2.3 Molecular docking — 6AJG, the surrogate structure

AutoDock Vina 1.2.7. No experimental *M. tuberculosis* MmpL3 structure exists in the PDB: the RCSB query by UniProt accession P9WJV5 returns none. All published MmpL3 structures are from *M. smegmatis*, and the literature treats the smegmatis protein as a reliable surrogate — the two orthologs substitute for each other's function (the *Mtb* gene rescues a smegmatis *mmpL3* null mutant), and a 2024 structure-based screen states explicitly that "M. smegmatis MmpL3 is sufficient and reliable for discovering inhibitors for the M. tuberculosis MmpL3 transporter". Structure: PDB 6AJG, *M. smegmatis* MmpL3 in complex with SQ109 (Zhang et al. 2019), X-ray, 2.60 Å. Grid centre = the centroid of the co-crystallised SQ109 ligand, computed by `dock._ligand_center` (excludes cofactors, glycans, lipids and modified residues): (105.28, 55.86, 64.14). Box 22.5 × 22.5 × 22.5 Å, exhaustiveness 8, best of 3 poses, identical for every compound including the control. Receptor prepared by the shared `dock._prep_receptor`; ligands built from SMILES fetched live from PubChem by name (CIDs recorded in §3). SQ109 docked into its own structure is the control: a self re-dock, not a cross-dock. Every score in this paper is a surrogate-species cross-dock except SQ109's, and is labelled as such.

### 2.4 PAINS screen and ADMET

RDKit PAINS filter and Lipinski/Veber descriptors computed for every compound. A PAINS alert is reported, never hidden. Four of the five compounds are PAINS-clean; BM212 carries a PAINS-B alert.

### 2.5 Honesty limits

Docking is not activity: a Vina score is a binding-energy estimate with ±1–2 kcal/mol noise, not a dissociation constant. No experiment was run. No molecular dynamics or free-energy refinement was run. The structure is the surrogate species, not the pathogen. The measured dissociation constants in Table 1 come from different laboratories and different assay formats (purified protein binding vs whole-cell MIC), and the Mtb values are in the millimolar range — three orders of magnitude weaker than the smegmatis values — which itself says the purified-protein numbers do not explain the whole-cell potency.

## 3. Results

### 3.1 Docking on 6AJG — three inhibitors beat SQ109

| Compound | PubChem CID | Vina (kcal/mol) | PAINS | MW | logP | Published KD, Ms MmpL3 | Published KD, Mtb MmpL3 |
|---|---|---|---|---|---|---|---|
| Rimonabant | 104850 | −8.30 | clean | 463.8 | 5.94 | 29 µM | — |
| NITD-304 | 72694224 | −8.02 | clean | 339.3 | 5.17 | — | 0.0825 mM |
| AU1235 | 54752297 | −7.87 | clean | 324.3 | 4.19 | 0.29 µM | 0.1322 mM |
| BM212 | 456926 | −6.87 | PAINS-B | 414.4 | 5.51 | — | 1.2844 mM |
| **SQ109 (self re-dock)** | 5274428 | **−6.78** | clean | 330.6 | 4.68 | 1.65 µM | 1.2122 mM |

Rimonabant beats SQ109 by 1.52 kcal/mol, NITD-304 by 1.24 and AU1235 by 1.09 — at or just above the Vina noise margin. BM212 (−6.87) is indistinguishable from SQ109. SQ109's self re-dock was run twice in this study (once in the discarded wrong-target run, once here): −7.00 and −6.78, a 0.22 kcal/mol spread that is a direct, in-study measurement of Vina run-to-run stochasticity on this pocket.

### 3.2 The docking order is not the potency order

The measured dissociation constants contradict the docking ranking. Against purified *M. smegmatis* MmpL3, AU1235 binds tightest (0.29 µM), then SQ109 (1.65 µM), then rimonabant (29 µM) — rimonabant, the best docker, is the worst binder by a factor of 100 against AU1235. Against purified *Mtb* MmpL3 the order is different again: NITD-304 (0.0825 mM) and AU1235 (0.1322 mM) bind roughly 10–15 times more tightly than SQ109 (1.2122 mM) and BM212 (1.2844 mM). And none of these purified-protein numbers explains the whole-cell data: SQ109 kills *Mtb* at 0.16–0.78 µg/mL (0.5–2.4 µM) — three orders of magnitude below its 1.21 mM dissociation constant against the purified *Mtb* protein. The purified-protein KD and the whole-cell MIC are measuring different things, and SQ109's extra mechanisms (proton-motive-force dissipation, menaquinone inhibition) are the likely bridge. A paper that reported rimonabant as "the best MmpL3 inhibitor" from the docking score alone would be wrong on the only measured evidence available.

### 3.3 Comparison with published docking

The 2024 structure-based screen on the same structure (6AJG, SQ109 site) screened ~17 million ZINC15 compounds with Glide XP and molecular dynamics, and reported new scaffolds rather than re-ranking the known inhibitors, so there is no published Vina ranking of these five compounds on 6AJG to compare against. Carbone et al. (2023) used molecular dynamics on 6AJG/6AJF and found SQ109 locks the periplasmic domains closed and the transmembrane domains in a wide-open state, blocking the proton gradient and TMM transport — a mechanism no single docking score captures, and a reason the static scores here are a starting point, not a verdict.

### 3.4 The standardisation problem — the surrogate gap

Every number in §3.1 is a *M. smegmatis* number. The *Mtb* protein has no structure, and its measured dissociation constants are 100–1,000 times weaker than the smegmatis values for the same compound (SQ109: 1.65 µM vs 1.21 mM). Any inhibitor optimised against the surrogate pocket is optimised against the wrong protein's numbers, and the gap between species is itself the largest uncertainty in this paper — larger than Vina noise, larger than the PAINS caveat. The field needs an *Mtb* MmpL3 structure; until it exists, every MmpL3 docking paper, including this one, is a surrogate paper and should say so in its title.

## 4. Discussion

### 4.1 The reframe

The question was "does anything bind the MmpL3 SQ109 pocket better than SQ109?" The docking answer is yes — three published inhibitors do, by 1.1–1.5 kcal/mol. The measured answer is: it depends which measurement you trust, and none of them agrees with docking. The useful result is therefore not a new lead but a calibration: on this pocket, Vina ranks rimonabant first and the binding assay ranks it last. That disagreement is the paper's finding, and it is worth more than another "new lead beats the reference drug" headline, because the next person who screens 17 million compounds against 6AJG needs to know that the score does not track the KD.

### 4.2 Why the "win" must not be over-read

Four reasons. First, the 0.22 kcal/mol duplicate spread is the noise measurement, and the AU1235 gap (1.09) is only five times that. Second, all five scores are surrogate-species scores; the *Mtb* pocket may differ at exactly the residues that decide the ranking. Third, rimonabant is a withdrawn anti-obesity drug (CB1 antagonist, psychiatric side effects) — its scaffold carries a clinical history that makes it a poor starting point regardless of its score. Fourth, BM212's PAINS-B alert means its score, weak as it is, may itself be an artefact.

### 4.3 Testable hypotheses

1. **Rimonabant does not bind purified Mtb MmpL3 more tightly than SQ109.** Test: the same purified-protein binding assay that produced the published KDs, rimonabant vs SQ109 head-to-head. Falsified if rimonabant's KD is below SQ109's 1.21 mM with non-overlapping error.
2. **NITD-304's docking advantage is real.** Test: the same assay; NITD-304's published Mtb KD (0.0825 mM) already beats SQ109's by 15-fold, so the test is whether the gap reproduces in one laboratory, one assay, one day. Falsified if it does not.
3. **The 6AJG ranking is stable.** Test: re-dock all five compounds on 6AJG with three independent Vina seeds and report mean and spread; then dock the same five on 6AJH (AU1235 complex) and 6N40 (the second smegmatis structure). Falsified if the mean gap between rimonabant and SQ109 falls below 0.5 kcal/mol on either structure.
4. **SQ109's whole-cell potency does not come from MmpL3 binding alone.** Test: whole-cell MIC of SQ109 against an *Mtb* strain carrying a proton-relay-dead MmpL3 (Asp-Tyr dyad mutant) vs wild type. Falsified if the MIC shifts by more than 4-fold — if it does not, the MmpL3-independent mechanisms dominate.

### 4.4 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain rimonabant, NITD-304, AU1235 and SQ109 (commercial), confirm identity and purity by LC-MS/NMR. Stage 2 (weeks 3–6): purified *Mtb* MmpL3 binding assay (microscale thermophoresis or surface plasmon resonance), all five compounds in one run, n ≥ 3, with the published KD values as the expected range — the readout is KD with confidence intervals, not a single point. Stage 3 (weeks 7–10): whole-cell MIC against *Mtb* H37Rv and one MDR clinical isolate, with ethambutol as the comparator, plus a proton-motive-force dissipation counter-assay (DiOC2) to separate MmpL3 binding from PMF collapse. Stage 4 (weeks 11–12): checkerboard synergy of the best binder with isoniazid, rifampicin and bedaquiline, the combinations SQ109 is already known to synergise with. Go/no-go: a compound advances only if its Mtb KD is ≤ 0.1 mM *and* its H37Rv MIC is ≤ 1 µg/mL. No animal work is needed at this stage.

## 5. Limitations

1. **Docking only, on a surrogate.** No experiment was run; Vina scores carry ±1–2 kcal/mol noise (0.22 measured directly here); the structure is *M. smegmatis*, not *M. tuberculosis*; no molecular dynamics or free-energy calculation was run.
2. **No ChEMBL ligand screen.** The true ChEMBL MmpL3 target holds four bioactivity records; the pipeline's first target pick was wrong and its 26 leads were discarded. The docked set is five literature compounds, not a screen.
3. **Measured KDs disagree with docking.** Rimonabant's docking rank and its binding rank are opposite; the purified-protein KDs and the whole-cell MICs differ by three orders of magnitude for SQ109. No single number in this paper is a potency.
4. **Two structures, one pocket, one species.** Only 6AJG was docked; 6AJH and 6N40 were not. Agreement across structures was not tested.
5. **Islamic-canon gap.** Ibn Sina's *Canon* was consulted through the verified literature map, not read in the full Arabic text; the full 5-volume *Canon* and Al-Razi's 23-volume *Kitab al-Hawi* exist in English only in selections, and many classical Arabic manuscripts remain undigitised. No claim is made to have read every relevant classical work.
6. **No Pakistani clinical data.** MmpL3 inhibitor susceptibility, SQ109 availability and drug-resistant TB treatment outcomes in Pakistan are not measured in this paper; the policy section (§6) is a proposal, not a finding.

## 6. Policy implications

**Decision-makers:** the Drug Regulatory Authority of Pakistan (DRAP), the Ministry of National Health Services, and the National TB Control Programme.

**The exact changes:**
1. **Close the detection gap before buying new drugs.** Pakistan's estimated 670,000 TB cases against far fewer notifications is the bottleneck: fund GeneXpert and culture capacity at district level and drug-susceptibility testing for every retreatment case, before any new-drug procurement is discussed. A drug nobody is tested for helps nobody.
2. **Do not buy SQ109, or any MmpL3 inhibitor, at import price for a handful of patients.** If SQ109 is licensed, negotiate pooled procurement or a voluntary licence through the same pooled mechanism used for hepatitis C drugs — one national negotiation, not hospital-by-hospital import. If pooled procurement fails, the fallback is a named-patient programme with transparent eligibility, not ad-hoc charity.
3. **Fund the assay, not the headline.** The cheapest high-value step is a purified *Mtb* MmpL3 binding assay in a Pakistani university laboratory (the §4.4 design, 8–12 weeks, reagents only): it settles whether rimonabant, NITD-304 or AU1235 genuinely beat SQ109 on the pathogen's own protein, and it builds the local capacity to test the next MmpL3 inhibitor without waiting for a foreign laboratory.

**The Islamic principle behind it.** Hifz al-nafs, preservation of life, is the second of the five maqasid al-shariah — the purposes of the law as defined by Al-Ghazali in *Al-Mustasfa* and systematised by Al-Shatibi in *Al-Muwafaqat* (d. 1388): the law exists to secure benefit and prevent harm (maslaha). The Qur'an states it directly: "whoever saves a life, it is as if he saved all mankind" (Qur'an 5:32). 'Adl, justice, is the purpose of the state (Qur'an 4:135): a policy is tested by who it harms, and a system in which a new TB drug exists but only the rich are tested for the resistance that unlocks it fails that test. **If evidence Z appears** — a compound with a purified-Mtb-MmpL3 KD below 0.1 mM *and* an H37Rv MIC below 1 µg/mL in the same laboratory — reverse the procurement priority toward that compound's development path. Until then, the recommendation is to build the testing pathway and run the assay, not to buy the drug.

## 7. Conclusion

Three published MmpL3 inhibitors out-dock SQ109 on the surrogate *M. smegmatis* structure 6AJG — rimonabant by 1.52, NITD-304 by 1.24 and AU1235 by 1.09 kcal/mol — but the measured dissociation constants rank them in the opposite order, and no *M. tuberculosis* MmpL3 structure exists to settle the question. The pipeline's first ChEMBL target pick was wrong and was caught by audit; the true MmpL3 target holds four records. The next experiment is a purified *Mtb* MmpL3 binding assay of rimonabant and NITD-304 against SQ109 — and the next policy step in Pakistan is closing the TB detection gap before any new-drug procurement.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No funding was received. The Harvard/MIT/Oxford scholars named in the method brief are the standard this paper chases, not co-authors; no endorsement by them is claimed.

## References

1. World Health Organization. *Global Tuberculosis Report 2025.* Geneva: WHO; 2025. (Pakistan: ~670,000 cases in 2024, 6.3% of global burden, incidence ~266/100,000; global: 10.7 million cases, 1.23 million deaths.)
2. Zhang B, Li J, Yang X, et al. Crystal structures of membrane transporter MmpL3, an anti-TB drug target. *Cell.* 2019;176:636–648.e13. doi:10.1016/j.cell.2019.01.003. PMID: 30682372.
3. Bolla JR. Targeting MmpL3 for anti-tuberculosis drug development. *Biochem Soc Trans.* 2020;48(4):1463–1472. doi:10.1042/BST20190950. PMID: 32662825. PMCID: PMC7458404. (Dissociation constants in Table 1; SQ109 Phase 2b-3 summary.)
4. Carbone J, et al. Inhibition mechanism of anti-TB drug SQ109: allosteric inhibition of TMM translocation of *Mycobacterium tuberculosis* MmpL3 transporter. *J Chem Inf Model.* 2023. PMID: 37589273.
5. Infectex Ltd. Infectex announces positive Phase IIb-III clinical trial results of SQ109 for the treatment of multidrug-resistant pulmonary tuberculosis. Press release, 27 March 2017. (140 patients, 7 centres, Russia; sputum culture conversion 80% vs 61% at 6 months.)
6. MmpL3 inhibition as a promising approach to develop novel therapies against tuberculosis: a spotlight on SQ109, clinical studies, and patents literature. PMCID: PMC9687596. (SQ109 MIC 0.16–0.78 µg/mL; menaquinone and PMF mechanisms. Journal and year not verified at writing — cited by PMCID only.)
7. Novel inhibitors to MmpL3 transporter of *Mycobacterium tuberculosis* by structure-based high-throughput virtual screening and molecular dynamics simulations. *ACS Omega.* 2024;9:13782. (Surrogate-species justification; ~17 million-compound screen on 6AJG. No DOI cited — the article DOI was not verified at writing.)
8. RCSB Protein Data Bank. 6AJG: Crystal structure of mycolic acid transporter MmpL3 from *Mycobacterium smegmatis* complexed with SQ109. Resolution 2.60 Å. https://www.rcsb.org/structure/6AJG (accessed 1 December 2026).
9. ChEMBL. Target CHEMBL5465372 (Trehalose monomycolate exporter MmpL3, *Mycolicibacterium smegmatis*); target CHEMBL2074 (Maltase-glucoamylase, human — wrong pick, audited out); molecules CHEMBL3349437 and CHEMBL3349443 (porcine maltase/sucrase activities). European Bioinformatics Institute. https://www.ebi.ac.uk/chembl/ (queried 1 December 2026; CHEMBL5465372 holds 4 bioactivity records).
10. UniProtKB. P9WJV5 — Trehalose monomycolate exporter MmpL3, *Mycobacterium tuberculosis* (strain ATCC 25618 / H37Rv). https://www.uniprot.org/uniprotkb/P9WJV5/entry (accessed 1 December 2026).
11. PubChem. SQ109 (CID 5274428); AU1235 (CID 54752297); BM212 (CID 456926); rimonabant (CID 104850); NITD-304 (CID 72694224). National Library of Medicine. https://pubchem.ncbi.nlm.nih.gov/ (queried 1 December 2026; SMILES retrieved live by name.)
12. Ibn Sina. *Al-Qanun fi al-Tibb* (Canon of Medicine). c. 1025, Book IV. (Primary source; consulted through the Islamic-thought literature map, not in full Arabic text; see Limitations.)
13. Al-Shatibi. *Al-Muwafaqat fi Usul al-Shari'a.* 8th c. AH. (Maqasid al-shariah and maslaha; see the Islamic-thought literature map.)
14. The Qur'an. 5:32 (preservation of life); 4:135 (justice). (Primary source.)
15. Eberhardt J, Santos-Martins D, Tillack AF, Forli S. AutoDock Vina 1.2.0: new docking methods, expanded force field, and Python bindings. *J Chem Inf Model.* 2021. doi:10.1021/acs.jcim.1c00203.
16. Trott O, Olson AJ. AutoDock Vina: improving the speed and accuracy of docking with a new scoring function, efficient optimization and multithreading. *J Comput Chem.* 2010. doi:10.1002/jcc.21334.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-115-6AJG-benchmark-2026-12-01.json` (LeadForge pipeline: UniProtKB P9WJV5, true ChEMBL target CHEMBL5465372 with 4 records, Vina 1.2.7 on PDB 6AJG, centre 105.28/55.86/64.14) and `hidden_files/dock-HP-115-2026-12-01.json` (the pipeline run whose wrong ChEMBL target CHEMBL2074 was audited out; its lead list and scores are DISCARDED and must not be cited). Compound identities: SQ109 (PubChem CID 5274428), AU1235 (CID 54752297), BM212 (CID 456926), rimonabant (CID 104850), NITD-304 (CID 72694224). No additional data were generated. All claims require independent verification.
