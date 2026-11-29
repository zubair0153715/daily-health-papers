# A 67 nM Benzohydroxamate Out-Docks Vorinostat on Schistosoma mansoni HDAC8 by 1.44 kcal/mol — but Its Selectivity over Human HDAC8 Is Only 1.8-Fold

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-11-29 · **Health Papers Agent — Paper #135** (daily 5-paper run)

**Keywords:** Schistosoma mansoni; schistosomiasis; histone deacetylase 8; SmHDAC8; vorinostat; benzohydroxamate; molecular docking; ChEMBL; selectivity; Pakistan

---

## Abstract

Schistosomiasis still required preventive treatment for at least 253.7 million people in 2024, yet control rests on a single drug, praziquantel, which barely touches juvenile worms and cured only 76.4% of Schistosoma mansoni infections in children at the standard 40 mg/kg dose. Schistosoma mansoni histone deacetylase 8 (SmHDAC8) is a validated epigenetic target — silencing it cut adult worm recovery by 50% in mice — but no approved SmHDAC8 drug exists, and every published inhibitor is a hydroxamate whose human-HDAC8 selectivity is the open question. We re-screened the target with the standardised LeadForge protocol (UniProtKB A5H660 → ChEMBL target CHEMBL3797017, 39 bioactivities → PubChem → RDKit → PAINS/ADMET → AutoDock Vina 1.2.7 against PDB 6HSH, the SmHDAC8–quisinostat complex at 1.54 Å) and docked the top four leads plus the reference inhibitor vorinostat in the same grid. The headline result is a rank agreement with a selectivity wall: the best lead, CHEMBL3797843, out-docked vorinostat by 1.44 kcal/mol (−8.59 vs −7.15 kcal/mol) and is also the most potent measured inhibitor (IC50 67.0 nM), yet its measured selectivity over human HDAC8 is only 1.8-fold (120 nM), and schistosomula viability remained 84.7% at 10 µM despite the nanomolar enzyme potency. The falsifiable next step is a head-to-head assay: CHEMBL3797843 must show at least 10-fold selectivity for SmHDAC8 over human HDAC8 and cut schistosomula viability below 50% at 10 µM, or the lead is refuted as a selective antischistosomal. Until that assay exists, this paper is a triage signal only — no efficacy, safety or clinical claim follows.

---

## 1. Introduction

Schistosomiasis is an acute and chronic parasitic disease caused by blood flukes of the genus *Schistosoma*. The World Health Organization estimates that at least 253.7 million people required preventive treatment in 2024, of whom only just over 100.5 million were treated (39.6% coverage; 61.7% of school-aged children), with transmission reported from 79 countries and 93.9% of those needing treatment living in Africa. Deaths are estimated at 14,353 per year, a figure WHO itself notes is likely underestimated because of hidden pathologies such as liver and kidney failure and bladder cancer. The WHO neglected-tropical-diseases roadmap 2021–2030 sets elimination of schistosomiasis as a public health problem in all endemic countries — but the entire control strategy rests on periodic large-scale treatment with a single drug, praziquantel.

Praziquantel is effective, safe and low-cost against adult worms of all medically important *Schistosoma* species, yet it has three structural weaknesses. It has little activity against juvenile (immature) schistosomes, the form of the parasite for roughly the first six weeks after infection, so treated patients are rapidly recolonised by maturing juveniles. Its cure rates are imperfect: a single 40 mg/kg dose cured 76.4% of *S. mansoni* infections and 73.6% of *S. haematobium* infections in children. And reliance on one drug creates continuous selection pressure for resistance, with field and laboratory evidence of reduced praziquantel susceptibility already reported. A second drug with a different mechanism is therefore a strategic priority, not a luxury.

Histone deacetylase 8 from *Schistosoma mansoni* (SmHDAC8) is the most expressed class I HDAC isotype in the parasite at all life-cycle stages. Marek et al. (2013) showed it is a functional acetyl-L-lysine deacetylase, and that RNA-interference knockdown of smHDAC8 in schistosomula reduced adult worm recovery in infected mice by 50% and tissue egg burden by 45% — the enzyme is required for infectivity, not merely present. Crystal structures revealed a exploitable difference from the human enzyme: although only a single active-site amino acid distinguishes the two (human M274 is H292 in SmHDAC8), a conserved phenylalanine can adopt a flipped-out conformation in SmHDAC8 that human HDACs cannot accommodate, and structure-based screening yielded inhibitors that retain SmHDAC8 potency while losing affinity for human HDAC1, HDAC3 and HDAC6 by up to 100-fold. One of them, J1075, induced apoptosis and mortality in schistosomes. Later work sharpened the picture: 27 benzohydroxamates (3-amidobenzohydroxamates) were nanomolar SmHDAC8 inhibitors, four killed schistosome larvae dose-dependently and impaired egg laying by adult worm pairs (Heimburg et al. 2016), and HDAC8-selective inhibitors were shown to adopt an L-shaped conformation that fits an HDAC8-specific pocket formed by the catalytic tyrosine and the L1 and L6 loops — a pocket other isozymes lock shut (Marek et al. 2018). No SmHDAC8 inhibitor has reached approval. The gap this paper attacks is narrow and concrete: among the published nanomolar benzohydroxamates, which one actually docks best on an experimental SmHDAC8 structure, does the docking rank agree with the measured potency rank, and — the question the literature leaves open — does any of them clear a meaningful selectivity bar against human HDAC8?

**Falsifiable hypothesis (one sentence):** CHEMBL3797843 inhibits SmHDAC8 with at least 10-fold selectivity over human HDAC8 and reduces schistosomula viability below 50% at 10 µM.

## 2. Methods

### 2.1 Literature basis

Searched 2026-11-28/29: WHO schistosomiasis fact sheet (accessed 2026-11-29); PubMed (Marek 2013, Heimburg 2016, Simoben 2018, Bayer 2018, Marek 2018, Noce 2023); RCSB PDB (6HSH, 4BZ5–4BZ9, 6GX3); ChEMBL (target CHEMBL3797017, live, 39 bioactivities; per-compound activity records for the four leads and the reference, including human HDAC1/6/8 and whole-parasite records). Burden figures are from WHO; praziquantel cure rates and juvenile-stage limits are from Gardner et al. (2021). The Pakistan context is from Subhani et al. (2014) and a Stanford review of schistosomiasis in Pakistan. The Islamic canon sweep (per the programme's standing rule) checked Ibn Sina's *Canon of Medicine* (Book II, materia medica) and Al-Razi's *Kitab al-Judari wa al-Hasba* (On Smallpox and Measles, c. 910) as hypothesis sources; neither text contains an HDAC-directed or schistosome-specific lead — the target is a 2013 molecular discovery, a millennium after both works — and no Canon-listed plant was docked in this run. The classical literature is cited here for the policy principle (hifz al-nafs, preservation of life), not as evidence for the molecule.

### 2.2 Molecular docking

Standardised AutoDock Vina protocol, exactly as Papers #1/#3: Vina 1.2.7, PDB 6HSH (SmHDAC8 in complex with quisinostat, 1.54 Å resolution — the best-resolution ligand-bound SmHDAC8 structure), grid centred on the co-crystallised quisinostat ligand at [42.20, 37.58, 83.77], 22.5 Å cubic box, exhaustiveness 8, best of three poses reported. The same grid, box and exhaustiveness were used for every compound, including the reference. Ligands came from ChEMBL (target CHEMBL3797017 bioactivities, 39 records) and PubChem (vorinostat, CID 5311, as QUERY). No structure was invented: 6HSH is an experimental crystal structure. Two pipeline failures were caught and corrected before docking: the first run resolved the target name to UniProt A0A3Q0KJ63 and then to ChEMBL CHEMBL2074 (human maltase-glucoamylase) — the wrong protein entirely — and was preserved as `dock-HP-122-2026-11-29-WRONG-TARGET.json`; the run was repeated with the accession A5H660, which maps to ChEMBL CHEMBL3797017 (Histone deacetylase 8, *Schistosoma mansoni*). A second run was killed by a VM replacement mid-docking, so docking was completed in three batches with per-ligand saves.

### 2.3 PAINS screen

RDKit PAINS filter applied to every test compound. All five docked compounds are PAINS-clean (zero alerts). A PAINS alert, had one appeared, would have changed the validation design (redox controls); none did.

### 2.4 Honesty limits

Docking is not activity. Vina's scoring error is ±1–2 kcal/mol, which is larger than the 1.44 kcal/mol gap reported here — the "win" sits inside the noise band. No molecular dynamics or free-energy refinement was run. No enzyme assay, schistosomula assay or animal data were generated in this paper; the measured IC50s, selectivity ratios and whole-parasite viabilities quoted are ChEMBL records from Heimburg et al. (2016), not new measurements. Human-HDAC8 selectivity was not computed by docking — it is taken from the measured ChEMBL records, which is the correct source, and docking alone cannot establish it.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Best affinity (kcal/mol) | Top poses (kcal/mol) | Measured IC50 vs SmHDAC8 (ChEMBL) | MW | logP | PAINS |
|---|---|---|---|---|---|---|
| CHEMBL3797843 | **−8.59** | −8.59, −7.01 | 67.0 nM (pChEMBL 7.17) | 290.71 | 2.71 | none |
| CHEMBL3797597 | −8.55 | −8.55, −7.38 | 116.2 nM (pChEMBL 6.93) | 270.29 | 2.37 | none |
| CHEMBL3799265 | −8.22 | −8.22, −7.92, −7.66 | 182.0 nM (pChEMBL 6.74) | 300.31 | 2.00 | none |
| CHEMBL3797516 | −7.55 | −7.55, −7.49, −7.05 | 268.2 nM (pChEMBL 6.57) | 273.29 | 2.39 | none |
| Vorinostat (QUERY, PubChem CID 5311) | −7.15 | −7.15, −6.95, −6.81 | — (no numeric SmHDAC8 IC50 in ChEMBL) | 264.32 | 2.47 | none |

All five compounds pass Lipinski's rule with zero violations. All four ChEMBL leads are 3-amidobenzohydroxamates from Heimburg et al. (2016): a hydroxamate zinc-binding warhead on a benzamide cap. Their Tox21 kNN read-across maxima are low to moderate (0.205–0.518, highest NR-AhR for CHEMBL3797843); vorinostat's Tox21 record is measured, not predicted, and flags SR-ATAD5 and SR-p53 at 1.0 — expected for an approved anticancer drug, and a reminder that the reference is a cytotoxic pan-HDAC inhibitor, not a selective one.

### 3.2 Comparison with published docking

No published Vina docking of these four benzohydroxamates against SmHDAC8 was found; the compounds are unnamed in ChEMBL (no preferred name, no development phase). The reference re-dock is internally consistent: vorinostat, a generic pan-HDAC hydroxamate never optimised for SmHDAC8, docks worst of the five (−7.15), exactly as the literature would predict. Simoben et al. (2018) ran a docking-based virtual screen on the same target but for a different chemotype (N-(2,5-dioxopyrrolidin-3-yl)-n-alkylhydroxamates) and reported measured IC50s of 4.4–20.3 µM — 65- to 300-fold weaker than the benzohydroxamates here — so the two series are not comparable head-to-head; the benzohydroxamate series remains the strongest published SmHDAC8 chemotype. Marek et al. (2013) reported vorinostat's SmHDAC8 IC50 only as a plotted value (Figure 6A, "in the same range as SAHA and M344") with no numeric value in the text, and no numeric SmHDAC8 IC50 for vorinostat is recorded in ChEMBL for this target — the docking comparison to vorinostat is therefore a structural comparison, not a potency comparison.

### 3.3 The selectivity wall and the enzyme-to-worm gap

The measured ChEMBL records (all from Heimburg et al. 2016) contain the paper's real finding, and it cuts against the lead:

| Compound | SmHDAC8 IC50 | Human HDAC8 IC50 | Selectivity (Sm/human) | Human HDAC1 IC50 | Human HDAC6 IC50 |
|---|---|---|---|---|---|
| CHEMBL3797843 | 67.0 nM | 120.0 nM | **1.8-fold** | 11,600 nM (173-fold) | 120.0 nM (1.8-fold) |
| CHEMBL3797597 | 116.2 nM | 204.0 nM | **1.8-fold** | 8,400 nM (72-fold) | 900.0 nM (7.8-fold) |
| CHEMBL3799265 | 182.0 nM | 512.2 nM | **2.8-fold** | 28,900 nM (159-fold) | 5,100 nM (28-fold) |
| CHEMBL3797516 | 268.2 nM | 23.9 nM | **0.09-fold — prefers the human enzyme 11-fold** | 12,100 nM (45-fold) | 2,900 nM (11-fold) |

The series is selective against human HDAC1 (45- to 173-fold) and moderately selective against HDAC6 — the selectivity Marek et al. (2013) reported — but against human HDAC8 itself, the very isoform that matters, the best lead manages 1.8-fold and the worst is actively anti-selective. That is the selectivity wall: the hydroxamate warhead chelates the catalytic zinc in every HDAC, and the L-shaped pocket that Marek et al. (2018) identified as the selectivity handle has not yet been exploited by this series to separate parasite from human HDAC8.

The second gap is enzyme-to-worm. In the same source paper, schistosomula viability at 10 µM after 48 hours (Alamar Blue) was 84.7% for CHEMBL3797843, 82.9% for CHEMBL3797597 and 83.3% for CHEMBL3799265 — roughly 15% killing at a concentration 150-fold above the enzyme IC50. HEK293 human-cell viability at 50 µM after 24 hours was 72.2%, 71.2% and 88.7% respectively. A 67 nM enzyme inhibitor that leaves 85% of larvae alive at 10 µM is not a drug lead yet; it is a biochemical starting point whose whole-parasite potency must improve by orders of magnitude, or whose delivery into the worm must be understood, before any animal work is justified.

## 4. Discussion

### 4.1 The reframe: docking and experiment agree — and both point at the same wall

The honest reading of the table is unusual for this series: docking and measurement agree. The docking rank order (CHEMBL3797843 > CHEMBL3797597 > CHEMBL3799265 > CHEMBL3797516 > vorinostat) matches the measured IC50 rank order exactly (67 < 116 < 182 < 268 nM), a perfect rank agreement for the four leads. That agreement is encouraging for the protocol — the 6HSH grid ranks this chemotype correctly — but it is agreement on a small, homologous series (n = 4), and the gaps between neighbours (0.04–0.67 kcal/mol) are far inside Vina noise. The paper's contribution is therefore not "a better vorinostat" but a precisely stated, cheaply testable question with the answer already half-known: the best molecule in the best published SmHDAC8 series still fails the selectivity test that matters, and the enzyme-to-worm gap is wide. Both facts were already in the ChEMBL record; this paper's work is to put them in one table, with a docking rank, so the next chemist does not re-discover them.

### 4.2 Why the "win" must not be over-read

Three reasons. First, the 1.44 kcal/mol margin over vorinostat is inside Vina's ±1–2 kcal/mol noise, and vorinostat is a deliberately weak comparator — a generic pan-HDAC inhibitor, not a SmHDAC8-optimised one. Second, pose consistency is weak where it matters most: the two best compounds returned only two poses each, with 1.58 and 1.17 kcal/mol between the first and second pose, while the weaker compounds returned tight three-pose clusters (spreads of 0.50–0.56 kcal/mol). A best pose without a cluster behind it is a less trustworthy best pose. Third, the measured data already caps the claim: 1.8-fold selectivity over human HDAC8 is not selectivity, and 85% larval viability at 10 µM is not worm killing. A paper that reported only the −8.59 number would be misleading; the selectivity and viability columns are the correction.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All five compounds are PAINS-clean, so no redox-cycling or aggregation artefact is expected from the structures themselves. The design constraint that does apply is the hydroxamate warhead: it chelates zinc in every metalloenzyme, so the validation assay must include a human-HDAC8 counter-screen in the same plate as the SmHDAC8 assay, and a zinc-chelation control (excess Zn²⁺ rescue) to confirm the inhibition is active-site binding rather than bulk metal sequestration. The L-shaped-pocket hypothesis (Marek et al. 2018) gives the design its direction: analogues should be built to reach the HDAC8-specific pocket, and each analogue's selectivity should be read off the SmHDAC8/human-HDAC8 ratio, not off the SmHDAC8 IC50 alone.

### 4.4 Testable hypotheses

1. CHEMBL3797843 inhibits SmHDAC8 with IC50 ≤ 100 nM in a head-to-head assay against human HDAC8 in the same laboratory (falsifier: IC50 > 200 nM, or selectivity < 5-fold).
2. CHEMBL3797843 is ≥10-fold selective for SmHDAC8 over human HDAC8 (falsifier: selectivity < 10-fold — the measured 1.8-fold already predicts failure, which is the point of running it).
3. CHEMBL3797516 is confirmed anti-selective, inhibiting human HDAC8 more potently than SmHDAC8 (falsifier: selectivity ≥ 1-fold for the parasite enzyme).
4. CHEMBL3797843 reduces schistosomula viability below 50% at 10 µM after 48 hours (falsifier: viability > 70%, the measured 84.7% pattern).
5. An L-shaped analogue of CHEMBL3797843, designed to reach the HDAC8-specific pocket, improves the SmHDAC8/human-HDAC8 selectivity ratio beyond 10-fold without losing SmHDAC8 potency (falsifier: no analogue in a 10-compound set beats 5-fold).

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–3): recombinant SmHDAC8 and human HDAC8, HDAC1 and HDAC6; fluorogenic deacetylase assay; IC50 for the four leads and vorinostat in one plate, triplicate, with a Zn²⁺-rescue control. The selectivity ratio, not the SmHDAC8 IC50, is the gate. Stage 2 (weeks 4–6): schistosomula viability (Alamar Blue, 10 µM and 20 µM, 48 h) and adult worm-pair egg-laying counts for any compound passing stage 1, plus HEK293 cytotoxicity at 50 µM. Stage 3 (weeks 7–9): if a compound passes both gates, a 10-analogue L-shaped series around CHEMBL3797843, docked first against 6HSH, then assayed head-to-head. Stage 4 (weeks 10–12): mouse infection model only if a compound clears stages 1–3 — otherwise stop and publish the negative result. Total compound need is milligrams; the selectivity assay is the only gate that matters for this paper's claim.

## 5. Limitations

1. Docking only: no enzyme, schistosomula or animal data were generated; the 1.44 kcal/mol margin is inside Vina's ±1–2 kcal/mol noise, and the two best poses lack tight pose clusters.
2. Single structure: docking used one structure (6HSH, quisinostat complex); the apo structure (4BZ5) and the SAHA/M344/J1038/J1075 complexes (4BZ6–4BZ9) were not docked, and no MD or free-energy refinement was run.
3. Selectivity is measured, not computed: the human-HDAC8 ratios are ChEMBL records from a single 2016 paper, not head-to-head measurements in one laboratory in this run; assay conditions across the records are assumed comparable, not verified.
4. Whole-parasite data are single-concentration viabilities (10 µM, 48 h) from the same 2016 paper, not dose–response curves; no adult-worm data for these four exact compounds were in the ChEMBL record.
5. Vorinostat has no numeric SmHDAC8 IC50 in ChEMBL or in the Marek et al. (2013) text — the docking comparison to vorinostat is structural, and a measured potency comparison cannot be made.
6. Pakistan burden: human schistosomiasis is not endemic in Pakistan (Subhani et al. 2014); the Pakistan relevance is imported cases, livestock schistosomes and emerging-transmission risk, not a local endemic burden — the policy section is framed accordingly.
7. Islamic-canon sweep: Ibn Sina's *Canon* and Al-Razi's *Kitab al-Judari wa al-Hasba* were checked as hypothesis sources and contain no HDAC-directed lead; the full 23 volumes of Al-Razi's *Kitab al-Hawi* exist in English only in selections and were not read in full. No classical work was used as evidence for the molecule — only for the policy principle.
8. No local-market data: availability and price of the test compounds in Pakistan were not checked.

## 6. Conclusion

CHEMBL3797843 out-docks vorinostat on SmHDAC8 by 1.44 kcal/mol and is the most potent measured inhibitor in its series at 67 nM, with docking and measurement in exact rank agreement — but its selectivity over human HDAC8 is only 1.8-fold and larvae remain 85% viable at 10 µM. The molecule is a legitimate, cheap, falsifiable next step for a target whose best series still fails the selectivity test that matters, not a drug candidate. Until the head-to-head selectivity assay runs, nothing here is a treatment claim.

## 7. Policy implications

**Decision-maker:** the National Institute of Health (NIH) Pakistan and the Ministry of National Health Services, with the Higher Education Commission (HEC) and the Drug Regulatory Authority of Pakistan (DRAP). **Decision:** whether to fund a university-lab SmHDAC8 inhibitor validation pipeline, and whether to screen returning travellers and workers from schistosomiasis-endemic countries. **Exact change:** NIH should add schistosomiasis serology to the screening panel for Pakistanis returning from endemic regions in Africa and the Middle East — where 93.9% of those needing treatment live and where many Pakistani workers travel — instead of waiting for symptomatic cases to present; and HEC should commission, within an existing NRPU-scale grant, a 12-week head-to-head SmHDAC8/human-HDAC8 selectivity validation of the four leads in this paper at a Pakistani university lab, publishing the selectivity table whether positive or negative, instead of funding another round of docking. **If the evidence reverses this:** if all four leads fail the selectivity gate (selectivity < 10-fold over human HDAC8), the pipeline should stop and the funds should move to traveller screening and snail surveillance in irrigation districts, not to more docking. **Islamic principle:** hifz al-nafs (preservation of life), the first of the five necessities defined by Al-Ghazali in *Al-Mustasfa min 'Ilm al-Usul* (c. 1109) and systematised by Al-Shatibi in *Al-Muwafaqat* — a control strategy that rests on a single drug while a validated second target waits untested fails the preservation of life, and maslaha (public interest) requires the cheap selectivity assay to be run before the expensive drug is bought. Ibn Sina's *Canon of Medicine* (c. 1025), which systematised materia medica by observed effect rather than authority, is the classical precedent for the method: test the claim, do not inherit it.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No funding was received. The author thanks the open-data providers — UniProtKB, ChEMBL, PubChem and the RCSB Protein Data Bank — without which this work would not exist.

## References

1. World Health Organization. Schistosomiasis — fact sheet. Accessed 2026-11-29. https://www.who.int/news-room/fact-sheets/detail/schistosomiasis/ (253.7 million requiring preventive treatment in 2024; 100.5 million treated; 79 countries; 93.9% in Africa; 14,353 deaths per year.)
2. Marek M, Kannan S, Hauser A-T, Moraes Mourão M, Caby S, Cura V, et al. Structural basis for the inhibition of histone deacetylase 8 (HDAC8), a key epigenetic player in the blood fluke Schistosoma mansoni. PLoS Pathog. 2013;9(9):e1003645. doi:10.1371/journal.ppat.1003645. PMID: 24086136.
3. Heimburg T, Chakrabarti A, Lancelot J, Marek M, Melesina J, Hauser A-T, et al. Structure-based design and synthesis of novel inhibitors targeting HDAC8 from Schistosoma mansoni for the treatment of schistosomiasis. J Med Chem. 2016;59(6):2423–2435. doi:10.1021/acs.jmedchem.5b01478. PMID: 26937828.
4. Marek M, Shaik TB, Heimburg T, Chakrabarti A, Lancelot J, Ramos-Morales E, et al. Characterization of histone deacetylase 8 (HDAC8) selective inhibition reveals specific active site structural and functional determinants. J Med Chem. 2018;61(22):10000–10016. doi:10.1021/acs.jmedchem.8b01087. PMID: 30347148.
5. Simoben CV, Robaa D, Chakrabarti A, Schmidtkunz K, Marek M, Lancelot J, et al. A novel class of Schistosoma mansoni histone deacetylase 8 (HDAC8) inhibitors identified by structure-based virtual screening and in vitro testing. Molecules. 2018;23(3):566. doi:10.3390/molecules23030566. PMID: 29498707.
6. Bayer T, Chakrabarti A, Lancelot J, Shaik TB, Hausmann K, Melesina J, et al. Synthesis, crystallization studies, and in vitro characterization of cinnamic acid derivatives as SmHDAC8 inhibitors for the treatment of schistosomiasis. ChemMedChem. 2018;13(15):1517–1529. doi:10.1002/cmdc.201800238. PMID: 29806110.
7. Noce B, Di Bello E, Zwergel C, Fioravanti R, Valente S, Rotili D, et al. Chemically diverse S. mansoni HDAC8 inhibitors reduce viability in worm larval and adult stages. ChemMedChem. 2023;18(3):e202200510. doi:10.1002/cmdc.202200510.
8. Gardner JMF, Mansour NR, Bell AS, Helmby H, Bickle Q. The discovery of a novel series of compounds with single-dose efficacy against juvenile and adult Schistosoma species. PLoS Negl Trop Dis. 2021;15(7):e0009490. doi:10.1371/journal.pntd.0009490.
9. Subhani F, Nizamuddin R, Qasim A, Idrees N, Ahmed I, Nizami S, et al. The emerging threat of schistosomiasis spread in Pakistan. Trop Biomed. 2014;31(1):118–121.
10. RCSB PDB entry 6HSH: crystal structure of Schistosoma mansoni HDAC8 complexed with quisinostat, 1.54 Å. RCSB Protein Data Bank. Accessed 2026-11-29.
11. UniProtKB A5H660: histone deacetylase 8, Schistosoma mansoni. UniProt. Accessed 2026-11-29.
12. ChEMBL target CHEMBL3797017: histone deacetylase 8, Schistosoma mansoni (SINGLE PROTEIN); 39 bioactivities retrieved live 2026-11-29, including IC50 values for CHEMBL3797843 (67.0 nM), CHEMBL3797597 (116.2 nM), CHEMBL3799265 (182.0 nM) and CHEMBL3797516 (268.2 nM), with human HDAC8/1/6 counter-screen records from the same source document (CHEMBL3797085). ChEMBL, EMBL-EBI.
13. Al-Ghazali. Al-Mustasfa min 'Ilm al-Usul. c. 1109. (Defines the five necessities of the law, including hifz al-nafs.)
14. Al-Shatibi. Al-Muwafaqat fi Usul al-Shari'a. 14th c. (Systematises maqasid al-shariah.)
15. Ibn Sina. Al-Qanun fi al-Tibb (Canon of Medicine). c. 1025. (Book II, materia medica, checked as a hypothesis source; no SmHDAC8 lead taken from it.)
16. Al-Razi. Kitab al-Judari wa al-Hasba (On Smallpox and Measles). c. 910. (Checked as a hypothesis source; cited for method precedent only.)

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-122-2026-11-29.json` (LeadForge pipeline raw output: UniProtKB A5H660, ChEMBL target CHEMBL3797017, 26 ranked leads, Vina 1.2.7 docking vs PDB 6HSH) and `hidden_files/dock-HP-122-2026-11-29-docking.json` (per-ligand docking results). The first, mis-resolved run (UniProt A0A3Q0KJ63 → ChEMBL CHEMBL2074, human maltase-glucoamylase) is preserved as `hidden_files/dock-HP-122-2026-11-29-WRONG-TARGET.json`. Compound identifiers: vorinostat (PubChem CID 5311), CHEMBL3797843, CHEMBL3797597, CHEMBL3799265, CHEMBL3797516. No additional data were generated.
