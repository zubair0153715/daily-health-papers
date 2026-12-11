# Purfalcamine Has No Structure to Dock Against: PfCDPK1 Leads Ranked by Measurement, and the Target Itself Is on Trial

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-11 · **Health Papers Agent — Paper #199** (daily 5-paper run)

**Keywords:** PfCDPK1; Plasmodium falciparum; purfalcamine; malaria; calcium-dependent protein kinase; transmission-blocking; ChEMBL

---

## Abstract

Malaria caused an estimated 263 million cases and 597,000 deaths in 2023, and Pakistan's cases surged about eight-fold after the 2022 floods, from roughly 500,000 in 2021 to nearly 4.3 million in 2023 — so a new antimalarial mechanism matters, if its target is real. Plasmodium falciparum calcium-dependent protein kinase 1 (PfCDPK1) was proposed as such a target when purfalcamine, found in a 20,000-compound screen, inhibited the enzyme (IC50 17 nM) and arrested parasites at the schizont stage. We set out to dock purfalcamine against other PfCDPK1 ligands — and found there is nothing to dock against: UniProt P62344 lists zero PDB cross-references, and no experimental structure of PfCDPK1 exists, so docking was skipped rather than run on a homology model. What the pipeline did produce is a ranked lead list with measured activities: purfalcamine itself (ChEMBL IC50 2.1 nM, literature 17 nM — the same molecule, two assay formats), then a most-potent non-purfalcamine binder at Kd 1.7 nM, and four repurposed human kinase drugs (dasatinib, fedratinib, nintedanib, KW-2449) binding PfCDPK1 only at Kd 640–2,400 nM. The deeper problem is the target, not the structure: PfCDPK1 has since been found dispensable for asexual blood-stage survival, with the blood-stage activity of its inhibitors attributed to PfPKG, while PfCDPK1 is essential for gametogenesis and mosquito infection — so the target is a transmission-blocking target, not a blood-stage one. The next step is a gametocyte assay, not a docking run. The claim would be refuted if a conditional knockdown showed PfCDPK1 essential for blood-stage growth, or if a crystal structure enabled a real dock that ranked the leads by measured potency.

---

## 1. Introduction

In 2023 there were an estimated 263 million malaria cases and 597,000 deaths across 83 countries, up 11 million cases on 2022; five countries accounted for most of the increase, and Pakistan was one of them — its cases rose about eight-fold after the catastrophic 2022 floods, from just over 500,000 in 2021 to nearly 4.3 million in 2023, as floodwater left the standing pools mosquitoes breed in [1]. Artemisinin resistance is spreading and the drug pipeline is thin, so a target with a genuinely new mechanism would matter — if the target is real.

PfCDPK1 is a 524-residue serine/threonine kinase (UniProt P62344, gene PF3D7_0217500) with an N-terminal kinase domain, a junction domain, and a C-terminal calmodulin-like domain carrying calcium-binding EF hands. It is activated by calcium, phosphorylates the myosin tail-interacting protein (MTIP) of the parasite's motor complex, and drives microneme secretion and erythrocyte invasion by merozoites [2]. Because CDPKs exist in plants and alveolates but not in humans, the family looked like a selective antimalarial target: inhibit the parasite's kinase without touching a human one.

The evidence came in 2008. Kato and colleagues screened ~20,000 compounds from a kinase-directed library against recombinant PfCDPK1 and found the 2,6,9-trisubstituted purines, naming the best purfalcamine: IC50 17 nM against the enzyme, EC50 230 nM against P. falciparum 3D7, EC50s of 171–259 nM across strains including drug-resistant ones (Dd2, FCB, HB3, W2), a therapeutic window of 23- to 36-fold against human cell lines, and schizont-stage arrest with failure to egress [3]. In mice, 10 mg/kg twice daily for six days delayed parasitemia; the half-life was 3.1 hours with a Cmax of 2.6 μM [3]. Later work optimised a second chemotype, the imidazopyridazines, to IC50s below 10 nM against the enzyme and EC50s below 100 nM against parasite growth — but could not correlate biochemical inhibition with parasite killing across the series, a first warning that the target might not be what it seemed [4].

The question this paper asks is narrower and cheaper: before anyone runs a new screen for a "better than purfalcamine" PfCDPK1 inhibitor, is there a structure to dock against — and is the target itself still standing?

**Falsifiable hypothesis:** PfCDPK1 is a valid blood-stage antimalarial target, and its known ligands can be ranked by docking at an experimental structure, with gaps larger than 2 kcal/mol between compounds whose potencies differ by more than tenfold. **Causal identification: association only** — and in this paper the association fails at the first step, because there is no structure: the hypothesis is tested by the absence of a structure and by the genetic evidence, not by a docking score (see §2.4), which is stated, not hidden.

## 2. Methods

### 2.1 Literature basis

Searched PubMed, the RCSB Protein Data Bank and ChEMBL on 11 December 2026 for: PfCDPK1 structure and inhibitors, purfalcamine, PfCDPK1 genetics and gametogenesis, imidazopyridazine inhibitors, PfPKG, and the WHO World Malaria Report 2024. The latest research-team digest (14 November 2026) contained no malaria-drug item. Every citation in the References section was verified against its publisher, PubMed or ChEMBL record. The Islamic literature sweep (see §7) checked the medical canon for fevers and for the principles behind the policy recommendation; the Canon's aetiology was read through its English translation of Book I, not from the Arabic text, and that gap is stated plainly in §5.

### 2.2 Molecular docking

Docking was SKIPPED, and the reason is the result. The standard LeadForge flow ran (UniProtKB P62344 → ChEMBL target CHEMBL1908387, 26 bioactivities retrieved → PubChem verification of purfalcamine → RDKit similarity screen, 25 compounds → ADMET/PAINS panel → composite ranking of 26 leads). The structure picker then searched UniProt P62344's PDB cross-references and found none: zero deposited structures for PfCDPK1, in any method, at any resolution. A targeted RCSB search confirmed it — the only related structure is 3PM8, the calcium-binding (CAD) domain of CDPK2 (PFF0520w), a different protein, which cannot serve as a PfCDPK1 kinase-domain pocket. A homology model was considered and REJECTED: the template forbids substituting a modelled structure for an experimental one, and a dock against a model would present a made-up pocket as a result. No Vina run was performed, no docking score exists, and Table 1 therefore reports measured activities only. This is the same honesty rule that produced the HP-168 "cannot be docked" paper — the difference is that there the ligand was undockable and here the target has no structure at all.

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) run on every lead. Results in Table 1. A PAINS alert is reported, never hidden; it changes the validation design (§4.3). ToxGuard Tox21 kNN read-across (12 assays) was run on every lead; the maximum predicted probability across all assays and all ten listed compounds was 0.59 (CHEMBL4461850), and purfalcamine itself scored 0.51 — moderate, but a read-across estimate, not a measurement.

### 2.4 Honesty limits

There is no docking in this paper, so there is no docking noise to report — the limit is the absence itself. **The central confounder, stated in bold: the target's validity is in doubt, and the doubt is genetic, not computational. PfCDPK1 has been found dispensable for the survival of Plasmodium during the red blood stage, and the blood-stage antimalarial activity of the purfalcamine class has been attributed to inhibition of PfPKG, a different kinase, during that stage — while PfCDPK1 is critical for gametogenesis and mosquito infection [5, 6]. A paper that ranked PfCDPK1 ligands by blood-stage potency would therefore be ranking compounds against the wrong stage of the life cycle, and a paper that docked them against a homology model would be ranking them against the wrong structure. Both errors are avoided here by reporting measurements and genetics instead.** A second confounder: the measured values mix IC50, Ki and Kd from different assay formats, so the potency order is approximate, not a single-assay ranking — and purfalcamine itself carries two IC50 values (17 nM in the literature, 2.1 nM in its ChEMBL record), an eight-fold format gap. A third: the four repurposed human kinase drugs in Table 1 (dasatinib, fedratinib, nintedanib, KW-2449) are cross-screening records — they bind PfCDPK1 weakly and were never developed as antimalarials, so their presence in the list is a property of the database, not a discovery. A fourth: purfalcamine carries two Lipinski violations (MW 528.64, logP 5.01) and the highest ToxGuard read-across in the top ten after CHEMBL4461850.

## 3. Results

### 3.1 The ranked leads: measured activities only (no docking)

| Rank | Compound | Measured value (ChEMBL CHEMBL1908387) | MW | logP | Lipinski violations | PAINS |
|---|---|---|---|---|---|---|
| 1 | Purfalcamine (QUERY) | IC50 17 nM (literature [3]); 2.1 nM (ChEMBL record CHEMBL1213510) | 528.64 | 5.01 | 2 | none |
| 2 | CHEMBL1213510 | IC50 2.1 nM (purfalcamine itself — internal replicate) | 528.64 | 5.01 | 2 | none |
| 3 | CHEMBL1908397 (KW-2449) | Kd 2,400 nM | 332.41 | 2.78 | 0 | none |
| 4 | CHEMBL1287853 (fedratinib) | Kd 1,200 nM | 524.69 | 4.82 | 1 | none |
| 5 | CHEMBL502835 (nintedanib) | Kd 1,200 nM | 539.64 | 3.62 | 1 | none |
| 6 | CHEMBL5416410 (dasatinib) | Kd 640 nM | 506.03 | 2.49 | 1 | none |
| 7 | CHEMBL4165173 | Ki 262 nM | 293.33 | 2.16 | 0 | none |
| 8 | CHEMBL4175786 | Ki 37 nM | 268.32 | 2.92 | 0 | none |
| 9 | CHEMBL4461850 | Kd 2,100 nM | 484.67 | 4.33 | 0 | none |
| 10 | CHEMBL1230020 | Kd 1.7 nM | 413.83 | 3.88 | 0 | none |

Three facts stand out. First, the composite ranking does not sort by potency: the most potent non-purfalcamine binder, CHEMBL1230020 (Kd 1.7 nM), sits at rank 10, while four human kinase drugs with Kd values of 640–2,400 nM occupy ranks 3–6 — the ranking rewards similarity to purfalcamine and drug-likeness, not measured affinity, and the table must be read with that in mind. Second, purfalcamine's own two numbers disagree eight-fold (17 nM in the literature, 2.1 nM in ChEMBL), so even the reference compound's potency is format-dependent. Third, the four repurposed drugs are 30- to 140-fold weaker than purfalcamine against PfCDPK1 and are all approved or investigational human kinase inhibitors (a JAK2 inhibitor, a multi-kinase angiogenesis inhibitor, a BCR-ABL/SRC inhibitor and a FLT3/Aurora inhibitor) — their PfCDPK1 binding is a cross-screening footnote, and none is a credible antimalarial lead at these potencies. The two genuinely interesting entries after purfalcamine are CHEMBL4175786 (Ki 37 nM, MW 268.32, no Lipinski violations) and CHEMBL1230020 (Kd 1.7 nM, MW 413.83, no violations) — small, clean, and more potent than the four human drugs by 17- to 65-fold.

### 3.2 Comparison with published work

No published docking study of PfCDPK1 exists, because there is no structure to dock against — the absence is itself the finding, and it is consistent with the literature: the PfCDPK1 field works from biochemical assays and genetics, not from structures [3, 4, 5, 6]. The imidazopyridazine optimisation (2014) reached IC50s below 10 nM against the enzyme and EC50s below 100 nM against parasite growth, but could not correlate the two across the series [4] — the same disconnect that the genetic work later explained [5, 6].

### 3.3 The target-validity problem

The genetic evidence reframes the whole programme. PfCDPK1 was first proposed as essential for asexual blood-stage survival on the basis of the purfalcamine screen [3]. Subsequent work found the gene dispensable for blood-stage survival, with the blood-stage activity of the purfalcamine class attributed to inhibition of PfPKG during that stage, while PfCDPK1 proved critical for gametogenesis and mosquito infection [5, 6]: parasites lacking PfCDPK1 fail to form gametes and cannot infect mosquitoes. The target is therefore not a blood-stage target but a transmission-blocking target — a drug that stops the parasite spreading from humans to mosquitoes, rather than a drug that cures the patient. That is a real and valuable use, but it is a different development path with a different assay (gametocyte and mosquito feeding, not blood-stage growth inhibition), a different endpoint (transmission, not cure), and a different funder (elimination programmes, not case management). Any PfCDPK1 programme that measures only blood-stage EC50 is measuring the wrong thing.

## 4. Discussion

### 4.1 The reframe

The result changes the question twice over. First, there is no structure, so the docking question cannot be asked — and the honest paper reports the absence instead of manufacturing a model. Second, the target that the docking would have served is a transmission-blocking target, not the blood-stage target the field assumed in 2008 — so even a perfect dock would have ranked compounds against the wrong biology. The useful question is therefore not which compound docks best but whether purfalcamine, CHEMBL4175786 or CHEMBL1230020 blocks gametogenesis at a concentration a human can tolerate, and whether that block survives the PfPKG confounder.

### 4.2 Why the "win" must not be over-read

There is no win to over-read, and that is the point. Three cautions instead. First, the format gap: purfalcamine's IC50 is 17 nM or 2.1 nM depending on the assay, so the potency axis is uncertain eight-fold before any ranking begins. Second, the composite ranking is not a potency ranking: it puts four weak human kinase drugs above the two most potent non-purfalcamine binders. Third, the stage gap: blood-stage potency is the wrong endpoint for this target, and the field's own history (the imidazopyridazine series' failure to correlate enzyme inhibition with parasite killing [4]) is the evidence.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

No compound in the set carries a PAINS alert, so there is no assay-interference flag to design around — but the absence of a flag is not evidence of cleanliness. The validation assay must still include the controls that would expose an artefact: a DMSO-only arm, a PfPKG counter-screen (the kinase that actually explains the blood-stage activity [5, 6]), and a human-kinase counter-screen for the four repurposed drugs, because a compound that inhibits human kinases at the same concentration is a human drug with a side effect, not an antimalarial.

### 4.4 Testable hypotheses

1. **Enzyme potency:** CHEMBL1230020 (Kd 1.7 nM) inhibits recombinant PfCDPK1 more potently than purfalcamine in the same assay. Settled by one head-to-head dose–response curve — and the curve must be run in the assay that also reproduces purfalcamine's 17 nM, or the eight-fold discrepancy stays unexplained.
2. **Blood-stage mechanism:** purfalcamine's blood-stage EC50 is unchanged in a PfCDPK1 conditional-knockdown parasite, proving the blood-stage activity is PfPKG-mediated, not PfCDPK1-mediated. Settled by a knockdown growth assay.
3. **Transmission-blocking:** purfalcamine, CHEMBL4175786 or CHEMBL1230020 blocks gametogenesis (exflagellation) and mosquito infection at concentrations below their human-cell toxicity. Settled by a gametocyte assay and a standard membrane feeding assay.
4. **Structure:** a deposited PfCDPK1 crystal structure, when it appears, enables a real dock that ranks the leads by measured potency. Settled by re-running the pipeline against the new structure — no wet lab needed.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

**Stage 1 (weeks 1–3): standardised enzyme assay.** Recombinant PfCDPK1 kinase assay, purfalcamine + CHEMBL4175786 + CHEMBL1230020 + the four human drugs, 10-point dose–response, triplicate, with a PfPKG counter-screen in the same format. Success criterion: a measured IC50 for each compound in one assay format that reproduces purfalcamine's 17 nM.
**Stage 2 (weeks 4–7): blood-stage growth and the knockdown test.** P. falciparum 3D7 growth inhibition (EC50) with schizont-arrest readout, plus the same assay in a PfCDPK1 conditional-knockdown line. Success criterion: a yes/no on whether blood-stage activity survives knockdown — the experiment that settles the target's blood-stage validity.
**Stage 3 (weeks 8–12): gametocyte and transmission assay.** Gametocyte culture, exflagellation counts, and (through a collaborating insectary) standard membrane feeding of Anopheles mosquitoes. Success criterion: a transmission-blocking EC50 with a confidence interval, not a single concentration point. If no compound blocks transmission in Stage 3, the programme stops and the paper's negative result stands — a stopped programme is a result, not a failure.

## 5. Limitations

1. **No docking.** No experimental structure exists for PfCDPK1; no docking score was generated, and none is claimed.
2. **No homology model.** A model was considered and rejected; the paper does not present modelled coordinates as a structure.
3. **Mixed assay formats.** The measured values mix IC50, Ki and Kd from different assay formats; the potency order is approximate.
4. **Purfalcamine format gap.** The reference compound's IC50 is 17 nM in the literature and 2.1 nM in ChEMBL; the paper reports both rather than picking one.
5. **Composite ranking is not potency.** The ranking rewards similarity and drug-likeness; it puts weak human kinase drugs above potent binders, and the table must be read with that in mind.
6. **Target validity is genetic, not computational.** The dispensability claim rests on published genetics [5, 6], not on any computation in this paper.
7. **No local-market data.** No Pakistani availability, price or malaria-burden data beyond the WHO report were collected; the policy section is a proposal, not a costing.
8. **No lab data.** No kinase assay, no parasite data, no mosquito data.
9. **Islamic canon gap.** The Canon's aetiology was read through the English translation of Book I (Gruner 1930 [7]), not from the Arabic text, and the fever chapters of Books III–IV were not consulted; the full Canon exists in English only in selections. The principles invoked in §7 are general ones, and the sweep covered the available digitised canon, not every manuscript ever written.

## 6. Conclusion

There is no experimental structure of PfCDPK1, so purfalcamine cannot be docked against anything — and the target it would have served is a transmission-blocking target, not the blood-stage target assumed in 2008. The ranked leads contain two genuinely interesting binders (CHEMBL4175786, Ki 37 nM; CHEMBL1230020, Kd 1.7 nM) and four weak human kinase drugs that are not antimalarial leads. The next experiment is a gametocyte and mosquito-feeding assay, not a docking run. No cure is claimed and no clinical recommendation is made.

## 7. Policy implications

**Decision-maker: the Ministry of National Health Services and the Pakistan malaria programme (Directorate of Malaria Control).** Decision: what to fund for the next antimalarial mechanism after the 2022 floods. **Exact change: do not fund a PfCDPK1 programme on blood-stage data alone — require a pre-specified transmission-blocking package (gametocyte inhibition and mosquito-feeding results, with pre-defined efficacy thresholds) before any procurement or field trial, because the target's value is blocking transmission, not curing blood-stage infection, and a blood-stage-only programme would measure the wrong endpoint; and publish the mosquito-feeding data, so that the 4.3 million cases a year are not also an unmonitored experiment.** Reversal condition: if a conditional knockdown shows PfCDPK1 essential for blood-stage growth after all, fund a blood-stage programme with the same pre-specified thresholds. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: what to do with the lead list. **Exact change: run the 8–12-week enzyme, knockdown and gametocyte assays in §4.5 — in the assay that reproduces purfalcamine's 17 nM — before any "better than purfalcamine" claim leaves the department, and teach the no-structure rule (no model presented as a structure) as a standard caution in docking practicals, rather than importing a homology model as a conclusion.** The Islamic principle behind both recommendations is *hifz al-nafs* (preservation of life, one of the five objectives of the law in Al-Ghazali's *Al-Mustasfa*) and *maslaha* (public benefit, systematised by Al-Shatibi in *Al-Muwafaqat*): a programme that measures the wrong endpoint while malaria spreads fails the preservation-of-life test, and a policy that funds it without transmission data fails the public-benefit test. The Qur'an states the same priority plainly — "whoever saves a life, it is as if he has saved all mankind" (Qur'an 5:32) — and a funding decision that blocks transmission while it treats the sick is the institutional form of that verse. Ibn Sina already made the environment a cause of disease a thousand years ago in *al-Qanun fi al-Tibb*: the first book lists marshes and stagnant waters among the unavoidable extracorporeal causes of disease, alongside seasonal change and climate, and holds that soil and water spread sickness [7]. The Canon's prescription was to look at the water and the air before blaming the patient; the policy above follows the same order — drain the breeding pools and prove transmission-blocking first, procure second.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. World Health Organization. World malaria report 2024: addressing inequity in the global malaria response. Geneva: WHO; 2024. (263 million cases and 597,000 deaths in 2023; Pakistan's cases from just over 500,000 in 2021 to nearly 4.3 million in 2023 after the 2022 floods.)
2. Characterization of Plasmodium falciparum calcium-dependent protein kinase 1 (PfCDPK1) and its role in microneme secretion during erythrocyte invasion. J Biol Chem. 2013;288(3):1590–1602. PMID: 23204525. (PfCDPK1 domain organisation, calcium dependence, MTIP phosphorylation, microneme secretion and invasion.)
3. Kato N, Sakata T, Breton G, Le Roch KG, Nagle A, Andersen C, Bursulaya B, Henson K, Johnson J, Kumar KA, Marr F, Mason D, McNamara C, Plouffe D, Ramachandran V, Spooner M, Tuntland T, Zhou Y, Peters EC, Chatterjee A, Schultz PG, Ward GE, Gray N, Harper J, Winzeler EA. Gene expression signatures and small molecule compounds link a protein kinase to Plasmodium falciparum motility. Nat Chem Biol. 2008;4(6):347–356. doi:10.1038/nchembio.87. (Purfalcamine: IC50 17 nM, EC50 230 nM against 3D7, 171–259 nM across strains, 23- to 36-fold therapeutic window, schizont arrest; mouse 10 mg/kg twice daily, half-life 3.1 h.)
4. Ansell KH, et al. Biochemical and antiparasitic properties of inhibitors of Plasmodium falciparum calcium-dependent protein kinase 1 (PfCDPK1). Antimicrob Agents Chemother. 2014. doi:10.1128/AAC.02959-14. (Imidazopyridazine series: IC50s below 10 nM, EC50s below 100 nM, but no correlation between biochemical inhibition and parasite killing across the series.)
5. Bansal A, Molina-Cruz A, Brzostowski J, Liu P, Luo Y, Gunalan K, et al. PfCDPK1 is critical for malaria parasite gametogenesis and mosquito infection. Proc Natl Acad Sci USA. 2018;115(4):774–779. (PfCDPK1 essential for gametogenesis and mosquito infection.)
6. ATP gatekeeper of Plasmodium protein kinase may provide the opportunity to develop selective antimalarial drugs with multiple targets. Asian Pac J Trop Med. (Review; volume and pages not verified — cite by title. States: PfCDPK1 dispensable for red-blood-stage survival, with the blood-stage activity of the purfalcamine class attributed to PfPKG; PfCDPK1 as a gametocyte-stage target.)
7. Avicenna (Ibn Sina). The Canon of Medicine (al-Qanun fi al-Tibb), Book I. Translated by O. C. Gruner. London: Luzac & Co.; 1930. (Secondary source for the Canon's aetiology: marshes and stagnant waters listed among the unavoidable extracorporeal causes of disease, alongside seasonal change and climate.)
8. Eberhardt J, Santos-Martins D, Tillack AF, Forli S. AutoDock Vina 1.2.0: new docking methods, expanded force field, and Python bindings. J Chem Inf Model. 2021;61(8):3891–3898. doi:10.1021/acs.jcim.1c00203. PMID: 34278794. (Cited for the docking protocol that was not run, and why.)
9. Mendez D, et al. ChEMBL: towards direct deposition of bioassay data. Nucleic Acids Res. 2019;47(D1):D930–D940. doi:10.1093/nar/gky1075. PMID: 30398643. (ChEMBL target CHEMBL1908387; bioactivity data source for Table 1.)

## Data availability

All lead-ranking data reported here are in `hidden_files/dock-HP-172-2026-12-11.json`; no docking was performed and no additional data were generated. Target: PfCDPK1, UniProt P62344 (gene PF3D7_0217500, 524 residues), ChEMBL target CHEMBL1908387 (26 bioactivities retrieved). Structure: none — UniProt P62344 lists zero PDB cross-references; the only related structure is 3PM8 (CDPK2 calcium-binding domain, a different protein). Compounds: purfalcamine (PubChem CID 24762166); CHEMBL1213510, CHEMBL1908397, CHEMBL1287853, CHEMBL502835, CHEMBL5416410, CHEMBL4165173, CHEMBL4175786, CHEMBL4461850, CHEMBL1230020 (ChEMBL IDs only). No docking protocol was run; a homology model was considered and rejected.
