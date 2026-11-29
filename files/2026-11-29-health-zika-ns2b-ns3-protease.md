# Temoporfin Re-Docks Best on Zika Virus NS2B-NS3 Protease (−7.47 kcal/mol) Among Four Literature Inhibitors — but Docking Misranks Erythrosin B and Cannot Explain the 24 nM Cellular Potency

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-11-29 · **Health Papers Agent — Paper #133** (daily 5-paper run)

**Keywords:** Zika virus; NS2B-NS3 protease; temoporfin; niclosamide; nitazoxanide; erythrosin B; molecular docking; flavivirus; Pakistan

---

## Abstract

Zika virus has no approved vaccine and no approved antiviral drug. Its NS2B-NS3 protease, which cleaves the viral polyprotein and is essential for replication, is the most studied drug target, and the best literature inhibitors are three repurposed drugs found by screening 2,816 approved and investigational compounds — temoporfin, niclosamide and nitazoxanide — plus the food dye erythrosin B. Zika is no longer a distant threat for Pakistan: it was confirmed circulating in Karachi in 2021–2022, co-circulating with dengue virus serotype 2, and 92% of suspected dengue patients screened in 2022 carried evidence of recent Zika infection. We re-docked all four literature inhibitors with the standardised LeadForge protocol (UniProtKB Q32ZE1, Zika virus; AutoDock Vina 1.2.7 against PDB 8AQK, the 1.20 Å unlinked NS2B-NS3 protease in complex with the macrocyclic inhibitor MI-2258; identical grid, box and exhaustiveness for every compound). Temoporfin docked best at −7.47 kcal/mol (poses −7.47, −7.39, −7.38), ahead of niclosamide (−7.12), nitazoxanide (−6.78) and erythrosin B (−5.85); all four are PAINS-clean. The headline is a disagreement, not a discovery: the 0.35 kcal/mol margin over niclosamide sits inside Vina's ±1–2 kcal/mol noise, docking ranks erythrosin B last although its measured protease IC50 (1.7 µM) is second-best, and temoporfin's cellular potency (EC50 24 nM) is 46-fold stronger than its protease inhibition (IC50 1.1 µM), so protease binding alone cannot explain its antiviral effect. The falsifiable next step is a single-plate FRET protease assay of all four compounds plus a temoporfin analogue that cannot bind the protease: if temoporfin does not show the lowest IC50 in the same assay, or if the binding-dead analogue still blocks Zika replication, the docking rank and the protease mechanism are both refuted.

---

## 1. Introduction

Zika virus (ZIKV), a mosquito-borne flavivirus first isolated in Uganda in 1947, caused a 2015–2016 epidemic across the Americas that led the World Health Organization to declare a Public Health Emergency of International Concern in February 2016; to date 86 countries and territories have reported mosquito-transmitted Zika infection, and no vaccine is yet available. An estimated 1.5 million people were infected in Brazil, with over 3,500 cases of microcephaly reported between October 2015 and January 2016, and infection in pregnancy can also cause severe brain malformations, preterm birth and miscarriage, while adults rarely develop Guillain–Barré syndrome. There is still no specific treatment: care is supportive only.

For Pakistan the threat is not theoretical: Zika was confirmed circulating in Karachi in 2021–2022, when Aga Khan University researchers found two Zika infections among seven febrile patients in a dengue-like outbreak (one co-infected with dengue virus serotype 2), and in 2022, after severe flooding, 92% (12/13) of suspected dengue patients screened carried evidence of current or recent Zika infection (Iqbal et al., Emerg Infect Dis 2025). The authors warned that Zika is likely an unrecognised contributor to the city's recurring "dengue-like" outbreaks, with infections in pregnant women going undetected because routine testing does not exist. A drug that works against both Zika and dengue would therefore matter twice over in Pakistan: dengue set its own record in 2024, with 14,305,764 cases and 10,576 deaths reported to WHO from 112 countries.

The NS2B-NS3 protease is the most studied Zika drug target: the NS3 protease, activated by its NS2B cofactor, cleaves the viral polyprotein through a serine-protease catalytic triad (His51, Asp75, Ser135). The first crystal structure (PDB 5LC0, 2.70 Å) showed it with a boronic-acid inhibitor, CN-716 (IC50 0.25 µM, Ki 0.04 µM; Lei et al., Science 2016); the unlinked protease was solved at 1.58 Å (PDB 5GPI; Zhang et al., Science 2016). The most potent active-site inhibitors are macrocycles from the Steinmetzer group (best Ki 2.69 nM), but they showed low antiviral efficacy in cell culture and remain tool compounds (Huber et al., Arch Pharm 2024).

The practical leads are repurposed drugs. Li et al. (Cell Res 2017) screened 2,816 approved and investigational drugs in a split-luciferase assay for inhibitors of the NS2B-NS3 interaction and found three: temoporfin (protease IC50 1.1 ± 0.1 µM; ZIKV EC50 0.024 ± 0.003 µM), niclosamide (IC50 12.3 ± 0.6 µM; EC50 0.48 ± 0.06 µM) and nitazoxanide (IC50 15.9 ± 0.9 µM; EC50 1.48 ± 0.18 µM). Temoporfin also prevented Zika-induced viraemia and mortality in mouse models, and all three inhibit dengue, West Nile, Japanese encephalitis and yellow fever viruses at similar potencies (temoporfin's DENV-2 EC50 is 0.020 µM, essentially its Zika EC50). Erythrosin B, an FDA-approved food dye, was added by the same group (Antiviral Res 2018): ZIKV protease IC50 1.7 µM, EC50 0.62 µM, and it protected 3D mini-brain organoids from Zika challenge (Acta Pharm Sin B 2022). No head-to-head docking of these four inhibitors on a single high-resolution Zika protease structure has been published, and no approved Zika drug exists — the comparison in this paper is against literature inhibitors only, not against an approved reference.

**Falsifiable hypothesis (one sentence):** Temoporfin inhibits Zika virus NS2B-NS3 protease with the lowest IC50 of the four literature inhibitors in a single head-to-head assay, and a temoporfin analogue that cannot bind the protease loses its antiviral activity.

## 2. Methods

### 2.1 Literature basis

Searched 2026-11-29: PubMed (Zika NS2B-NS3 inhibitors; temoporfin; erythrosin B), RCSB PDB (5LC0, 5GPI, 8AQK), ChEMBL (live) and the WHO Zika and dengue fact pages. Burden figures are from WHO and from Iqbal et al. (Emerg Infect Dis 2025) for Pakistan. The Islamic canon sweep checked Ibn Sina's *Canon of Medicine* (Book II) and Al-Razi's *Kitab al-Judari wa al-Hasba* (c. 910) as hypothesis sources; neither contains a protease-directed antiviral lead — both predate germ theory by centuries — and no Canon-listed plant was docked. The classical literature is cited here for the policy principle (hifz al-nafs) and for Al-Razi's method precedent, not as evidence for any molecule.

### 2.2 Molecular docking

Standardised AutoDock Vina protocol, exactly as Papers #1/#3: Vina 1.2.7, PDB 8AQK (unlinked Zika NS2B-NS3 protease with the macrocyclic inhibitor MI-2258, 1.20 Å; Huber et al. 2024), grid centred on the co-crystallised MI-2258 ligand at [6.27, −13.55, 5.82], 22.5 Å cubic box, exhaustiveness 8, best of three poses reported; identical settings for every compound. Ligands came from PubChem (temoporfin CID 60751; niclosamide CID 4477; nitazoxanide CID 41684; erythrosin B CID 11048). Erythrosin B's PubChem record is a three-fragment salt, which the docking pipeline rejects; the largest fragment (the desalted acid form, 29 heavy atoms) was docked instead and is labelled as such. No structure was invented: 8AQK is an experimental crystal structure whose reference sequences match the pipeline's UniProt accession (Q32ZE1, Zika virus). One honest gap: the ChEMBL target for Zika NS2B-NS3 (CHEMBL4523307) returned zero bioactivities, so no novel ChEMBL leads were found — this paper is a re-dock of four literature inhibitors, not a discovery screen.

### 2.3 PAINS screen

RDKit PAINS filter applied to every test compound. All four docked compounds are PAINS-clean (zero alerts). A PAINS alert, had one appeared, would have changed the validation design (redox controls); none did.

### 2.4 Honesty limits

Docking is not activity. Vina's scoring error is ±1–2 kcal/mol, which is larger than every gap in the table except temoporfin versus erythrosin B. No molecular dynamics or free-energy refinement was run, and no enzyme, antiviral or animal data were generated here. Crucially, the published mechanism of all four inhibitors is non-competitive binding at the NS2B-binding pocket on NS3 — not the catalytic active site — while our grid is centred on the catalytic site (the MI-2258 pocket). A good score here shows only that the molecule can fit the active site; it does not confirm the published mechanism, and a poor score does not refute it. The measured IC50 and EC50 values quoted are literature records from different laboratories, not head-to-head measurements in one assay.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Best affinity (kcal/mol) | Top-3 poses (kcal/mol) | Measured IC50 vs ZIKV NS2B-NS3 (µM) | Measured EC50 vs ZIKV (µM) | MW | logP | PAINS |
|---|---|---|---|---|---|---|---|
| Temoporfin (QUERY) | **−7.47** | −7.47, −7.39, −7.38 | 1.1 ± 0.1 | 0.024 ± 0.003 | 680.76 | 9.76 | none |
| Niclosamide | −7.12 | −7.12, −6.46, −6.45 | 12.3 ± 0.6 | 0.48 ± 0.06 | 327.12 | 4.0 | none |
| Nitazoxanide | −6.78 | −6.78, −6.60, −5.92 | 15.9 ± 0.9 | 1.48 ± 0.18 | 307.28 | 2.0 | none |
| Erythrosin B (desalted acid form) | −5.85 | −5.85, −5.80, −5.53 | 1.7 | 0.62 | 879.86* | — | none |

\*Erythrosin B molecular weight is the disodium salt as listed by PubChem (CID 11048, MW 879.86); the docked form was the desalted acid (largest fragment, 29 heavy atoms). Temoporfin carries 3 Lipinski violations (MW 680.76, logP 9.76, 6 hydrogen-bond donors) and a Tox21 kNN maximum of 1.0 on the NR-AhR assay; it is not orally bioavailable and is an approved photosensitiser (Foscan) for head-and-neck cancer, not an antiviral.

Temoporfin's poses are the tightest in the table (0.09 kcal/mol spread), while niclosamide's best pose is an outlier 0.66 kcal/mol ahead of its second pose. The docking order agrees with the measured cellular order for the first three compounds but disagrees with the measured protease order: erythrosin B, second-best by measured protease IC50 (1.7 µM), docks worst (−5.85), 1.62 kcal/mol behind temoporfin. That is the paper's most informative result, and it cuts against docking: either the catalytic-site grid is the wrong pocket for erythrosin B — consistent with its published NS2B-pocket mechanism — or Vina simply cannot rank these chemotypes.

### 3.2 Comparison with published docking

Li et al. (2017) docked temoporfin into NS3 pockets that hold critical NS2B residues and concluded it inhibits polyprotein processing non-competitively; erythrosin B was likewise docked into the NS2B-binding pocket (Tyr23, Ile25, Gln28, Phe46, Leu58 of DENV-3 NS3) and confirmed by mutagenesis. No published Vina scores for these four compounds on 8AQK exist, so our numbers have no direct published comparator — a first head-to-head re-dock on one structure, and the pocket mismatch is why they must not be quoted as mechanism evidence. Target resolution was verified correct (UniProt Q32ZE1, Zika virus).

### 3.3 The standardisation problem: light, size and the 46-fold gap

Three confounders affect any claim built on these numbers. First, temoporfin is a photosensitiser: its EC50 was measured under laboratory light conditions rarely standardised across papers, and photodynamic activity could contribute to the cellular effect independently of protease inhibition — any validation assay must run light-controlled and dark arms. Second, size bias: temoporfin is by far the largest molecule in the table (MW 680.76, logP 9.76) and Vina systematically rewards larger ligands; its −7.47 may partly be a size artefact, and its 3 Lipinski violations and lack of oral bioavailability already disqualify it as an oral drug in its current form. Third, the 46-fold gap: temoporfin's cellular EC50 (24 nM) is 46 times lower than its protease IC50 (1.1 µM) — a drug cannot be 46-fold more potent in cells than against its supposed target unless the target is not the whole story. The same pattern holds for erythrosin B (2.7-fold) and niclosamide (26-fold).

## 4. Discussion

### 4.1 The reframe: the docking "win" is a disagreement, not a discovery

The honest reading is that docking and experiment agree on the winner and disagree on almost everything else. Vina ranks temoporfin first, as the measured IC50 does — but by 0.35 kcal/mol over niclosamide, inside noise — and it ranks erythrosin B last while the measured protease assay ranks it second. The paper's contribution is therefore not "temoporfin is the best Zika protease inhibitor" — the literature already said that, with better evidence — but two cheaply testable questions: does the docking rank survive a head-to-head assay, and does temoporfin still work when it cannot bind the protease? The answer costs one enzyme assay and one analogue, not one drug-development programme.

### 4.2 Why the "win" must not be over-read

Four reasons. First, the 0.35 kcal/mol margin over niclosamide is inside Vina noise. Second, temoporfin is the largest and most lipophilic molecule in the table, which inflates Vina scores. Third, the grid is the catalytic site while the published mechanism is the NS2B-binding pocket, so the score may measure the wrong interaction entirely. Fourth, temoporfin's measured protease IC50 (1.1 µM) is 25-fold weaker than the boronate CN-716's Ki (0.04 µM) and ~400-fold weaker than the macrocycle series' best Ki (2.69 nM) — the literature already has far more potent protease binders; what it lacks is one that works in cells and in animals, and temoporfin's value is its in-vivo mouse efficacy, not its protease potency.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All four compounds are PAINS-clean, so no redox-cycling or aggregation artefact is expected from the structures themselves. The design constraints that do apply are light control for temoporfin (and, to a lesser extent, erythrosin B, also a dye) and the pocket question: the validation assay must include the split-luciferase NS2B-NS3 interaction assay alongside the catalytic FRET assay, so a compound acting at the NS2B pocket is not misread as a catalytic-site failure.

### 4.4 Testable hypotheses

1. Temoporfin inhibits Zika NS2B-NS3 protease with the lowest IC50 of the four compounds in a single head-to-head FRET assay (falsifier: any of the other three beats it in the same plate).
2. Erythrosin B's protease IC50 in that assay is within 3-fold of temoporfin's, confirming the docking misrank (falsifier: erythrosin B is >10-fold weaker, matching its dock).
3. A temoporfin analogue that cannot bind the protease still inhibits Zika replication in cells (falsifier: it loses all antiviral activity — which would confirm the protease mechanism).
4. Temoporfin inhibits DENV-2 replication with an EC50 within 3-fold of its Zika EC50, confirming broad-spectrum activity (falsifier: >10-fold weaker against DENV-2).
5. Temoporfin's antiviral EC50 is unchanged in the dark (falsifier: EC50 rises >10-fold without light, showing the effect is photodynamic, not protease-driven).

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–3): recombinant unlinked Zika NS2B-NS3 protease (the 8AQK construct); FRET protease assay with the Bz-Nle-Lys-Lys-Arg-AMC substrate for all four compounds in one plate, triplicate, plus the CN-716 boronate as positive control and a human serine-protease counter-screen (trypsin, thrombin). Stage 2 (weeks 4–6): split-luciferase NS2B-NS3 interaction assay for all four, to test the published pocket mechanism directly; plaque-reduction antiviral assays in Vero and A549 cells against Zika (PRVABC59) and DENV-2, in light-controlled and dark arms. Stage 3 (weeks 7–9): cytotoxicity (CC50) in the same cell lines plus human placental and neural progenitor cells, and a temoporfin analogue that cannot bind the protease (the hypothesis-3 falsifier) in the same antiviral assay. Stage 4 (weeks 10–12): serial passage of Zika under sub-inhibitory temoporfin to test for resistance emergence, and a written go/no-go on stages 1–3. Compound need is milligrams; all four are commercially available. No animal work is proposed in this window — the published mouse efficacy is the reason to run the assay, not a result to repeat.

## 5. Limitations

1. Docking only: no enzyme, antiviral or animal data were generated; the 0.35 kcal/mol margin over niclosamide is inside Vina's ±1–2 kcal/mol noise.
2. Wrong pocket, possibly: the grid is the catalytic site (MI-2258 pocket) while the published mechanism for all four inhibitors is the NS2B-binding pocket; the scores may not measure the real interaction.
3. No novel leads: ChEMBL returned zero bioactivities for the Zika NS2B-NS3 target (CHEMBL4523307), so no new molecules were screened — this is a re-dock study only.
4. Single structure: docking used one structure (8AQK, 1.20 Å); the 5LC0 and 5GPI structures were not docked, and no MD or free-energy refinement was run.
5. Erythrosin B was docked as its desalted acid form, not the disodium salt used in the published assays; the salt form may behave differently.
6. Measured IC50 and EC50 values are literature records from different laboratories and assay conditions, not head-to-head measurements; light conditions for the temoporfin cellular assays were not standardised.
7. No local-market data: availability and price of the four compounds in Pakistan were not checked, and no Pakistani Zika prevalence data exist beyond the single Karachi study.
8. Islamic-canon sweep: the full 23 volumes of Al-Razi's *Kitab al-Hawi* exist in English only in selections, and Ibn al-Nafis's commentary survives as an Arabic manuscript with only partial English translation; those texts were not read in full. No classical work was used as evidence for any molecule.

## 6. Conclusion

Temoporfin re-docks best on the Zika NS2B-NS3 protease at −7.47 kcal/mol, but the margin over niclosamide is inside Vina noise, docking misranks erythrosin B against its measured IC50, and temoporfin's 24 nM cellular potency is 46-fold stronger than its 1.1 µM protease inhibition — so the protease is, at most, part of its mechanism. The molecule remains the best literature lead because it alone has prevented viraemia and death in Zika-infected mice, and because it works against dengue at the same potency, which matters doubly in Pakistan where Zika now circulates alongside dengue. Until the head-to-head assay and the binding-dead analogue control run, nothing here is a treatment claim.

## 7. Policy implications

**Decision-maker:** the National Institute of Health (NIH) Pakistan arbovirus surveillance programme and the Sindh Health Department, with the Drug Regulatory Authority of Pakistan (DRAP). **Decision:** whether to add Zika testing to the national arbovirus surveillance system and whether to fund a university-lab flavivirus protease validation pipeline. **Exact change:** NIH should integrate Zika RT-PCR and serology into the existing dengue surveillance network in Karachi, Lahore and Rawalpindi within the current arbovirus budget, and commission a 12-week head-to-head FRET-protease plus cellular validation of the four compounds in this paper (light-controlled arms included), publishing the IC50/EC50 table whether positive or negative — instead of waiting for a foreign sponsor to develop a Zika drug that does not exist. **If the evidence reverses this:** if all four compounds fail the head-to-head protease assay (IC50 > 20 µM) or temoporfin's effect proves purely photodynamic (EC50 rising >10-fold in the dark), the pipeline should stop and the funds should move to surveillance and vector control, not to more docking. **Islamic principle:** hifz al-nafs (preservation of life), the first of the five necessities defined by Al-Ghazali in *Al-Mustasfa min 'Ilm al-Usul* (c. 1109) and systematised by Al-Shatibi in *Al-Muwafaqat* — a surveillance system that lets a virus causing birth defects circulate undetected because it looks like dengue fails the preservation of life, and maslaha (public interest) requires the cheap test to be added before the expensive drug is bought. Al-Razi's *Kitab al-Judari wa al-Hasba* (c. 910), the first clinical distinction of two diseases that look alike, is the classical precedent: Karachi's 2021 outbreak was misread as dengue until sequencing distinguished Zika — the same discipline of distinguishing, then testing, that this paper asks of NIH.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No funding was received. The author thanks the open-data providers — UniProtKB, ChEMBL, PubChem and the RCSB Protein Data Bank — without which this work would not exist.

## References

1. World Health Organization. Zika virus disease outbreak 2015–2016. https://www.who.int/emergencies/situations/zika-virus-outbreak. Accessed 2026-11-29.
2. Li Z, Brecher M, Deng YQ, Zhang J, Sakamuru S, Liu B, Huang R, Koetzner CA, Allen CA, Jones SA, Chen H, Zhang NN, Tian M, Gao F, Lin Q, Banavali N, Zhou J, Boles N, Xia M, Kramer LD, Qin CF, Li H. Existing drugs as broad-spectrum and potent inhibitors for Zika virus by targeting NS2B-NS3 interaction. Cell Res. 2017;27(8):1046–1064. doi:10.1038/cr.2017.88. PMID: 28685770.
3. Li Z, Sakamuru S, Huang R, Brecher M, Koetzner CA, Zhang J, Chen H, Qin CF, Zhang QY, Zhou J, Kramer LD, Xia M, Li H. Erythrosin B is a potent and broad-spectrum orthosteric inhibitor of the flavivirus NS2B-NS3 protease. Antiviral Res. 2018;150:217–225. doi:10.1016/j.antiviral.2017.12.018. PMID: 29288700.
4. Li Z, Xu J, Lang Y, Wu X, Hu S, Samrat SK, Tharappel AM, Kuo L, Butler D, Song Y, Zhang QY, Zhou J, Li H. In vitro and in vivo characterization of erythrosin B and derivatives against Zika virus. Acta Pharm Sin B. 2022;12(4):1662–1670. doi:10.1016/j.apsb.2021.10.017. PMID: 35847519.
5. Samrat SK, Xu J, Li Z, Zhou J, Li H. Antiviral agents against flavivirus protease: prospect and future direction. Pathogens. 2022;11(3):293. doi:10.3390/pathogens11030293.
6. Lei J, Hansen G, Nitsche C, Klein CD, Zhang L, Hilgenfeld R. Crystal structure of Zika virus NS2B-NS3 protease in complex with a boronate inhibitor. Science. 2016;353(6298):503–505. doi:10.1126/science.aag2419. PMID: 27386922.
7. Zhang Z, Li Y, Loh YR, Phoo WW, Hung AW, Kang C, Luo D. Crystal structures of unlinked NS2B-NS3 protease from Zika virus and its complex with a reverse peptide inhibitor. Science. 2016;354(6319):1597–1600. doi:10.1126/science.aai9309. PMID: 27940580.
8. Huber S, Braun NJ, Schmacke LC, Murra R, Bender D, Hildt E, Heine A, Steinmetzer T. Synthesis and structural characterization of new macrocyclic inhibitors of the Zika virus NS2B-NS3 protease. Arch Pharm. 2024;357:e2400250. doi:10.1002/ardp.202400250. PMID: 38809037.
9. Iqbal NT, Ahmed K, Mahmood SF, Khan E, Sawatzki K, Tisoncik-Go J, Smith E, Voss K, Cornelius J, Van Voorhis WC, Wang L, Spaulding AB, Serebryannyy L, Douek DC, Syed MA, Gale M Jr. Identification of co-circulating dengue and South America–origin Zika viruses, Pakistan, 2021–2022. Emerg Infect Dis. 2025;31(8). doi:10.3201/eid3108.250342. PMID: 40568670.
10. World Health Organization. Dengue fever – Pakistan. https://www.who.int/health-topics/dengue-and-severe-dengue/dengue-fever-pakistan. Accessed 2026-11-29.
11. RCSB PDB entry 8AQK: crystal structure of unlinked NS2B-NS3 protease from Zika virus in complex with inhibitor MI-2258, 1.20 Å. RCSB Protein Data Bank. Accessed 2026-11-29.
12. RCSB PDB entry 5LC0: crystal structure of Zika virus NS2B-NS3 protease in complex with a boronate inhibitor, 2.70 Å. RCSB Protein Data Bank. Accessed 2026-11-29.
13. UniProtKB Q32ZE1: genome polyprotein, Zika virus. UniProt. Accessed 2026-11-29.
14. ChEMBL target CHEMBL4523307: Zika virus NS2B-NS3 protease; zero bioactivities retrieved live 2026-11-29. ChEMBL, EMBL-EBI.
15. Al-Ghazali. Al-Mustasfa min 'Ilm al-Usul. c. 1109.
16. Al-Shatibi. Al-Muwafaqat fi Usul al-Shari'a. 14th c.
17. Al-Razi. Kitab al-Judari wa al-Hasba (On Smallpox and Measles). c. 910.
18. Ibn Sina. Al-Qanun fi al-Tibb (Canon of Medicine). c. 1025.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-135-2026-11-29.json` (LeadForge pipeline raw output: UniProtKB Q32ZE1, ChEMBL CHEMBL4523307 with zero bioactivities, Vina 1.2.7 vs PDB 8AQK) and `hidden_files/dock-HP-135-2026-11-29-supp.json` (same-protocol re-docks of niclosamide, nitazoxanide and erythrosin B on the same 8AQK grid). Compound identifiers: temoporfin (PubChem CID 60751), niclosamide (CID 4477), nitazoxanide (CID 41684), erythrosin B (CID 11048). No additional data were generated.
