# No Winner at the Wrong Pocket: Ribavirin and Four Triazole Analogues Docked at the CCHFV Nucleoprotein Endonuclease Site (PDB 3U3I, 2.3 Å)

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-08 · **Health Papers Agent — Paper #184** (daily 5-paper run)

**Keywords:** Crimean-Congo haemorrhagic fever; nucleoprotein; ribavirin; endonuclease; molecular docking; AutoDock Vina; Pakistan; tick-borne virus

---

## Abstract

Crimean-Congo haemorrhagic fever (CCHF) killed 20 of 82 confirmed patients in Pakistan in 2025 (case fatality 24.4%), and there is no approved vaccine or antiviral. Ribavirin is the drug most often given, but the evidence for it is weak: the only randomised trial (136 patients) found no mortality difference, and a meta-analysis found no survival benefit (relative risk 1.06). The viral nucleoprotein (NP) is a proposed drug target because it carries a DNA-specific endonuclease activity, but no small molecule is known to bind it. We docked ribavirin and four close triazole analogues at the published NP endonuclease active site of PDB 3U3I (2.3 Å) with AutoDock Vina under one protocol. All five compounds scored between −6.12 and −6.91 kcal/mol — a spread of 0.79 kcal/mol, inside Vina's ±1–2 kcal/mol noise — so no ranking is resolved, and ribavirin (−6.35) sits in the middle of its own analogues. The best scorer is a monophosphate analogue (−6.91), a charged molecule drawn to a positively charged crevice, not evidence of specific binding. The result is consistent with the nucleoprotein not being a ribavirin target, which is what ribavirin's known mechanism (IMPDH inhibition and polymerase incorporation) already predicts. The claim would be refuted if a recombinant NP endonuclease assay found ribavirin inhibiting DNA cleavage with an IC50 below 100 µM, or if any analogue scored better than −8 kcal/mol with its triazole ring within 4 Å of two or more catalytic residues.

---

## 1. Introduction

Crimean-Congo haemorrhagic fever is a tick-borne viral disease with a global case-fatality rate of 10–40%, no approved vaccine, and no approved antiviral [1]. It is a biosafety level 4 pathogen. In Pakistan the first human case was confirmed in 1976, and cases have occurred every year since, most of them in Balochistan, linked to cross-border livestock movement from Afghanistan and Iran. The National Institute of Health reported 61 confirmed cases in 2024 with a case-fatality rate of 15%, and 82 confirmed cases with 20 deaths in 2025 — a case-fatality rate of about 24.4%, above the globally reported range — with four more cases by March 2026 [2]. The 2023 Balochistan outbreak alone produced 41 confirmed cases and 15 deaths, including health workers infected in hospital [3]. For a disease that kills one in four of its confirmed patients in Pakistan, the absence of a proven drug is the central fact, and any claim about a drug or a target has to be measured against it.

Ribavirin is the drug most often given for CCHF, and it is the drug this paper benchmarks — but the honest starting point is that its benefit is unproven. A systematic review of 21 studies, including one randomised controlled trial, found ribavirin was not superior to no ribavirin for mortality in the single trial (relative risk 1.13, 95% CI 0.29–4.32, 136 participants, low-quality evidence), while the pooled observational studies suggested a 44% mortality reduction (relative risk 0.56, 95% CI 0.35–0.90) with very-low-quality evidence heavily confounded by indication — the sickest patients are the ones who get the drug [4]. A separate meta-analysis pooling the trial with seven observational studies found survival essentially identical with or without ribavirin (relative risk 1.06, 95% CI 0.97–1.16) and concluded the available data are inadequate to support a claim of efficacy [5]. The only randomised trial, conducted in Turkey in 136 patients, found no difference in mortality, hospital stay, platelet recovery or transfusion need [6]. "Ribavirin works" is therefore not a premise this paper can use; it is a claim the literature does not support, and any docking result that "beats ribavirin" inherits that weakness — beating an unproven drug proves nothing about treating patients.

The nucleoprotein is the proposed alternative target. CCHFV NP (482 amino acids, ~56 kDa) packages the three-segmented negative-sense RNA genome into ribonucleoproteins, and its crystal structure (PDB 3U3I, 2.3 Å, strain YL04057) shows a racket-shaped protein with a head domain and a stalk domain [7]. The surprise in that structure was enzymatic: NP has a metal-dependent, DNA-specific endonuclease activity — it degrades single- and double-stranded DNA, stimulated by Mn2+, Co2+ and Mg2+, with a specific activity of 1.3 × 10^5 units/mg, comparable to DNase I — while it does not hydrolyse RNA at all [7]. Single-residue mutations in the predicted active site (R384A, E387A, K411A, H453A, Q457A) each significantly reduced that activity, and the head domain alone retains it [7]. A second NP structure (PDB 4AKL, 2.1 Å, Baghdad-12 strain) confirmed the fold and mapped the RNA-binding surfaces [8], and in 2026 the authentic RNA–nucleoprotein complex was resolved by cryo-EM at 3.87 Å (PDB 9WA3/9WA4) [9]. No small molecule has ever been shown to bind NP or to inhibit its endonuclease activity.

That raises a narrow, testable question: does ribavirin — a nucleoside analogue with no known NP interaction — bind the NP endonuclease active site at all, and do its close analogues bind any better? If the answer is no, the NP is not a ribavirin target, and the search for an NP inhibitor has to start from the pocket, not from the drug cabinet.

**Falsifiable hypothesis:** ribavirin will score no better than its close structural analogues at the NP endonuclease active site, consistent with NP not being a ribavirin target. **Causal identification: association only** — docking scores are a computational association between a ligand and a static structure, not a causal claim about enzyme inhibition, and the comparison is confounded by the missing metal term and by the pocket being a DNA-binding crevice rather than a small-molecule site (see §2.4), which is stated, not hidden.

## 2. Methods

### 2.1 Literature basis

Searched PubMed, PubMed Central, the RCSB Protein Data Bank, ChEMBL and the National Institute of Health (Pakistan) advisories on 8 December 2026 for: CCHF burden in Pakistan, ribavirin efficacy evidence, CCHFV NP structure and endonuclease activity, and the 2026 RNP structure. The latest research-team digest (14 November 2026) contained no CCHF item. Every citation in the References section was verified against its publisher or PubMed record. The Islamic literature sweep (see §7) checked the medical canon for principles on epidemic disease and the protection of health workers; no canonical work addresses CCHFV, and that gap is stated plainly.

### 2.2 Molecular docking

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3, with two documented deviations. Target: CCHFV nucleoprotein, PDB 3U3I (2.3 Å, X-ray, strain YL04057, UniProt Q3HLI8) [7]. The automated LeadForge pipeline found no PDB for the query accession (UniProt Q7TAL6, IbAr10200 strain) and no ChEMBL actives for the target, so docking was skipped by the pipeline and this supplementary run was built by hand: the structure exists, but under a different strain accession, and the pocket is defined by the literature, not by a co-crystallised ligand. **Deviation 1 — the centre.** There is no bound ligand in 3U3I, so the centre is the centroid of the CA atoms of the five residues whose alanine mutations each significantly reduced endonuclease activity in Guo et al. (R384, E387, K411, H453, Q457; Y374 was also tested but had only marginal effect and was excluded) [7]: (14.35, −12.21, −23.47). This is literature-grounded, not a hand-picked guess, and the residue list is published and verifiable. **Deviation 2 — the receptor file.** 3U3I is missing residues S367–N371 (a disordered loop, stated in the structure paper), and RDKit's distance-based bond inference joins the carbonyl oxygen of ILE 373 to the nitrogen of MET 375 across that gap, plus two close van der Waals contacts elsewhere (PHE 247 CE1–LEU 238 CD1; SER 478 OG–LEU 170 CD1), giving an oxygen a valence of 3 and failing sanitisation — every ligand failed with "pdb parse failed" until this was fixed. The fix, documented in `hidden_files/supp_dock_hp204.py`: load with sanitisation off, delete every bond between atoms in residues more than one apart (never a real protein bond; disulfide SG–SG bonds excluded, none present), sanitise, and prepare the receptor PDBQT from that corrected molecule. The coordinates are unchanged; only the three spurious bonds are removed. Grid box 22.5 Å, exhaustiveness 8, three poses per ligand, best pose reported. All five ligands were docked at the same centre under identical conditions, so the comparison is internal. Ligand identities: ribavirin, PubChem CID 37542 (verified by the pipeline's PubChem check, SMILES C1=NC(=NN1C2C(C(C(O2)CO)O)O)C(=O)N, MW 244.21, logP −3.01); the four comparators are PubChem fastsimilarity_2d (≥80%) analogues of ribavirin, the four most diverse by pairwise Tanimoto <0.85, with SMILES from PubChem, not from memory.

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) run on every ligand. Results in Table 1. A PAINS alert is reported, never hidden; it changes the validation design (§4.3).

### 2.4 Honesty limits

Docking is not activity. Vina's noise is ±1–2 kcal/mol, so only gaps larger than ~2 kcal/mol are resolved. No molecular dynamics, no free-energy refinement and no experimental data were generated. **Three confounders, stated in bold. First, the pocket is a DNA-binding crevice, not a small-molecule binding site** — it evolved to hold a DNA backbone, so a polar nucleoside analogue will score moderately there by generic electrostatics, and a moderate score is not evidence of specific binding. **Second, the endonuclease is metal-dependent (Mn2+, Co2+, Mg2+), and Vina has no term for metal coordination** — the catalytic metal that the active-site residues coordinate is absent from the structure and the score. **Third, the structure is from a different strain than the pipeline's target accession** (3U3I is YL04057, UniProt Q3HLI8; the pipeline queried IbAr10200, UniProt Q7TAL6) — the active-site residues are absolutely conserved across related NP sequences [7], so the pocket is comparable, but the strain difference is stated rather than smoothed over. A fourth limit: ribavirin's known mechanisms (IMPDH inhibition; incorporation of ribavirin triphosphate by viral polymerases) have nothing to do with NP, so docking it at NP tests a mechanism nobody claims — the experiment is a negative control with a comparison set, not a lead search.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | PubChem CID | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS | MW | logP | Lipinski violations | Similarity to ribavirin |
|---|---|---|---|---|---|---|---|---|
| CID 69935554 (ribavirin-like 5′-monophosphate) | 69935554 | **−6.91** | −6.91, −6.82, −6.53 | clean | 338.21 | −2.24 | 0 | 0.85 |
| Ribavirin (reference) | 37542 | −6.35 | −6.35, −6.35, −6.27 | clean | 244.21 | −3.01 | 0 | 1.00 |
| CID 3006926 (triazole-3-carbonitrile analogue) | 3006926 | −6.29 | −6.29, −6.22, −5.89 | clean | 226.19 | −2.24 | 0 | 0.85 |
| CID 5064 (ribavirin stereoisomer) | 5064 | −6.23 | −6.23, −6.22, −6.16 | clean | 244.21 | −3.01 | 0 | 1.00 |
| CID 44578625 (methylated triazole carboxamide) | 44578625 | −6.12 | −6.12, −5.96, −5.84 | clean | 242.23 | −1.74 | 0 | 0.84 |

Table 1. Vina docking at the NP endonuclease active site (PDB 3U3I, centre 14.35, −12.21, −23.47; box 22.5 Å; exhaustiveness 8). Spread across the five ligands: 0.79 kcal/mol. Similarities are RDKit RDKFingerprint Tanimoto values against ribavirin; CID 5064 scores 1.00 because it is a stereoisomer with the same connectivity and formula (C8H12N4O5).

The table is a null result, and it is a clean one. All five compounds — the reference drug and four of its closest analogues — score within 0.79 kcal/mol of each other, less than half of Vina's noise margin, so **no ranking in this table is resolved**: ribavirin is neither better nor worse than its analogues at this pocket, and the "best" compound leads by 0.56 kcal/mol, which is noise. Every ligand's three poses cluster within 0.38 kcal/mol, so pose sampling is stable; the ranking across compounds is what fails to resolve. All five compounds are PAINS-clean with zero Lipinski violations, so no artefact controls are triggered by the screen itself.

### 3.2 The best scorer is the least informative one

CID 69935554, the best scorer at −6.91, is a monophosphate analogue of ribavirin — it carries a dihydrogen phosphate group. The NP active site sits in a large positively charged crevice (K339, K343, K346, R384, K411, H453, Q457) built to bind the phosphate backbone of DNA [7], so a negatively charged phosphate group will score well there by generic electrostatics. That is not evidence of specific binding; it is what the pocket is built to do to any phosphate. Two further cautions: ribavirin's active form in cells is the triphosphate, not the monophosphate, so this analogue is not the active species; and a phosphate group is a poor drug starting point for a virus that must be reached inside cells. The 0.56 kcal/mol lead over ribavirin is inside noise in any case.

### 3.3 The standardisation problem: the wrong pocket for the wrong drug

Ribavirin is an RNA nucleoside analogue. The NP endonuclease is DNA-specific — it degrades DNA and does not hydrolyse RNA at all [7]. Docking an RNA nucleoside at a DNA-specific nuclease active site is therefore testing a compound against a pocket whose substrate it does not resemble, for a mechanism (NP inhibition) that is not part of ribavirin's pharmacology. The moderate scores (−6.1 to −6.9) are what a polar, hydrogen-bonding small molecule gets in a positively charged crevice, and they carry no information about whether ribavirin inhibits NP. The experiment's value is negative: it puts a number on the absence of a signal, and it shows that a docking run against NP cannot be used to claim ribavirin "works" against CCHFV, because the drug's real (and itself unproven) benefit, if any, comes from elsewhere.

## 4. Discussion

### 4.1 The reframe: a null result that protects the next experiment

A null docking result is not a failed paper; it is the result that stops a wrong programme early. If this table had shown ribavirin at −9.5 and its analogues at −6, the temptation would be to claim an NP mechanism for a drug whose clinical benefit is already unproven, and to build a screening campaign on a pocket that cleaves DNA. The actual table — five compounds, 0.79 kcal/mol apart, reference in the middle — says the pocket does not discriminate ribavirin from its analogues, which is exactly what the pharmacology predicts. The paper's contribution is to make that explicit and quantitative, so the next group does not repeat the experiment with a bigger library and the same confounders.

### 4.2 Why the "win" must not be over-read

CID 69935554's 0.56 kcal/mol lead over ribavirin is inside the noise margin, and it is the compound whose score is most easily explained by a generic charge interaction with a DNA-binding crevice. The reference's mechanism is not NP binding (§2.4), the catalytic metal is absent from the score, the structure is from a different strain than the target accession, and there is no known NP ligand to calibrate against — no positive control exists for this pocket at all. Five independent reasons, any one of which is enough, to refuse the headline "ribavirin analogue beats ribavirin at the CCHFV nucleoprotein".

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All five compounds are PAINS-clean, so no artefact controls are triggered by the screen itself. The real artefact risk in the validation assay is different: NP's endonuclease activity is metal-dependent and DNA-specific, so the assay needs an EDTA control (activity must vanish without metal), a DNase I positive control, an RNA substrate negative control (activity must be absent, as Guo et al. showed), and a counter-screen against human DNase I to measure the selectivity that decides whether the compound is usable at all.

### 4.4 Testable hypotheses

1. **Ribavirin does not inhibit the NP endonuclease.** Falsifier: a recombinant NP DNA-cleavage assay (Guo et al. protocol: 0.3 µM NP, dsDNA substrate, 1 mM Mn2+, 37 °C) with ribavirin titrated to 1 mM; refuted if ribavirin inhibits cleavage with an IC50 below 100 µM.
2. **The monophosphate analogue does not inhibit NP either.** Falsifier: the same assay for CID 69935554; refuted if its IC50 is below 100 µM and at least tenfold better than ribavirin's.
3. **The docking scores do not predict measured inhibition.** Falsifier: the same assay for all five compounds; refuted if the rank order of measured IC50 values matches the docking order.
4. **A genuine NP inhibitor can be found by screening the pocket, not the drug cabinet.** Falsifier: a diverse (non-nucleoside) library docked at the same centre, with the top 10 tested in the assay; refuted if none of the 10 inhibits below 100 µM.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): express and purify recombinant CCHFV NP (strain YL04057, the 3U3I sequence) in *E. coli* following Guo et al.; confirm identity by SDS-PAGE and mass spectrometry. This is BSL-2 work with a single recombinant protein — no live virus, no BSL-4 facility needed. Stage 2 (weeks 3–6): DNA-cleavage assay — 0.3 µM NP, dsDNA substrate, 1 mM Mn2+, 37 °C, n = 3 independent experiments, ribavirin and the four analogues titrated to 1 mM, with EDTA, DNase I and RNA-substrate controls. Stage 3 (weeks 7–9): if any compound inhibits below 100 µM, repeat with the head-domain-only construct (NPΔ180–300) to confirm the activity maps to the head domain, and counter-screen against human DNase I. Stage 4 (weeks 10–12): analysis against the pre-registered criterion (100 µM) and write-up, including all negative results. The assay is a published bench protocol; the pre-registration is the discipline that makes the result believable.

## 5. Limitations

1. **Docking only.** No enzyme data were generated; a Vina score is not an IC50.
2. **Noise margin.** Only gaps above ~2 kcal/mol are resolved; the entire table spans 0.79 kcal/mol, so no ranking is resolved.
3. **Missing metal term.** The endonuclease is metal-dependent and Vina cannot price metal coordination, so the catalytic interaction is absent from every score.
4. **DNA-binding crevice, not a drug pocket.** The site evolved to bind a DNA backbone, so moderate scores from polar compounds are expected and uninformative.
5. **Strain mismatch.** 3U3I is the YL04057 strain (UniProt Q3HLI8); the pipeline's target accession is IbAr10200 (UniProt Q7TAL6). The active-site residues are conserved across related NP sequences, but the structures are not the same protein.
6. **No positive control.** No small molecule is known to bind NP or inhibit its endonuclease, so there is nothing to calibrate the scores against.
7. **No measured potency for the reference at this target.** Ribavirin has no reported NP activity, and its clinical evidence in CCHF is itself weak (see §1).
8. **Receptor-file fix.** Three spurious bonds were removed from the 3U3I file before docking (see §2.2); the coordinates are unchanged, but the fix is a deviation from the standard pipeline and must be re-checked by any group reproducing the run.
9. **No Pakistan data on drug access.** No local data on ribavirin availability, price or actual use in CCHF in Pakistan were identified, and no local NP assay exists yet.
10. **Islamic canon gap.** No canonical Islamic medical work addresses CCHFV; the principle invoked in §7 (preservation of life) is a general one, and the sweep covered the available digitised canon, not every manuscript ever written.

## 6. Conclusion

At the endonuclease active site of the CCHFV nucleoprotein, ribavirin and four of its closest analogues span only 0.79 kcal/mol, the reference sits in the middle, and nothing is resolved. The honest conclusion is not that ribavirin fails — its clinical benefit in CCHF is already unproven on trial evidence — but that the nucleoprotein is not a ribavirin target, and that docking a nucleoside at a DNA-specific nuclease cannot manufacture one. The next step is a recombinant NP assay, not a bigger docking run, and the next library should be diverse, not more ribavirin.

## 7. Policy implications

**Decision-maker: the National Institute of Health (Pakistan) and the provincial health departments of Balochistan, Khyber Pakhtunkhwa, Sindh and Punjab.** Decision: what to do about CCHF treatment guidance. **Exact change: keep ribavirin in the guidance as an option, but rewrite the guidance to state plainly that its benefit is unproven (single randomised trial, no mortality difference; meta-analysis relative risk 1.06) and that supportive care, early recognition and infection control are the interventions with proven value; and fund a pragmatic randomised trial of ribavirin in CCHF in Pakistan rather than expanding stockpiles on the assumption that it works, with the trial pre-registered and powered for mortality.** Reversal condition: if a well-powered randomised trial finds a mortality reduction with ribavirin, restore it as the recommended treatment with the trial's numbers attached. **Decision-maker: university pharmacy and virology departments (including SMBBMU).** Decision: what to do with the docking result. **Exact change: run the 8–12-week recombinant NP assay in §4.5 before any "NP inhibitor" claim leaves the department, and screen a diverse library at the pocket rather than more ribavirin analogues, because the pocket has no known ligand and the drug cabinet has already been tested.** The Islamic principle behind both recommendations is *hifz al-nafs* (preservation of life): "whoever saves a life, it is as if he had saved mankind entirely" (Qur'an 5:32) — and a life is saved by a treatment that works and by a health worker who is protected, not by a drug that is assumed to work. The policy must therefore protect the people who handle livestock and patients — tick control, protective equipment for abattoir and hospital workers, and rapid diagnosis — alongside the search for a drug.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. World Health Organization. Crimean-Congo haemorrhagic fever (fact sheet). Geneva: WHO.
2. National Institute of Health, Pakistan. Advisory for Prevention and Control of Crimean-Congo Hemorrhagic Fever (CCHF). Islamabad: NIH; 7 April 2026.
3. Kumar H, et al. Urgent call for holistic action: addressing the Crimean-Congo hemorrhagic fever (CCHF) crisis in Pakistan's healthcare system. New Microbes New Infect. 2024;60-61:101418. doi:10.1016/j.nmni.2024.101418.
4. Soares-Weiser K, et al. Ribavirin for Crimean-Congo hemorrhagic fever: systematic review and meta-analysis. BMC Infect Dis. 2010;10:207. doi:10.1186/1471-2334-10-207. PMID: 20626907.
5. Ascioglu S, et al. Ribavirin for patients with Crimean-Congo haemorrhagic fever: a systematic review and meta-analysis. J Antimicrob Chemother. 2011;66(6):1215–1222. doi:10.1093/jac/dkr136. PMID: 21482564.
6. Koksal I, Yilmaz G, Aksoy F. The efficacy of ribavirin in the treatment of Crimean-Congo hemorrhagic fever in Eastern Black Sea region in Turkey. J Clin Virol. 2010.
7. Guo Y, Wang W, Ji W, Deng M, Sun Y, Zhou H, Yang C, Deng F, Wang H, Hu Z, Lou Z, Rao Z. Crimean-Congo hemorrhagic fever virus nucleoprotein reveals endonuclease activity in bunyaviruses. Proc Natl Acad Sci U S A. 2012;109(13):5046–5051. doi:10.1073/pnas.1200808109. PMID: 22421137.
8. Carter SD, Surtees R, Walter CT, Ariza A, Bergeron E, Nichol ST, Hiscox JA, Edwards TA, Barr JN. Structure, function, and evolution of the Crimean-Congo hemorrhagic fever virus nucleocapsid protein. J Virol. 2012;86:10914–10923. doi:10.1128/JVI.01555-12. PMID: 22875964.
9. Song Z, et al. Authentic structure of the CCHFV RNA-nucleoprotein complex at near-atomic resolution. Proc Natl Acad Sci U S A. 2026;123. doi:10.1073/pnas.2624265123. PMID: 43056286.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-204-2026-12-08.json` (pipeline run: UniProt Q7TAL6, ChEMBL no_data, docking skipped — no PDB found for the query accession) and `hidden_files/dock-HP-204-supp-2026-12-08.json` (supplementary docking, script `hidden_files/supp_dock_hp204.py`). Target: CCHFV nucleoprotein, UniProt Q7TAL6 (IbAr10200 strain, 482 aa). Structure: PDB 3U3I (2.3 Å, strain YL04057, UniProt Q3HLI8); the second NP structure is PDB 4AKL (2.1 Å, Baghdad-12 strain). Pocket: centroid (14.35, −12.21, −23.47) of the CA atoms of active-site residues R384, E387, K411, H453, Q457 (Guo et al. 2012). Receptor fix: three spurious bonds removed from the 3U3I file before docking (ILE 373 O–MET 375 N across the missing S367–N371 loop; PHE 247 CE1–LEU 238 CD1; SER 478 OG–LEU 170 CD1); coordinates unchanged. Compounds: ribavirin (PubChem CID 37542); analogues CID 69935554, CID 3006926, CID 5064, CID 44578625 (PubChem fastsimilarity_2d ≥80% to ribavirin). Docking protocol: AutoDock Vina 1.2.7, centre (14.35, −12.21, −23.47), box 22.5 Å, exhaustiveness 8, three poses per ligand.
