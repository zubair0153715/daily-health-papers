# Vina Cannot Rank Sub-Nanomolar AKT1 Inhibitors: Four ChEMBL Leads and Capivasertib Tie at the ATP Site (PDB 4GV1, 1.49 Å)

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-10 · **Health Papers Agent — Paper #190** (daily 5-paper run)

**Keywords:** AKT1; capivasertib; molecular docking; AutoDock Vina; ATP-competitive inhibitors; allosteric inhibitors; breast cancer; ChEMBL

---

## Abstract

Protein kinase B (AKT1) drives survival signalling in hormone receptor-positive, HER2-negative breast cancer, and the ATP-competitive inhibitor capivasertib (400 mg twice daily, 4 days on and 3 days off, with fulvestrant) doubled median progression-free survival in the CAPItello-291 trial (7.2 vs 3.6 months). A cheaper or more potent AKT1 inhibitor would matter in Pakistan, where about one in nine women develops breast cancer in her lifetime, but ranking candidates by docking alone is only useful if the ranking tracks measured potency. We asked one falsifiable question: does AutoDock Vina ranking at the AKT1 ATP site reproduce the measured-potency order of four sub-nanomolar ChEMBL inhibitors against capivasertib? We re-docked capivasertib and four ChEMBL leads (measured Ki or IC50 0.04–0.3 nM) into the ATP pocket of the capivasertib co-crystal structure (PDB 4GV1, 1.49 Å) with the standard LeadForge protocol (Vina 1.2.7, 22.5 Å box, exhaustiveness 8, best of three poses). Capivasertib re-docked at −8.86 kcal/mol with tight poses, validating the protocol. The four leads scored −8.64 to −9.04 kcal/mol — a total spread of 0.40 kcal/mol, smaller than Vina's ±1–2 kcal/mol noise — and the order did not follow measured potency: the two 0.3 nM compounds scored both best (−9.04) and worst (−8.64). A control dock of capivasertib at the allosteric pocket (PDB 7NH5) scored −10.69 kcal/mol — better than its true ATP-site score — with all three poses sitting 2.5–4.8 Å from the allosteric ligand's centre, a false positive confirmed by an independent repeat (−10.71 kcal/mol). Vina therefore fails twice: it cannot rank ligands inside the ATP pocket, and it cannot tell an ATP-competitive drug from an allosteric binder. The falsifier is an enzyme assay — if AKT1 ADP-Glo IC50 values reproduce the docking order, the claim revives; if they reproduce the ChEMBL order, docking must not be used to prioritise these leads.

---

## 1. Introduction

Breast cancer is the most frequently diagnosed cancer in women worldwide: about 2.3 million new cases and 670,000 deaths in 2022. In Pakistan the burden is among the heaviest in Asia — GLOBOCAN 2022 estimates attribute 25,928 new cases and 13,725 deaths per year to the country, and about one in nine Pakistani women is projected to develop breast cancer in her lifetime, with up to 60% still presenting at stage III–IV. The PI3K/AKT pathway is the most frequently deregulated survival pathway in these tumours. AKT1, a serine/threonine kinase, is activated by membrane recruitment through its pleckstrin-homology (PH) domain followed by phosphorylation at Thr308 and Ser473, and it then drives proliferation and survival through substrates including PRAS40, GSK3β, FOXO transcription factors and TSC2. Activating alterations are common: the AKT1 E17K mutation in the PH domain, found in 8% of breast, 6% of colorectal and 2% of ovarian cancers, locks AKT1 at the plasma membrane and renders it constitutively active.

Capivasertib (AZD5363, brand Truqap) is an orally bioavailable, ATP-competitive pan-AKT inhibitor (all three isoforms inhibited at ≤10 nM in enzyme assays). The US FDA approved it on 16 November 2023 with fulvestrant for hormone receptor-positive, HER2-negative advanced breast cancer harbouring PIK3CA, AKT1 or PTEN alterations, on the basis of CAPItello-291: 708 randomised patients, median progression-free survival 7.2 months with capivasertib–fulvestrant versus 3.6 months with placebo–fulvestrant (hazard ratio 0.60), and 7.3 versus 3.1 months (hazard ratio 0.50) in the 289 patients with AKT-pathway alterations. Grade 3 or higher rash (12.1%) and diarrhoea (9.3%) were the most frequent severe toxicities. In June 2026 the FDA extended approval to PTEN-deficient metastatic prostate cancer with abiraterone and prednisone.

Two classes of AKT inhibitors have reached the clinic, and they fail differently. Allosteric inhibitors such as MK-2206 lock the inactive PH-in conformation at a cavity between the PH and kinase domains; ATP-competitive inhibitors such as capivasertib and ipatasertib bind the ATP pocket of the open PH-out conformation. In prostate cancer models, acquired resistance to MK-2206 is driven by mutations in AKT itself (AKT1 W80C raises the MK-2206 IC50 ~86-fold while leaving ipatasertib sensitivity intact), whereas resistance to ipatasertib is driven by rewiring of parallel pathways, notably PIM signalling, and can be reversed by PIM inhibition. The class distinction therefore matters for any new lead: a candidate must be judged at the pocket it actually binds.

The gap this paper attacks is narrow and practical. ChEMBL holds AKT1 inhibitors with measured potencies far better than capivasertib's, and a docking screen is the cheapest way to shortlist them — but only if the docking score tracks measured potency. **Hypothesis (falsifiable):** at the AKT1 ATP site, the Vina ranking of four sub-nanomolar ChEMBL inhibitors and capivasertib reproduces their measured-potency order. **Falsifier:** a docking order that does not match the measured order, or a spread smaller than Vina's noise, refutes the ranking claim (the re-dock of capivasertib into its own co-crystal structure is the validated control that separates a broken protocol from a true negative).

## 2. Methods

### 2.1 Literature basis

PubMed and publisher records were searched on 2026-12-10 for capivasertib, CAPItello-291, AKT1 E17K, and allosteric versus ATP-competitive AKT inhibitor resistance, plus the research-team digest of 2026-11-14 (which contained no AKT1 item). Every reference in §References was verified against its PubMed record or publisher page (PMID/DOI checked, not invented). Global and Pakistan breast-cancer burden figures are GLOBOCAN 2022 estimates. The Islamic-thought sweep (per the programme's standing order) checked the medical canon: Ibn Sina's *Al-Qanun fi al-Tibb* (Canon of Medicine, c. 1025), Book II (materia medica) and Book V (compound drugs), systematised drug therapy and empirical testing of remedies — the method ancestor of this paper's screen — but it predates kinase pharmacology by a millennium and lists no AKT1-relevant remedy, so it contributes a method frame and a policy principle (maslaha, public benefit), not a lead. No canonical work relevant to AKT1 inhibition was unavailable; the limitation is stated in §5.

### 2.2 Molecular docking

Standardised LeadForge protocol, identical to Papers #1/#3: UniProtKB (human AKT1, P31749) → ChEMBL target CHEMBL4282 (38 bioactivities retrieved) → PubChem verification of the reference → RDKit Morgan-fingerprint similarity screen (25 analogues) → PAINS/ADMET panel → composite ranking → AutoDock Vina 1.2.7 docking. The top 5 ranked leads (capivasertib itself plus four ChEMBL compounds) were docked at the same site, same grid centre, same 22.5 Å box, exhaustiveness 8, best of three poses reported.

**Structure selection and the centre audit (the step that matters most here).** The pipeline's automatic PDB pick was PDB 1UNQ (0.98 Å) — the AKT1 PH domain only, with inositol tetrakisphosphate (4IP) in the phosphoinositide pocket, centre [15.3, 24.7, 15.8]. 1UNQ contains no kinase domain and no ATP site, so docking an ATP-competitive drug there is meaningless; that run (capivasertib −6.42 kcal/mol at 1UNQ) was discarded and is preserved, unused, as `dock-HP-177-2026-12-10-WRONG-TARGET.json`. The corrected structure is PDB 4GV1 (1.49 Å): the human AKT1 kinase domain (residues 143–477) co-crystallised with AZD5363/capivasertib itself (ligand 0XZ, 30 atoms) in the ATP pocket. The grid centre is the centroid of the bound 0XZ ligand, [−20.01, 4.34, 10.74], computed with the pipeline's own `dock._ligand_center` (which excludes cofactors, glycans, lipids and modified residues; the phosphothreonine TPO 308 was correctly excluded). The same protocol was repeated as a negative control at the allosteric pocket: PDB 7NH5 (1.9 Å), AKT1 with a covalent-allosteric inhibitor (ligand UC8), centre [12.0, −16.0, −14.0]. Because the pipeline deletes pose files, the control was re-run once with identical inputs and the poses kept (`hidden_files/pose_capivasertib_7NH5.pdbqt`) to verify where the drug actually sat.

### 2.3 PAINS screen

RDKit PAINS filter applied to every test compound. No compound in the docked set carries a PAINS alert.

### 2.4 Honesty limits

Docking is not activity: a Vina score is a binding-pose estimate with ±1–2 kcal/mol noise, not a potency measurement. No molecular dynamics or free-energy refinement was run. No experimental data were generated. Association only — this paper makes no causal claim about clinical efficacy. The measured potencies quoted (Ki/IC50) come from ChEMBL bioactivity records of heterogeneous assay types and are compared only as orders of magnitude, not as exact values.

## 3. Results

### 3.1 Docking: the comparison table

All five compounds docked at the ATP site of PDB 4GV1 (1.49 Å), centre [−20.01, 4.34, 10.74].

| Compound | Measured activity (ChEMBL) | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| Capivasertib (reference, QUERY) | Enzyme IC50 ≤10 nM, all AKT isoforms | −8.86 | −8.86, −8.66, −8.60 | none |
| CHEMBL469590 | Ki 0.04 nM (pChEMBL 10.40) | −8.91 | −8.91, −8.78, −8.69 | none |
| CHEMBL470597 | Ki 0.06 nM (pChEMBL 10.22) | −8.91 | −8.91, −8.84, −8.59 | none |
| CHEMBL5740682 | IC50 0.3 nM (pChEMBL 9.52) | −8.64 | −8.64, −8.45, −8.39 | none |
| CHEMBL6005110 | IC50 0.3 nM (pChEMBL 9.52) | −9.04 | −9.04, −9.03, −8.57 | none |

The headline is the spread: the five best affinities span −8.64 to −9.04 kcal/mol, a total range of 0.40 kcal/mol. That is less than a quarter of Vina's ±1–2 kcal/mol noise. The two stereoisomers CHEMBL469590 and CHEMBL470597 (same scaffold, same molecular weight 455.38, differing only in stereochemistry) scored identically (−8.91), as expected. Pose consistency was tight throughout (best-to-third-pose spread 0.22–0.47 kcal/mol), so the poses are stable — it is the ranking, not the posing, that fails.

### 3.2 Comparison with published docking

No published Vina benchmark of these four ChEMBL compounds against capivasertib on 4GV1 was found in the literature sweep. The one comparable anchor is the structure itself: capivasertib re-docked into its own co-crystal at −8.86 kcal/mol with tight poses is the validated control, and it sits in the middle of the pack — exactly where a calibration standard should sit when the method cannot resolve the differences between its comparators.

### 3.3 The ranking does not follow measured potency

Measured potency order: CHEMBL469590 (0.04 nM) > CHEMBL470597 (0.06 nM) > CHEMBL5740682 = CHEMBL6005110 (0.3 nM). Docking order: CHEMBL6005110 (−9.04) > CHEMBL469590 = CHEMBL470597 (−8.91) > capivasertib (−8.86) > CHEMBL5740682 (−8.64). The two 0.3 nM compounds — identical measured potency — scored best and worst. The most potent measured compound (0.04 nM) tied with its stereoisomer and beat the reference by 0.05 kcal/mol, a difference with no meaning inside the noise. The hypothesis is refuted: Vina ranking at this site does not reproduce measured potency among sub-nanomolar AKT1 inhibitors.

### 3.4 Allosteric-pocket control: a false positive, confirmed twice

Capivasertib docked at the allosteric pocket of PDB 7NH5 scored −10.69 kcal/mol (poses −10.69, −10.17, −10.10) — 1.83 kcal/mol *better* than its score at its true ATP site (−8.86). That is the opposite of what the mechanism predicts for an ATP-competitive drug, so the pose locations were checked explicitly: the pipeline deletes pose files, so the control was re-run with identical inputs and the poses kept (`pose_capivasertib_7NH5.pdbqt`). The repeat scored −10.71 kcal/mol (poses −10.71, −10.19, −9.85), and all three poses sit 2.5–4.8 Å from the centroid of the co-crystallised allosteric inhibitor UC8 — inside the allosteric pocket, not drifted into the neighbouring ATP cleft (7.3–8.2 Å from the DFG motif). The box-overlap explanation is therefore excluded: Vina genuinely places an ATP-competitive drug into the allosteric pocket and scores it better than the true site. A screen run on the allosteric pocket alone would misclassify capivasertib as an allosteric binder. The control fails, and the failure is informative: the method cannot discriminate the two pockets for this chemotype.

## 4. Discussion

### 4.1 The reframe

The question was never "which compound wins" — it was whether the scoreboard works. It does not, at this resolution, and it fails in two directions at once: it cannot rank five genuine ATP-site binders by potency, and it scores an ATP-competitive drug better at the allosteric pocket than at its true site. All five compounds are genuine AKT1 binders with measured sub-nanomolar to nanomolar potency, and all five dock plausibly into the ATP pocket. That is a useful negative result: it stops two cheap mistakes (picking CHEMBL6005110 as the "winner" on a 0.18 kcal/mol margin over capivasertib, and calling capivasertib an allosteric binder on a −10.69 kcal/mol allosteric score) before either costs lab time.

### 4.2 Why the "win" must not be over-read

CHEMBL6005110 "beats" capivasertib by 0.18 kcal/mol. Vina's documented noise is ±1–2 kcal/mol, and the five-compound spread (0.40) is a fifth of that. The two stereoisomers scoring identically is reassuring for pose stability but says nothing about potency. A 0.18 kcal/mol margin is not a lead; it is a rounding error with a story attached.

### 4.3 The mechanism section: why ranking fails here

Three links, each testable. (i) The ATP pocket of AKT1 is relatively open and hydrophobic; many scaffolds achieve similar van der Waals and hydrogen-bond counts, so the scoring function saturates — test by rescoring with a physics-based method (MM-GBSA) and checking whether the spread widens. (ii) Vina's score has no entropy or solvation term adequate for distinguishing 0.04 nM from 0.3 nM binders, a 7.5-fold potency ratio worth only ~1.2 kcal/mol of binding free energy at 298 K — inside the noise by construction; test by computing the implied ΔΔG from the measured Kis and comparing it with the score spread. (iii) The measured values come from heterogeneous assays (Ki vs IC50, different laboratories), so part of the mismatch may be assay noise, not docking noise — test by re-measuring all five compounds in one AKT1 enzyme assay (see §4.5).

### 4.4 Testable hypotheses

1. **Ranking:** In a single AKT1 ADP-Glo enzyme assay, the IC50 order of the five compounds will follow the ChEMBL order (469590 < 470597 < 5740682 ≈ 6005110), not the Vina order. Settled by one 5-compound dose–response run.
2. **Site:** CHEMBL6005110 will displace a fluorescent ATP-site probe but not an allosteric-site probe, confirming ATP-competitive binding — a test made necessary, not optional, by the control in §3.4, where docking alone assigned capivasertib to the wrong pocket. Settled by a competition binding assay.
3. **Resistance:** Because all five bind the ATP pocket, all five will retain activity against the allosteric-resistance mutation AKT1 W80C, which defeats MK-2206 but not ATP-competitive inhibitors. Settled by testing in W80C-expressing cells.
4. **Refinement:** MM-GBSA rescoring of the five Vina poses will widen the spread beyond 1 kcal/mol and recover the measured order, or it will not — either outcome is publishable.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain the five compounds (commercial, ≤10 mg each) and confirm identity/purity by LC-MS. Stage 2 (weeks 3–5): AKT1 ADP-Glo kinase assay, 10-point dose–response in triplicate, with capivasertib as the internal control on every plate; report IC50 with 95% confidence intervals. Stage 3 (weeks 6–8): ATP-competition test (vary ATP, watch IC50 shift) for the best two compounds. Stage 4 (weeks 9–12): cell viability in an AKT1 E17K breast-cancer line versus a wild-type line, with pPRAS40/pGSK3β as pharmacodynamic readouts. Go/no-go: a compound advances only if its assay IC50 beats capivasertib by ≥3-fold with non-overlapping confidence intervals; docking scores alone advance nothing.

## 5. Limitations

1. **Docking only.** No compound was assayed; every potency statement is borrowed from ChEMBL records of heterogeneous assays (Ki vs IC50, different laboratories), so the "measured order" itself carries assay noise.
2. **Noise swamps signal.** The 0.40 kcal/mol spread is far inside Vina's ±1–2 kcal/mol error; the ranking refutation is robust, but no positive ranking claim could survive this method.
3. **Single structure.** All docking used one crystal structure (4GV1) of wild-type AKT1. AKT1 E17K and W80C mutant structures were not docked, and no molecular dynamics was run — induced-fit differences are invisible here.
4. **No MD or free-energy refinement.** MM-GBSA rescoring, which might recover the potency order, was not run.
5. **Single runs, small stochasticity.** Each 4GV1 score is one Vina run; the independent repeat of the 7NH5 control differed by 0.02 kcal/mol (−10.69 vs −10.71), so run-to-run variation is small relative to the effects reported, but the 4GV1 scores were not repeated.
6. **No local data.** No Pakistani patient, pricing or availability data for capivasertib or the four leads were available; the policy section therefore recommends a trial, not a purchase.
7. **Islamic-canon limit.** The Canon of Medicine predates kinase pharmacology by a millennium; no canonical work relevant to AKT1 inhibition exists or was unavailable — the sweep covered the available digitised canon and found a method ancestor, not a lead.

## 6. Conclusion

Capivasertib re-docks into its own AKT1 co-crystal at −8.86 kcal/mol, and four sub-nanomolar ChEMBL inhibitors dock within 0.40 kcal/mol of it — a spread smaller than Vina's noise, in an order that contradicts measured potency. Worse, the same drug scores −10.69 kcal/mol at the allosteric pocket, where it does not bind. Vina confirms that these compounds fit the ATP pocket; it cannot rank them, and it cannot tell the two pockets apart. The next step is a single five-compound enzyme assay, not a bigger screen.

## 7. Policy implications

**Decision-maker:** the Drug Regulatory Authority of Pakistan (DRAP) and provincial health departments considering targeted breast-cancer therapies. **Decision:** whether to prioritise any AKT1 inhibitor candidate for local evaluation or procurement on the basis of computational screening. **Recommendation:** do not advance any AKT1 lead on docking scores alone; require a single-assay enzyme IC50 panel (the §4.5 Stage 2 design, ~8–12 weeks, university-lab feasible) before any formulary or procurement discussion, and prioritise by assay IC50 with confidence intervals, not by Vina rank. **Reversal condition:** if a validated assay panel reproduces the docking order, the prioritisation flips to the docking winner; if it reproduces the ChEMBL order, docking is retired as a ranking tool for this target. The Islamic principle behind the recommendation is maslaha (public benefit): public money must not chase a 0.18 kcal/mol computational margin while one in nine Pakistani women faces breast cancer and up to 60% present late — the benefit lies in the assay that can actually distinguish the drugs, not in the screen that cannot. If the evidence stays thin, the recommendation is "run the trial", not "do the policy".

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No funding was received. The author declares no conflicts of interest.

## References

1. Bray F, Laversanne M, Sung H, Ferlay J, Siegel RL, Soerjomataram I, Jemal A. Global cancer statistics 2022: GLOBOCAN estimates of incidence and mortality worldwide for 36 cancers in 185 countries. CA Cancer J Clin. 2024;74(3):229–263. PMID: 38572751. doi:10.3322/caac.21834.
2. Azmat U, et al. Radio-pathological concordance in ultrasound-guided core needle biopsies of breast lesions. Pak J Health Sci. 2026;7(10):101–105. doi:10.54393/pjhs.v7i10.3211. (Pakistan breast-cancer burden: GLOBOCAN 2022 estimates of 25,928 new cases and 13,725 deaths per year; one in nine lifetime risk; up to 60% stage III–IV presentation.)
3. Turner NC, Oliveira M, Howell SJ, et al; CAPItello-291 Study Group. Capivasertib in hormone receptor-positive advanced breast cancer. N Engl J Med. 2023;388(22):2058–2070. PMID: 37256976. doi:10.1056/NEJMoa2214131.
4. Dilawari A, Buturla J, Osgood C, et al. US Food and Drug Administration approval summary: capivasertib with fulvestrant for hormone receptor-positive, human epidermal growth factor receptor 2-negative locally advanced or metastatic breast cancer with PIK3CA/AKT1/PTEN alterations. J Clin Oncol. 2024;42(34):4103–4113. doi:10.1200/JCO.24.00427.
5. Addie M, Ballard P, Buttar D, et al. Discovery of 4-amino-N-[(1S)-1-(4-chlorophenyl)-3-hydroxypropyl]-1-(7H-pyrrolo[2,3-d]pyrimidin-4-yl)piperidine-4-carboxamide (AZD5363), an orally bioavailable, potent inhibitor of Akt kinases. J Med Chem. 2013;56(5):2059–2073. PMID: 23394218. doi:10.1021/jm301762v.
6. Davies BR, Greenwood H, Dudley P, et al. Preclinical pharmacology of AZD5363, an inhibitor of AKT: pharmacodynamics, antitumor activity, and correlation of monotherapy activity with genetic background. Mol Cancer Ther. 2012;11(4):873–887. PMID: 22294718. doi:10.1158/1535-7163.MCT-11-0824-T.
7. Carpten JD, Faber AL, Horn C, et al. A transforming mutation in the pleckstrin homology domain of AKT1 in cancer. Nature. 2007;448(7152):439–444. PMID: 17611497. doi:10.1038/nature05933.
8. Savill KMZ, Lee BB, Oeh J, et al. Distinct resistance mechanisms arise to allosteric vs. ATP-competitive AKT inhibitors. Nat Commun. 2022;13:2057. PMID: 35440108. doi:10.1038/s41467-022-29655-0.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-177-2026-12-10.json` (corrected 4GV1 docking and 7NH5 allosteric control) and `hidden_files/dock-HP-177-2026-12-10-WRONG-TARGET.json` (the discarded 1UNQ auto-pick run, preserved for audit). The kept 7NH5 control poses are in `hidden_files/pose_capivasertib_7NH5.pdbqt` (repeat score −10.71 kcal/mol). Lead compounds: capivasertib (ChEMBL query), CHEMBL469590, CHEMBL470597, CHEMBL5740682, CHEMBL6005110; target: human AKT1 (UniProt P31749, ChEMBL CHEMBL4282); structures: PDB 4GV1 (1.49 Å), PDB 7NH5 (1.9 Å), PDB 1UNQ (discarded). No additional data were generated.
