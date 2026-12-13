# Agonists and Antagonists Dock Within 0.64 kcal/mol at Pseudomonas aeruginosa PqsR (MvfR): A Vina Benchmark at the Quinazolinone Pocket (4JVI)

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-12 · **Health Papers Agent — Paper #203** (daily 5-paper run)

**Keywords:** Pseudomonas aeruginosa; PqsR; MvfR; quorum sensing; anti-virulence; HHQ; PQS; molecular docking; AutoDock Vina; antimicrobial resistance

---

## Abstract

Carbapenem-resistant Pseudomonas aeruginosa is a high-priority pathogen on the WHO Bacterial Priority Pathogens List 2024, and its PqsR (MvfR) quorum-sensing regulator is an anti-virulence target: block the signal, disarm the bacterium, and in principle select less for resistance than a drug that kills. No PqsR antagonist is approved. We asked whether docking at the available antagonist structure can tell a PqsR antagonist from the native agonists it must out-compete. At the P. aeruginosa PqsR co-inducer binding domain (PDB 4JVI, 2.9 Å), we docked the co-crystallised quinazolinone antagonist 3-amino-7-chloro-2-nonylquinazolin-4(3H)-one, the three native agonists HHQ, PQS and NHQ, and the five most potent ChEMBL PqsR inverse agonists (IC50 5–9 nM) with AutoDock Vina under one protocol. The antagonist scored −7.70 kcal/mol and the three agonists scored −7.06 to −7.09 — a gap of only 0.61–0.64 kcal/mol, well inside Vina's ±1–2 kcal/mol noise, so docking cannot distinguish the drug-like antagonist from the signals that switch virulence on. The five inverse agonists scored better (−8.26 to −8.92) but all are larger and more lipophilic (logP 5.13–6.28), and their docking order runs backwards against measured potency (Spearman rho −0.79 for score versus IC50, n = 5, p = 0.11; potency range only 1.8-fold). The next step is a functional PqsR reporter assay with agonist and antagonist arms, not a bigger docking run. The claim would be refuted if re-docking at a second PqsR structure separated antagonist from agonists by more than 2 kcal/mol, or if a reporter assay showed the docking order reproduced in measured IC50 values.

---

## 1. Introduction

Bacterial antimicrobial resistance was directly responsible for an estimated 1.27 million deaths in 2019 and associated with 4.95 million deaths; *Pseudomonas aeruginosa* was one of the six leading pathogens for deaths associated with resistance [1]. Carbapenem-resistant *P. aeruginosa* sits in the high-priority tier of the WHO Bacterial Priority Pathogens List 2024 [2]. The local picture is not better: in Hyderabad, Sindh, *P. aeruginosa* was 9.3% of ESKAPEE clinical isolates in 2023–2024 and 48.2% of those isolates were carbapenem-resistant [3]. A drug that only kills harder feeds the same selection cycle. A drug that disarms is a different idea.

PqsR (also called MvfR) is a LysR-type transcriptional regulator at the centre of alkyl-quinolone quorum sensing in *P. aeruginosa*. It is activated by the Pseudomonas quinolone signal (PQS; 2-heptyl-3-hydroxy-4(1H)-quinolone), its precursor HHQ (2-heptyl-4-hydroxyquinoline) and their C9 congeners including NHQ (2-nonyl-4-hydroxyquinoline), and it drives autoinduction of signal biosynthesis and up-regulation of virulence determinants [4]. Blocking PqsR should attenuate virulence without directly threatening bacterial growth. That is the anti-virulence argument: benzamide–benzimidazole MvfR inhibitors suppressed acute and persistent murine infections without perturbing bacterial growth [5], and the M64 member of that series is a competitive inhibitor that binds the same hydrophobic cavity as the native ligands [6]. Social-evolution experiments add the resistance argument, with a condition: quorum-sensing-deficient "cheater" mimics prevented enrichment of resistant-mimic cooperators only when nutrient acquisition was public, suggesting resistance to a quorum-sensing inhibitor would not automatically spread [7]. Disarm, not kill — but the condition matters, and no PqsR antagonist has reached clinical trials, let alone approval; even the optimised quinazolinone compound 61 (reporter IC50 1 µM, Kd 10 nM for the ligand-binding domain) is a hit-to-lead starting point [8].

The question this paper asks is narrower and cheaper: before anyone runs a docking screen for a "better PqsR antagonist", can docking at the available antagonist-bound structure tell an antagonist apart from the native agonists — the one distinction the whole therapeutic idea depends on?

**Falsifiable hypothesis:** at the 4JVI pocket, Vina will score the co-crystallised quinazolinone antagonist at least 2 kcal/mol better than each native agonist (HHQ, PQS, NHQ), and will rank five known PqsR inverse agonists in the same order as their measured IC50 values. **Causal identification: association only** — a docking score is a computational association between a ligand and a static structure, not a causal claim about transcription in a living cell, and it is confounded above all by the fact that agonist and antagonist bind the same pocket in a similar orientation [4], which is stated, not hidden.

## 2. Methods

### 2.1 Literature basis

Searched PubMed, the RCSB Protein Data Bank, ChEMBL and PubChem on 12 December 2026 for: PqsR/MvfR structure and ligands, quinazolinone and benzamide–benzimidazole antagonists, anti-virulence resistance selection, the WHO Bacterial Priority Pathogens List 2024, global AMR burden, and *P. aeruginosa* resistance in Pakistan. The latest research-team digest (14 November 2026) contained no PqsR item. Every citation in the References was verified against its publisher or PubMed record. The Islamic literature sweep (see §7) checked the principles behind the policy recommendation; gaps are stated in §5.

### 2.2 Molecular docking

Standardised AutoDock Vina 1.2.7 protocol [9], as in Papers #1 and #3. Target audit first, because the pipeline failed twice in instructive ways. The standard run with target "Quinolone signal response protein PqsR (MvfR)" returned target_not_found — no UniProt/ChEMBL hit for that exact phrase (preserved in `hidden_files/dock-HP-159-2026-12-12.json`). A second pipeline run ("Transcriptional regulator MvfR") resolved UniProt correctly — Q9I4X0, MVFR_PSEAE, *Pseudomonas aeruginosa* PAO1 — but ChEMBL wrongly, to CHEMBL2074, human maltase-glucoamylase; its 55 ligands are human-enzyme inhibitors and were excluded, not docked. The correct ChEMBL target, found by direct search, is CHEMBL2424500 (Transcriptional regulator MvfR, *P. aeruginosa* PA14, 303 activities). Structure: PDB 4JVI (2.9 Å, X-ray), the *P. aeruginosa* PqsR co-inducer binding domain (residues 94–309) in complex with the quinazolinone inhibitor 3NH2-7Cl-C9QZN [4]. Binding site: the co-crystallised antagonist (residue QZN, chain A, 22 atoms). The centre was audited independently: direct centroid of the 22 QZN atoms is (−33.49, 56.87, 9.10), identical to the pipeline's `_ligand_center` output — a distance of 0.00 Å. Grid box 22.5 Å, exhaustiveness 8, three poses per ligand, best pose reported; all nine ligands at the same centre under identical conditions.

Query choice, stated plainly: there is no approved PqsR drug, and the literature antagonist "M64" does not resolve in PubChem (name lookup returns 404), so it cannot be verified as a query compound and was not used. The query is instead 3-amino-7-chloro-2-nonylquinazolin-4(3H)-one — the 4JVI co-crystallised antagonist itself — which PubChem resolves cleanly (CID 71627415, C17H24ClN3O, MW 321.8). The five comparators are the most potent pChEMBL entries for CHEMBL2424500 (inverse-agonist IC50 5–9 nM, SMILES from the ChEMBL record). The three native agonists are PubChem-verified: HHQ CID 164974, PQS CID 2763159, NHQ CID 9856730. Spearman correlation was computed between best docking score and measured IC50 for the five comparators.

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) [10] run on every ligand. Results in Table 1. A PAINS alert is reported, never hidden; it changes the validation design (§4.3).

### 2.4 Honesty limits

Docking is not activity, and here it is not even direction. Vina's noise is ±1–2 kcal/mol, so only gaps above ~2 kcal/mol are resolved. No molecular dynamics, no free-energy refinement and no experimental data were generated. **The central confounder, stated in bold: agonist and antagonist occupy the same hydrophobic pocket in a similar orientation — Ilangovan et al. showed the quinazolinone antagonist bound like the native agonist NHQ, and a simple OH-for-NH2 isostere exchange switches a quinazolinone from agonist to antagonist [4]. A docking score measures static fit in that pocket; it cannot measure the conformational consequence that decides whether PqsR switches the pqs operon on or off. A better score can belong to a better agonist.** A second confounder: the five inverse agonists are all larger and more lipophilic than the query and the native signals, and Vina rewards buried hydrophobic surface, so their better scores may be a size effect, not a potency effect. A third: the measured IC50 values span only 1.8-fold (5–9 nM) and come from a heterologous reporter format, so the potency order is approximate. A fourth: 4JVI is a truncated binding domain at 2.9 Å, not full-length PqsR on DNA in a cell.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Role | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS | MW | logP | Lipinski violations | Measured potency (ChEMBL) |
|---|---|---|---|---|---|---|---|---|
| CHEMBL5613188 | inverse agonist | **−8.92** | −8.92, −8.88, −8.65 | clean | 427.88 | 6.28 | 1 | IC50 8 nM (pChEMBL 8.10) |
| CHEMBL5613166 | inverse agonist | −8.86 | −8.86, −8.79, −7.91 | clean | 393.90 | 6.26 | 1 | IC50 9 nM (pChEMBL 8.05) |
| CHEMBL5614294 | inverse agonist | −8.58 | −8.58, −8.57, −8.39 | clean | 427.88 | 6.28 | 1 | IC50 8 nM (pChEMBL 8.10) |
| CHEMBL5613568 | inverse agonist | −8.39 | −8.39, −8.19, −7.76 | clean | 384.89 | 5.13 | 1 | IC50 5 nM (pChEMBL 8.30) |
| CHEMBL5614116 | inverse agonist | −8.26 | −8.26, −8.15, −7.94 | clean | 384.46 | 5.48 | 1 | IC50 5 nM (pChEMBL 8.30) |
| 3NH2-7Cl-C9QZN (query) | co-crystallised antagonist | −7.70 | −7.70, −7.62, −7.61 | clean | 321.85 | 4.06 | 0 | — (structural antagonist [4]) |
| PQS | native agonist | −7.09 | −7.09, −7.05, −7.02 | clean | 259.35 | 3.75 | 0 | — (native signal) |
| HHQ | native agonist | −7.08 | −7.08, −6.91, −6.88 | clean | 243.35 | 4.04 | 0 | — (native signal) |
| NHQ | native agonist | −7.06 | −7.06, −6.94, −6.81 | clean | 271.40 | 4.82 | 0 | — (native signal) |

Table 1. Vina docking at the quinazolinone site of *P. aeruginosa* PqsR (PDB 4JVI, centre −33.49, 56.87, 9.10; box 22.5 Å; exhaustiveness 8). Measured potencies are the ChEMBL-reported values for target CHEMBL2424500 retrieved live.

### 3.2 The antagonist–agonist gap is inside the noise, and the potency ranking runs backwards

The hypothesis fails on both clauses — a loss, reported as plainly as a win. The antagonist beats the agonists by only 0.61–0.64 kcal/mol (−7.70 versus −7.06 to −7.09), less than a third of the 2 kcal/mol the hypothesis required and well inside Vina noise: at this pocket, docking cannot tell the antagonist from the signals that activate PqsR. The three agonists are indistinguishable from each other (spread 0.03 kcal/mol) despite PQS carrying the extra 3-hydroxy group that gives it functions HHQ lacks [4]. The five inverse agonists do score better than the query (by 0.56–1.22 kcal/mol — also inside or at the edge of noise), but their order is inverted against measurement: the two most potent compounds (both IC50 5 nM) dock fourth and fifth, the least potent (9 nM) docks second, and Spearman rho between docking score and IC50 is −0.79 (n = 5, p = 0.11) — not significant, and the 1.8-fold potency range was always too narrow to rank, but the direction is wrong, not merely unresolved. The whole nine-compound spread is 1.86 kcal/mol, under the noise boundary. What the table actually sorts by is size and lipophilicity: every compound above −8.2 has logP above 5 and one Lipinski violation; every compound below −7.7 has logP below 5 and none.

### 3.3 Comparison with published docking and the quality problem

Published PqsR work does not rest on docking scores alone: the quinazolinone series was built by ligand-based design with whole-cell readouts of signal biosynthesis, virulence gene expression and biofilm [4]; the benzamide–benzimidazoles came from a whole-cell screen that required virulence inhibition without growth inhibition [5]; compound 61 came from virtual screening coupled to whole-cell validation, with ITC binding (Kd 10 nM) and a co-crystal structure [8]. That pattern is the quality control this benchmark argues for: in every successful case, a functional assay — not a score — decided agonist from antagonist. The resistance-selection quality problem is parallel: the "disarm, don't kill" advantage is conditional on social context (public versus private nutrient acquisition [7]) and on the absence of compensatory mutation — a single I68F substitution in the DNA-binding linker already confers M64 insensitivity in the laboratory [6]. Anti-virulence lowers selection pressure; it does not abolish evolution.

## 4. Discussion

### 4.1 The reframe: the benchmark measures the method, not the molecules

The query antagonist finishing sixth does not make it a weak antagonist — it is the compound crystallised in the pocket, and its series blocked signal production, virulence factor production and biofilm [4]. The native agonists scoring −7.06 to −7.09 does not make them weak signals; they activate PqsR at physiological concentrations in the cell. What the table measures is Vina's ability to separate function at a pocket where agonist and antagonist bind alike. It cannot: 0.64 kcal/mol is the whole separation, inside noise, and the one structural change known to flip agonist to antagonist (OH for NH2 [4]) is exactly the kind of change a hydrophobic-fit score is blind to. That is a useful negative result, because the same pipeline — same protocol, same noise — ranks candidates in this programme. A PqsR "lead" that beats the query by 1 kcal/mol in this setup may be a better antagonist, a better agonist, or merely a bigger, greasier molecule; the score does not say which, and advancing it without a functional assay risks developing a virulence activator.

### 4.2 Why the "win" must not be over-read

CHEMBL5613188's 1.22 kcal/mol lead over the query is inside noise, its measured potency (8 nM) is worse than the two compounds docking last, and it carries logP 6.28 — the joint-highest in the table. All five inverse agonists violate Lipinski on logP; the query and the three native signals violate nothing. The inverted Spearman correlation (−0.79, p = 0.11) is not proof of anti-ranking at n = 5, but combined with the size/logP sorting it is enough to refuse the headline "new compound beats the antagonist". Four independent reasons — noise, inverted order, lipophilicity confound, agonist/antagonist blindness — any one of which is enough.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All nine compounds are PAINS-clean, so no artefact controls are triggered by the screen itself. The real artefact risks in validation are different: the five inverse agonists are lipophilic (logP 5.13–6.28), so the reporter assay needs a detergent control and a growth-curve arm to prove virulence inhibition without growth inhibition — the defining claim of the anti-virulence approach [5] — plus a counter-screen in a PqsR-independent reporter to rule out general transcription or luminescence interference, and LC-MS identity confirmation before any potency comparison is believed.

### 4.4 Testable hypotheses

1. **Docking score does not separate PqsR agonists from antagonists at 4JVI.** Falsifier: a *PpqsA* reporter assay in *P. aeruginosa* measuring activation (agonist arm, no added signal) and inhibition (antagonist arm, plus HHQ/PQS) for all nine compounds; refuted if the docking order predicts the functional direction and rank.
2. **The inverse agonists' better scores are a size/logP effect, not a potency effect.** Falsifier: re-dock size-matched decoys of similar MW/logP with no PqsR activity; refuted if the five inverse agonists still outscore matched decoys by more than 2 kcal/mol.
3. **The query antagonist's functional potency is better than its docking rank suggests.** Falsifier: reporter IC50 for 3NH2-7Cl-C9QZN side by side with CHEMBL5614116 and CHEMBL5613568 in the same assay; refuted if its IC50 is worse than both by more than tenfold.
4. **Resistance to a PqsR antagonist emerges slower than resistance to a bactericidal control under public-goods conditions, and not under private-goods conditions.** Falsifier: serial-passage evolution experiment in both nutrient regimes [7]; refuted if resistance frequencies are equal across regimes.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain the query antagonist, HHQ and PQS as reference standards and the five ChEMBL inverse agonists by synthesis or purchase; confirm identity and purity by LC-MS. Stage 2 (weeks 3–6): *PpqsA*-lux reporter assay in *P. aeruginosa* PAO1, agonist and antagonist arms for all nine compounds, n = 3 independent experiments, IC50/EC50 with HHQ as internal control in every run, plus growth-curve, detergent and PqsR-independent-reporter controls. Stage 3 (weeks 7–9): pyocyanin and signal (HHQ/PQS) quantification for the two best functional antagonists, and a biofilm arm, following the readouts that validated the published series [4, 8]. Stage 4 (weeks 10–12): analysis against the pre-registered criterion (does docking order predict functional direction or rank?) and write-up, including all negative results. The assays are standard bench microbiology; the pre-registration is the discipline that makes the result believable. Work with *P. aeruginosa* requires appropriate biosafety containment and institutional approval.

## 5. Limitations

1. **Docking only.** No biochemical, cellular or functional data were generated; a Vina score is not an IC50 and carries no information about agonist versus antagonist direction.
2. **Noise margin.** Only gaps above ~2 kcal/mol are resolved; the entire table spans 1.86 kcal/mol, so no pairwise ranking in it is resolved.
3. **Agonist/antagonist confounder.** Agonist and antagonist bind the same pocket in similar orientation [4]; static fit cannot measure the conformational consequence that decides transcription.
4. **Known actives only.** All five comparators are characterised PqsR inverse agonists from ChEMBL; nothing new was discovered.
5. **Narrow, mixed potency measures.** IC50 values span 1.8-fold from a heterologous reporter format; the ranking clause of the hypothesis was barely testable, and Spearman rho at n = 5 is underpowered (p = 0.11).
6. **Pipeline target failures.** The standard target phrase found nothing and the pipeline's ChEMBL resolution picked human maltase-glucoamylase (CHEMBL2074); the benchmark was rebuilt on the correct target (CHEMBL2424500) by direct search, and both failures are preserved in the data files. A pipeline that can silently dock human-enzyme ligands against a bacterial pocket needs the organism audit this paper performed.
7. **Query substitution.** M64, the best-known literature antagonist, does not resolve in PubChem and could not be identity-verified as a query; the co-crystallised quinazolinone antagonist was used instead, which biases the benchmark in docking's favour (the pocket was solved with it) — and docking still could not separate it from agonists beyond noise.
8. **Single structure, rigid receptor, truncated domain.** One pocket conformation at 2.9 Å, residues 94–309, no DNA, no membrane, no full-length conformational change.
9. **No Pakistan functional data.** Local resistance data exist [3], but no local PqsR reporter assay, antagonist availability or price data were identified.
10. **Islamic canon gap.** The principles in §7 are taken from the digitised canon map and the Qur'anic text; Al-Ghazali's *Al-Mustasfa* and Al-Shatibi's *Al-Muwafaqat* were not read in full Arabic in this run, most of Al-Razi's *Kitab al-Hawi* is available in English only in selections, and untranslated/undigitised manuscripts were not covered. The sweep covers the available digitised canon relevant to the question, not every book ever written.

## 6. Conclusion

At the 4JVI pocket of *P. aeruginosa* PqsR, the co-crystallised antagonist scores −7.70 kcal/mol and the three native agonists score −7.06 to −7.09 — a 0.64 kcal/mol separation inside Vina noise — while five potent inverse agonists score better mainly by being larger and more lipophilic, in an order inverted against their measured IC50 values. Docking at this pocket cannot distinguish disarming a pathogen from arming it, which is the one distinction anti-virulence therapy depends on. The next step is a functional reporter assay with agonist and antagonist arms, not a bigger docking run, and no PqsR candidate should advance on a docking score alone.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and the Ministry of National Health Services.** Decision: what evidence to require before any anti-virulence (quorum-sensing) agent is registered or publicly procured in Pakistan. **Exact change: require functional evidence of direction — a reporter or virulence-factor assay showing antagonism without growth inhibition, plus a resistance-emergence (serial-passage) study — as a registration condition for any PqsR-class agent, instead of accepting binding or docking data; and fund the Hyderabad-style isolate surveillance [3] as a standing national programme, because a disarming drug aimed at a pathogen that is already 48.2% carbapenem-resistant in Sindh isolates must be aimed with current local data, not imported assumptions.** Reversal condition: if a PqsR antagonist arrives with human trial data showing clinical benefit and no resistance signal, fast-track registration with routine monitoring. **Decision-maker: university pharmacy and microbiology departments (including SMBBMU).** Decision: what to do with docking results on quorum-sensing targets. **Exact change: run the 8–12-week functional validation in §4.5 before any "PqsR antagonist lead" claim leaves the department, and teach the agonist/antagonist blindness of docking as a standard caution in computational practicals, rather than importing a docking score as a conclusion.** The Islamic principle behind both recommendations is *hifz al-nafs* (preservation of life, one of the five objectives of the law in Al-Ghazali's *Al-Mustasfa*, systematised by Al-Shatibi in *Al-Muwafaqat*) and *maslaha* (public benefit): a policy that registers a possible virulence activator on fit alone fails the preservation-of-life test, and stewardship that preserves antibiotic usefulness for the next patient is public benefit across generations. The Qur'an states the priority plainly — "whoever saves a life, it is as if he has saved all mankind" (Qur'an 5:32) [11] — and requiring proof of direction before registration is the institutional form of that verse. The anti-virulence idea itself fits the same frame: restrain the harm, preserve the shared good — here, the antibiotic commons — rather than escalating force and selecting for worse resistance.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. Antimicrobial Resistance Collaborators. Global burden of bacterial antimicrobial resistance in 2019: a systematic analysis. Lancet. 2022;399(10325):629–655. doi:10.1016/S0140-6736(21)02724-0. PMID: 35065702.
2. Sati H, Carrara E, Savoldi A, et al.; WHO Bacterial Priority Pathogens List Advisory Group. The WHO Bacterial Priority Pathogens List 2024: a prioritisation study to guide research, development, and public health strategies against antimicrobial resistance. Lancet Infect Dis. 2025;25(9):1033–1043. doi:10.1016/S1473-3099(25)00118-5. PMID: 40245910.
3. Ilyas MA, Hashmi MS. Prevalence and antimicrobial resistance trends of ESKAPEE pathogens in clinical isolates from Hyderabad, Pakistan: a cross-sectional study. IJID Reg. 2026;20:100950. doi:10.1016/j.ijregi.2026.100950. PMID: 42633120.
4. Ilangovan A, Fletcher M, Rampioni G, et al. Structural basis for native agonist and synthetic inhibitor recognition by the Pseudomonas aeruginosa quorum sensing regulator PqsR (MvfR). PLoS Pathog. 2013;9(7):e1003508. doi:10.1371/journal.ppat.1003508. PMID: 23935486.
5. Starkey M, Lepine F, Maura D, et al. Identification of anti-virulence compounds that disrupt quorum-sensing regulated acute and persistent pathogenicity. PLoS Pathog. 2014;10(8):e1004321. doi:10.1371/journal.ppat.1004321. PMID: 25144274.
6. Kitao T, Lepine F, Babloudi S, et al. Molecular insights into function and competitive inhibition of Pseudomonas aeruginosa multiple virulence factor regulator. mBio. 2018;9(1):e02158-17. doi:10.1128/mBio.02158-17. PMID: 29339431.
7. Mellbye B, Schuster M. The sociomicrobiology of antivirulence drug resistance: a proof of concept. mBio. 2011;2(5):e00131-11. doi:10.1128/mBio.00131-11. PMID: 21990612.
8. Soukarieh F, Mashabi A, Richardson W, et al. Design and evaluation of new quinazolin-4(3H)-one derived PqsR antagonists as quorum sensing quenchers in Pseudomonas aeruginosa. ACS Infect Dis. 2021;7(9):2666–2685. doi:10.1021/acsinfecdis.1c00175.
9. Eberhardt J, Santos-Martins D, Tillack AF, Forli S. AutoDock Vina 1.2.0: new docking methods, expanded force field, and python bindings. J Chem Inf Model. 2021;61(8):3891–3898. doi:10.1021/acs.jcim.1c00203.
10. Baell JB, Holloway GA. New substructure filters for removal of pan assay interference compounds (PAINS) from screening libraries and for their exclusion in bioassays. J Med Chem. 2010;53(7):2719–2740. doi:10.1021/jm901137j. PMID: 20131845.
11. The Qur'an, Surah Al-Ma'idah 5:32. Principle framework: Al-Ghazali, *Al-Mustasfa* (the five objectives of the law, including preservation of life, *hifz al-nafs*); Al-Shatibi, *Al-Muwafaqat fi Usul al-Shari'a* (maqasid and *maslaha*), English translation by Imran Ahsan Khan Nyazee (Garnet, 2012).

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-159-2026-12-12-4jvi.json`; the failed standard pipeline run is preserved in `hidden_files/dock-HP-159-2026-12-12.json`; no additional data were generated. Target: *Pseudomonas aeruginosa* PqsR/MvfR, UniProt Q9I4X0 (PAO1), ChEMBL target CHEMBL2424500 (PA14, 303 activities; pipeline's CHEMBL2074 human maltase-glucoamylase resolution was wrong and its ligands were excluded). Structure: PDB 4JVI (2.9 Å); centre (−33.49, 56.87, 9.10), audited 0.00 Å from the centroid of chain-A co-crystallised ligand QZN (22 atoms). Compounds: query 3-amino-7-chloro-2-nonylquinazolin-4(3H)-one (PubChem CID 71627415); HHQ (CID 164974), PQS (CID 2763159), NHQ (CID 9856730); CHEMBL5613188, CHEMBL5613166, CHEMBL5614294, CHEMBL5613568, CHEMBL5614116 (ChEMBL IDs only). Docking protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand.
