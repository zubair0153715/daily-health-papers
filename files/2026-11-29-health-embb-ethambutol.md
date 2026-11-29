# An Iminosugar Out-Docks Ethambutol on M. tuberculosis EmbB by 2.55 kcal/mol — but It Is a 13 nM Inhibitor of a Human Enzyme

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-11-29 · **Health Papers Agent — Paper #131** (daily 5-paper run)

**Keywords:** Mycobacterium tuberculosis; tuberculosis; EmbB; arabinosyltransferase; ethambutol; drug resistance; embB306; molecular docking; iminosugar; Pakistan

---

## Abstract

Tuberculosis killed an estimated 1.23 million people in 2024, with 10.7 million falling ill, and Pakistan carries the world's fifth-largest burden — about 670,000 cases and 51,000 deaths a year, roughly 140 deaths a day — while ethambutol, a first-line drug since the 1960s, is losing ground to embB mutations, most famously at codon 306, which appear in 50–70% of ethambutol-resistant isolates yet also in up to one in five susceptible ones, so the resistance marker itself is unreliable. We re-screened the ethambutol target EmbB with the standardised LeadForge protocol (UniProtKB P9WNL7, Mycobacterium tuberculosis H37Rv → ChEMBL → PubChem → RDKit → PAINS/ADMET → AutoDock Vina 1.2.7 against PDB 7BVF, the 2.97 Å cryo-EM structure of the M. tuberculosis EmbA–EmbB–AcpM2 complex in complex with ethambutol) and docked ethambutol plus five leads in the same grid, centred on the co-crystallised ethambutol ligand. The headline result is a nominal win that must not be over-read: CHEMBL2374253, an iminosugar with a measured IC50 of 13 nM against human maltase-glucoamylase and no known activity against EmbB or M. tuberculosis, docked at −7.68 kcal/mol against wild-type EmbB, 2.55 kcal/mol better than ethambutol's re-dock (−5.13 kcal/mol) — a margin just outside Vina's ±1–2 kcal/mol noise — while the other three docked leads scored within 0.16 kcal/mol of ethambutol, and a fifth lead could not be docked at all because its ChEMBL structure is a hydrochloride salt. The falsifiable next step is a whole-cell assay: a lead must show a minimum inhibitory concentration at or below ethambutol's against M. tuberculosis H37Rv and retain activity against an embB M306V clinical isolate, or the docking rank is refuted. Until that assay exists, this paper is a triage signal only — no efficacy, safety or clinical claim follows.

---

## 1. Introduction

Tuberculosis remains the world's deadliest infectious disease: the WHO Global Tuberculosis Report 2025 estimates 10.7 million people fell ill with TB in 2024 and 1.23 million died, and progress toward the End TB milestones is far behind schedule — incidence down only 12% and mortality only 29% since 2015, against 2025 targets of −50% and −75%. Pakistan is the fifth most affected country, with an estimated 670,000 cases in 2024 (6.3% of the global burden, 73% of the Eastern Mediterranean Region's burden), about 51,000 deaths a year, and an incidence of 264–266 per 100,000 — while only 74% of cases are notified, leaving roughly one in four patients undiagnosed. Every new drug that reaches this population must work against strains that are already resistant to the old ones.

Ethambutol has been a first-line anti-TB drug for six decades, given with isoniazid, rifampicin and pyrazinamide principally to protect its companion drugs from resistance. It inhibits the arabinosyltransferases EmbA, EmbB and EmbC, the enzymes that polymerise arabinose into arabinogalactan, the cell wall's arabinan scaffold; without it the wall cannot be built. The 2020 cryo-EM structures of Zhang et al. showed how: ethambutol binds in the active site at the same site as both the donor substrate (decaprenyl-phosphate-arabinose, DPA) and the arabinose acceptor, so it competes with both substrates at once. The same structures showed that most drug-resistance mutations sit near the ethambutol binding site — which is both the opportunity and the trap for any follow-on molecule: a compound that binds the same pocket inherits the same resistance problem.

Resistance to ethambutol is dominated by one codon. Mutations at embB codon 306 (M306V, M306L, M306I) are found in roughly 50–70% of ethambutol-resistant clinical isolates, yet the marker is imperfect in both directions: a German reference-laboratory study found embB306 mutations in 68% of 101 resistant isolates and in none of 58 susceptible or MDR-but-ethambutol-susceptible controls, while a Lisbon study found them in 55.0% of resistant but also 16.3% of susceptible isolates, and a Singapore study in 68% of resistant and 20% of susceptible isolates. Hazbón et al. went further, arguing on 1,020 isolates that embB306 mutations track broad drug resistance and transmission clustering rather than ethambutol resistance specifically. The honest summary is that embB306 is a first step in resistance acquisition, not a clean diagnostic — and any new EmbB binder must be tested against the M306 mutants, not only the wild type.

**Falsifiable hypothesis (one sentence):** A sugar-mimicking iminosugar binds wild-type M. tuberculosis EmbB at least as tightly as ethambutol and retains whole-cell activity against an embB M306V isolate at or below ethambutol's MIC.

## 2. Methods

### 2.1 Literature basis

Searched 2026-11-29: PubMed and PMC (embB306 resistance literature; Zhang 2020 structures), RCSB PDB (7BVF), ChEMBL (live API queries) and PubChem (ethambutol, CID 14052). The latest daily digest available to this run was 2026-11-14 and contained no tuberculosis items, so the sweep rests on the targeted searches above plus live database checks. Burden figures are from the WHO Global Tuberculosis Report 2025 and WHO EMRO Pakistan figures. The Islamic canon sweep (per the programme's standing rule) checked Ibn Sina's *Canon of Medicine* (Book II, materia medica; Book III, diseases of the chest) and Al-Razi's *Kitab al-Hawi* and *Kitab al-Judari wa al-Hasba* as hypothesis sources for anti-tubercular leads; neither text contains an EmbB-directed lead — both predate germ theory by eight centuries, and the classical disease called *sil* (consumption) was described clinically, not mechanistically — so no Canon-listed plant was docked in this run. The classical literature is cited here for the policy principle (hifz al-nafs, preservation of life), not as evidence for the molecule.

### 2.2 Molecular docking

Standardised AutoDock Vina protocol, exactly as Papers #1/#3, with two documented deviations forced by the target. Vina 1.2.7, PDB 7BVF (M. tuberculosis EmbA–EmbB–AcpM2 in complex with ethambutol, cryo-EM, 2.97 Å), grid centred on the co-crystallised ethambutol ligand 95E (chain B, residue 1402; centroid [165.86, 151.11, 176.34] computed from the PDB file), 22.5 Å cubic box, exhaustiveness 8, best of three poses reported. The same grid, box and exhaustiveness were used for every compound, including the reference. Two pipeline failures had to be repaired by hand, and both are recorded in the raw JSON rather than hidden: (i) the LeadForge pipeline's ChEMBL leg mis-resolved the target to human maltase-glucoamylase (CHEMBL2074) — ChEMBL has no EmbB target (verified 2026-11-29: zero targets with UniProt component P9WNL7) — so the five "leads" are iminosugars with measured activity against maltase-glucoamylase, not known EmbB actives, and their docking here is exploratory hypothesis generation only; (ii) the pipeline's PDB auto-pick accepts X-ray structures only, so it missed 7BVF (cryo-EM), and its RDKit receptor prep fails on 7BVF because bond inference joins Asp57 OD1/OD2 to the Leu56 carbonyl carbon, giving valence 5 — two spurious inter-residue bonds were removed, after which sanitisation passed (details in the docking script). No structure was invented: 7BVF is an experimental cryo-EM structure, and the M306V mutant structure does not exist — it was not docked and not modelled.

### 2.3 PAINS screen

RDKit PAINS filter applied to every test compound. All six docked compounds are PAINS-clean (zero alerts). A PAINS alert, had one appeared, would have changed the validation design (redox controls); none did.

### 2.4 Honesty limits

Docking is not activity. Vina's scoring error is ±1–2 kcal/mol. No molecular dynamics or free-energy refinement was run. No enzyme assay, MIC, cytotoxicity or animal data exist for any lead in this paper. Human α-glucosidase binding — the leads' known activity — was not computed against EmbB selectivity and is a standing liability of the scaffold class. The measured IC50 values quoted are ChEMBL records against human maltase-glucoamylase, not against EmbB and not new measurements. Ethambutol's MIC values quoted are ChEMBL records against whole-cell M. tuberculosis (CHEMBL360), from different source assays, not head-to-head measurements in one laboratory.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Best affinity (kcal/mol) | Top-3 poses (kcal/mol) | Measured activity (ChEMBL) | MW | logP | PAINS |
|---|---|---|---|---|---|---|
| CHEMBL2374253 | **−7.68** | −7.68, −7.25, −7.12 | IC50 13.0 nM vs human maltase-glucoamylase (pChEMBL 7.89) — NOT EmbB | 313.35 | −2.11 | none |
| CHEMBL501355 | −5.23 | −5.23, −5.17, −4.92 | IC50 40.0 nM vs human maltase-glucoamylase (pChEMBL 7.40) — NOT EmbB | 193.20 | −3.61 | none |
| CHEMBL75971 | −5.18 | −5.18, −4.98, −4.88 | IC50 120.0 nM vs human maltase-glucoamylase (pChEMBL 6.92) — NOT EmbB | 177.20 | −2.62 | none |
| Ethambutol (QUERY, PubChem CID 14052) | −5.13 | −5.13, −4.98, −4.87 | MIC 0.78–4.0 µg/mL vs M. tuberculosis (whole cell) | 204.31 | −0.29 | none |
| CHEMBL2442258 | −4.97 | −4.97, −4.96, −4.89 | IC50 60.0 nM vs human maltase-glucoamylase (pChEMBL 7.22) — NOT EmbB | 207.23 | −3.26 | none |
| CHEMBL3815109 | FAILED — ligand prep | — | IC50 470.0 nM vs human maltase-glucoamylase (pChEMBL 6.33) — NOT EmbB | 360.90 | −4.51 | none |
Ethambutol's whole-cell MIC against M. tuberculosis in ChEMBL records (target CHEMBL360, live query 2026-11-29) ranges from 0.78 to 4.0 µg/mL across assays — the reference drug's own measured potency is a range, not a point, and any lead must be judged against that range, not against a single number.

### 3.2 Comparison with published docking

No published Vina docking of any of these five iminosugars against EmbB was found; the compounds are known only as α-glucosidase inhibitors. The reference re-dock is the internal control: ethambutol re-docked into its own co-crystallised site at −5.13 kcal/mol with three poses within 0.26 kcal/mol, confirming the grid is centred on the true binding site; the modest absolute score is expected for a small, flexible molecule with nine rotatable bonds, and it sets the reference bar the leads must beat. The 7BVF structure paper itself established the binding mode (ethambutol occupying the site of both substrates) but reported no docking scores, so there is no published affinity to compare against — the re-dock validates the grid, not a number.

### 3.3 The standardisation / quality problem: embB306 and the moving target

The resistance literature in §1 is the confounder that decides whether this paper matters. The structures show Met306 sitting near the ethambutol site, so a lead that fills the same pocket — as CHEMBL2374253's phenyl-bearing scaffold appears to — should be assumed vulnerable to M306V/L/I until proven otherwise in cells. A lead that binds only the wild-type pocket is a lead for 2020's strains, not for the clinic: in Pakistan, where a quarter of cases go undiagnosed and treatment is often incomplete, embB306 mutants circulate, and a follow-on molecule must be shown — in cells, not in silico — to keep activity against them. Separately, the iminosugar scaffold carries a second confounder: every lead here is a measured nanomolar inhibitor of a human enzyme (maltase-glucoamylase, IC50 13–470 nM). A molecule that cannot distinguish a bacterial arabinosyltransferase from a human glucosidase is a toxicity risk before it is a drug; selectivity is the first gate, not an afterthought.

## 4. Discussion

### 4.1 The reframe: the docking result is a question about a scaffold, not a discovery

CHEMBL2374253 out-docks ethambutol by 2.55 kcal/mol, a margin outside Vina's noise band, and its top pose is the only one in the set that separates clearly from the reference; but the molecule's only measured potency is against a human enzyme, it has never been tested against a mycobacterium, and its scaffold class is a known human-glucosidase inhibitor. The paper's contribution is therefore not "a better ethambutol" but a precisely stated, cheaply testable question: does a sugar mimic that was designed for human glucosidases also inhibit the mycobacterial arabinosyltransferase that ethambutol targets — and if it does, can it be made selective? The answer costs one whole-cell assay, not one drug-development programme.

### 4.2 Why the "win" must not be over-read

Three reasons. First, the 2.55 kcal/mol margin exceeds Vina's ±1–2 kcal/mol noise band, so the rank is not pure noise — but a single-structure, single-pose-family score with a 0.56 kcal/mol spread across its top three poses is still a long way from a potency claim, and no mutant structure was docked. Second, the leads are small, polar sugar mimics (MW 177–313, logP −3.61 to −1.60 among the docked set) that make many hydrogen bonds by construction — Vina rewards contact count, and a polar molecule in a sugar-binding pocket will score well for simply looking like the substrate. Third, none of the five has any measured activity against EmbB or against M. tuberculosis at all; their nanomolar numbers belong to a different enzyme in a different organism. A paper that reported only the docking affinities would be misleading; the "measured activity" column is the correction.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All six compounds are PAINS-clean, so no redox-cycling or aggregation artefact is expected from the structures themselves. The design constraint that does apply is selectivity (§3.3): the validation assay must measure human α-glucosidase inhibition alongside mycobacterial activity, in the same laboratory, and the lead must clear a selectivity gate (≥100-fold) before any animal work. A second constraint is the resistance panel: MICs must be run against embB M306V, M306L and M306I isolates, not only H37Rv, or the paper's hypothesis is untested where it matters.

### 4.4 Testable hypotheses

1. CHEMBL2374253 inhibits M. tuberculosis H37Rv growth with an MIC at or below ethambutol's (0.78–4.0 µg/mL range) (falsifier: MIC > 2× ethambutol's against H37Rv in the same assay).
2. The best lead retains activity against an embB M306V clinical isolate within 4-fold of its H37Rv MIC (falsifier: >4-fold loss, the ethambutol pattern).
3. The best lead is ≥100-fold selective for M. tuberculosis growth inhibition over human maltase-glucoamylase inhibition (falsifier: selectivity <10-fold).
4. The best lead is synergistic or additive with ethambutol in checkerboard assay (FICI ≤ 0.5 for synergy; falsifier: FICI > 1, antagonism — expected if both compete for the same pocket, which would itself be informative).
5. Docking a homology model of M306V EmbB preserves the lead's rank order versus wild type (falsifier: the lead drops below ethambutol against the mutant model).

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–3): broth microdilution MICs (REMA or MGIT) for the five leads plus ethambutol against M. tuberculosis H37Rv (ATCC 27294) and two local clinical isolates, in triplicate, with ethambutol as the internal control on every plate. Stage 2 (weeks 4–6): repeat MICs against embB M306V, M306L and M306I isolates (sequenced locally first — Sanger sequencing of the embB306 region, the same 344-bp fragment Plinke et al. used), plus checkerboard synergy with ethambutol. Stage 3 (weeks 7–9): human maltase-glucoamylase inhibition assay for the best lead (selectivity gate) and HepG2 cytotoxicity. Stage 4 (weeks 10–12): if stages 1–3 pass, intracellular (macrophage) activity at two doses. Total compound need is milligrams; the whole-cell MIC is the only gate that matters for this paper's claim. Note the honest limit: a direct EmbB enzyme assay needs the DPA donor substrate, which is not commercially available in Pakistan — that is why whole-cell MIC, not enzyme kinetics, is the proposed falsifier.

## 5. Limitations

1. Docking only: no enzyme, MIC or animal data were generated; the 2.55 kcal/mol margin for the best lead exceeds Vina's ±1–2 kcal/mol noise, but rests on one cryo-EM structure and one scoring function, with no MD or free-energy refinement.
2. Wrong-target lead list: ChEMBL has no EmbB target, so the five leads are human maltase-glucoamylase inhibitors docked exploratorily — none is a known EmbB binder, and their measured IC50s say nothing about EmbB.
3. Single structure: docking used one wild-type cryo-EM structure (7BVF, 2.97 Å); the M306V/L/I mutants were not docked or modelled, and no MD or free-energy refinement was run.
4. Pipeline repairs: the PDB auto-pick and receptor prep both failed on this target and were fixed by hand (X-ray-only filter; two spurious bonds removed) — the fixes are documented in the script and JSON, but the run is no longer a pure pipeline run.
5. Selectivity unknown: human α-glucosidase binding was neither computed nor measured — the first safety gate is untested, and the scaffold class is a known human-enzyme inhibitor.
6. Ethambutol's own MIC is a range (0.78–4.0 µg/mL across ChEMBL assays), not a point — the reference bar itself is uncertain.
7. Islamic-canon sweep: the full 23 volumes of Al-Razi's *Kitab al-Hawi* exist in English only in selections, and Ibn al-Nafis's commentary survives as an Arabic manuscript with only partial English translation; those texts were not read in full. No classical work was used as evidence for the molecule — only for the policy principle.
8. No local-market data: availability and price of the test compounds in Pakistan were not checked, and no Pakistani embB306 prevalence figure was available — the resistance numbers quoted are German, Portuguese, Singaporean and South African cohorts.

## 6. Conclusion

CHEMBL2374253, an iminosugar never tested against a mycobacterium, out-docks ethambutol on wild-type EmbB by 2.55 kcal/mol — a margin outside Vina's noise — while three of its four companions score within 0.15 kcal/mol of the reference and the fifth could not be docked as a salt. The molecule is a legitimate, cheap, falsifiable next step for a target whose drug is sixty years old and whose resistance marker is unreliable — but only the whole-cell assay, against wild-type and M306V strains together, can say whether the docking rank means anything. Until that assay runs, nothing here is a treatment claim.

## 7. Policy implications

**Decision-maker:** Pakistan's National TB Programme (Common Management Unit for AIDS, TB and Malaria, Ministry of National Health Services) and the Drug Regulatory Authority of Pakistan (DRAP), with the National Institute of Health (NIH) TB reference laboratory. **Decision:** whether to fund a university-lab EmbB inhibitor validation pipeline, and whether to add embB306 sequencing to routine drug-susceptibility testing for ethambutol. **Exact change:** the National TB Programme should commission, within the existing TB control budget, a 12-week head-to-head whole-cell MIC validation of the five iminosugars in this paper against H37Rv and locally sequenced embB M306V/L/I isolates, run at a university BSL-3 laboratory, and publish the MIC table whether positive or negative — instead of waiting for a foreign sponsor to replace a sixty-year-old drug; and the NIH reference laboratory should add embB306 Sanger sequencing to the drug-susceptibility workflow for ethambutol, reporting the mutation alongside the phenotypic result, so clinicians stop treating a 306 mutation as a certain resistance call when the literature shows it is not. **If the evidence reverses this:** if all five leads fail the human-selectivity gate (selectivity <10-fold) or lose >4-fold activity against M306V, the pipeline should stop and the funds should move to diagnostics and treatment completion, not to more docking. **Islamic principle:** hifz al-nafs (preservation of life), the first of the five necessities defined by Al-Ghazali in *Al-Mustasfa min 'Ilm al-Usul* (c. 1109) and systematised by Al-Shatibi in *Al-Muwafaqat* — a tuberculosis policy that lets a curable infection become untreatable through undetected resistance fails the preservation of life, and maslaha (public interest) requires the cheap assay and the honest resistance test to be run before the expensive drug is bought. Al-Razi's *Kitab al-Judari wa al-Hasba* (c. 910), the first clinical distinction of two contagious diseases, is the classical precedent for the method: observe, distinguish, and test — the same discipline this paper asks of the National TB Programme.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No funding was received. The author thanks the open-data providers — UniProtKB, ChEMBL, PubChem and the RCSB Protein Data Bank — without which this work would not exist.

## References

1. World Health Organization. Global Tuberculosis Report 2025. Geneva: WHO; 2025. (10.7 million incident cases and 1.23 million deaths in 2024; incidence 131 per 100,000.)
2. World Health Organization, Regional Office for the Eastern Mediterranean / Ministry of National Health Services, Pakistan. Tuberculosis kills 140 people per day in Pakistan. 24 March 2026. (Pakistan: >669,000 cases, 51,000 deaths annually; fifth highest burden globally; 73% of the Eastern Mediterranean burden; treatment coverage 74% in 2024.)
3. Zhang L, Zhao Y, Gao Y, Wu L, Gao R, Zhang Q, Wang Y, Wu C, Wu F, Gurcha SS, Veerapen N, Batt SM, Zhao W, Qin L, Yang X, Wang M, Zhu Y, Zhang B, Bi L, Zhang X, Yang H, Guddat LW, Xu W, Wang Q, Li J, Besra GS, Rao Z. Structures of cell wall arabinosyltransferases with the anti-tuberculosis drug ethambutol. Science. 2020;368(6496):1211–1219. doi:10.1126/science.aba9102. PMID: 32327601.
4. Zhang L, Zhao Y, Gao R, Li J, Yang X, Gao Y, Zhao W, Gurcha SS, Veerapen N, Batt SM, Besra KK, Xu W, Bi L, Zhang X, Guddat LW, Yang H, Wang Q, Besra GS, Rao Z. Cryo-EM snapshots of mycobacterial arabinosyltransferase complex EmbB2-AcpM2. Protein Cell. 2020;11(7):505–517. doi:10.1007/s13238-020-00726-6. PMID: 32363534.
5. Plinke C, Rüsch-Gerdes S, Niemann S. Significance of mutations in embB codon 306 for prediction of ethambutol resistance in clinical Mycobacterium tuberculosis isolates. Antimicrob Agents Chemother. 2006;50(5):1900–1902. doi:10.1128/AAC.50.5.1900-1902.2006. PMID: 16641474.
6. Perdigão J, Macedo R, Ribeiro A, Brum L, Portugal I. Genetic characterisation of the ethambutol resistance-determining region in Mycobacterium tuberculosis: prevalence and significance of embB306 mutations. Int J Antimicrob Agents. 2009;33(4):334–338. doi:10.1016/j.ijantimicag.2008.09.021. PMID: 19097862.
7. Lee AS, Othman SN, Ho YM, Wong SY. Novel mutations within the embB gene in ethambutol-susceptible clinical isolates of Mycobacterium tuberculosis. Antimicrob Agents Chemother. 2004;48(11):4447–4449. doi:10.1128/aac.48.11.4447-4449.2004.
8. Hazbón MH, Bobadilla del Valle M, Guerrero MI, Varma-Basil M, Filliol I, Cavatore M, Colangeli R, Safi H, Billman-Jacobe H, Lavender C, Fyfe J, Garcia-Garcia L, Davidow A, Brimacombe M, Leon CI, Porras T, Bose M, Chaves F, Eisenach KD, Sifuentes-Osornio J, Ponce de Leon A, Cave MD, Alland D. Role of embB codon 306 mutations in Mycobacterium tuberculosis revisited: a novel association with broad drug resistance and IS6110 clustering rather than ethambutol resistance. Antimicrob Agents Chemother. 2005;49(9):3794–3802. doi:10.1128/AAC.49.9.3794-3802.2005.
9. World Health Organization. Catalogue of mutations in Mycobacterium tuberculosis complex and their association with drug resistance. 2nd ed. Geneva: WHO; 2023. (embB306 graded as resistance-associated; >30,000 variants catalogued.)
10. RCSB PDB entry 7BVF: cryo-EM structure of Mycobacterium tuberculosis arabinosyltransferase EmbA-EmbB-AcpM2 in complex with ethambutol, 2.97 Å. RCSB Protein Data Bank. Accessed 2026-11-29.
11. UniProtKB P9WNL7: probable arabinosyltransferase B (EmbB), Mycobacterium tuberculosis (strain ATCC 25618 / H37Rv), 1,098 aa. UniProt. Accessed 2026-11-29.
12. ChEMBL: ethambutol (CHEMBL44884), target Mycobacterium tuberculosis (CHEMBL360); MIC records 0.78–4.0 µg/mL, retrieved live 2026-11-29. ChEMBL, EMBL-EBI. (Also verified live: no ChEMBL target exists with UniProt component P9WNL7; iminosugar IC50 values quoted are against human maltase-glucoamylase, CHEMBL2074.)
13. Al-Ghazali. Al-Mustasfa min 'Ilm al-Usul. c. 1109. (Defines the five necessities of the law, including hifz al-nafs.)
14. Al-Shatibi. Al-Muwafaqat fi Usul al-Shari'a. 14th c. (Systematises maqasid al-shariah.)
15. Al-Razi. Kitab al-Judari wa al-Hasba (On Smallpox and Measles). c. 910. (First clinical distinction of two contagious diseases; cited for method precedent only.)
16. Ibn Sina. Al-Qanun fi al-Tibb (Canon of Medicine). c. 1025. (Books II–III checked as a hypothesis source; no EmbB lead taken from it.)

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-116-2026-11-29.json` (corrected manual run: Vina 1.2.7 docking vs PDB 7BVF, ethambutol + 5 iminosugar leads). The original pipeline run, which mis-resolved the ChEMBL target, is preserved as `hidden_files/dock-HP-116-2026-11-29-WRONG-TARGET.json`. The corrected docking script is `health-papers-agent/dock_embb_manual.py`. Compound identifiers: ethambutol (ChEMBL CHEMBL44884; PubChem CID 14052), CHEMBL2442258, CHEMBL75971, CHEMBL3815109, CHEMBL2374253, CHEMBL501355. No additional data were generated.
