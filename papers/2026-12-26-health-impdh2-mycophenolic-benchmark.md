# Everything Scores the Same at the NAD Site: Mycophenolic Acid, Mizoribine and a Wrong-Mechanism Control at IMPDH2 (1B3O)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 26 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Inosine-5'-monophosphate dehydrogenase 2 (IMPDH2) catalyses the rate-limiting step of de novo guanine nucleotide synthesis, and its inhibitor mycophenolic acid (MPA), given as mycophenolate mofetil or sodium, is a mainstay immunosuppressant in transplantation. We asked whether a standard automated docking pipeline can benchmark IMPDH2 ligands against MPA. Identity audit passed: UniProt P12268 (human IMPDH2), ChEMBL CHEMBL2002 (single-protein component P12268); the pipeline's top lead, CHEMBL866 at similarity 1.0, is MPA itself. The benchmark used PDB 1B3O, the 2.9 Å ternary complex of human type-II IMPDH with 6-Cl-IMP and a selenazole adenine dinucleotide NAD analogue (SAE), centred on SAE — the NAD site where MPA binds. Docking gave pipeline lead CHEMBL132070 −6.51 kcal/mol, MPA −6.02, −6.00, −5.90 and −5.73 across four docks of the same molecule, mizoribine −5.75, azathioprine −5.65, and metformin −4.20 as negative control. Azathioprine is a thiopurine immunosuppressant with a different mechanism, yet it docks inside MPA's own replicate range. All inhibitor, lead and wrong-mechanism scores sit within Vina's ±1–2 kcal/mol noise, and the model contains neither IMPDH2's catalytic cycle nor the IMPDH1-versus-IMPDH2 selectivity on which tolerability depends. The claim would be refuted if a single-format IMPDH2 enzyme assay, with an IMPDH1 counter-screen, reproduced the docked order with azathioprine inactive and MPA clearly separated from the lead.

**Keywords:** IMPDH2; mycophenolic acid; mycophenolate; mizoribine; azathioprine; transplantation; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

Lymphocytes depend heavily on de novo purine synthesis, and IMPDH — which oxidises inosine monophosphate (IMP) to xanthosine monophosphate using NAD+ — is the rate-limiting enzyme of the guanine branch. Mycophenolic acid inhibits IMPDH, depleting guanine nucleotides and selectively restraining lymphocyte proliferation; its prodrug mycophenolate mofetil became a standard agent for preventing renal transplant rejection, with pharmacodynamic and clinical efficacy reviewed soon after its introduction [1]. MPA is an uncompetitive inhibitor that binds the NAD site of the enzyme–substrate complex rather than competing with IMP, a mechanism visible in the ternary-complex crystal structure of human type-II IMPDH with a substrate analogue and an NAD analogue [2]. Mizoribine is another IMPDH-directed immunosuppressant, used in transplantation in Japan, whose active species is its intracellular monophosphate. Azathioprine, by contrast, is a thiopurine prodrug whose metabolites interfere with purine synthesis and DNA incorporation by a different route; it is included here as a wrong-mechanism control from the same therapeutic shelf. A docking pipeline that reports a new IMPDH2 lead owes a comparison against these compounds under one protocol — including the control that should score poorly if the protocol has any mechanistic specificity.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised cofactor-analogue site — can benchmark IMPDH2 ligands against MPA well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, enzyme inhibition, isoform selectivity, immunosuppression, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 26 December 2026 plus the computation below. Every reference was verified against its Europe PMC, RCSB or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing IMPDH, purine synthesis or transplant immunosuppression; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 26 December 2026 in pipeline-only mode (steps 1–6; docking done separately at the audited centre below) with target "Inosine-5'-monophosphate dehydrogenase 2 (IMPDH2)" and query compound mycophenolic acid (PubChem CID 446541). Identity audit passed. UniProt resolved to P12268, human IMPDH2. ChEMBL target CHEMBL2002 was verified live as the single-protein target "Inosine-5'-monophosphate dehydrogenase 2", *Homo sapiens*, with sole component P12268. Forty-one bioactivities were retrieved and 26 leads ranked. The top-ranked lead, CHEMBL866, has similarity 1.0 to the query and the identical molecular formula (C17H20O6): it is MPA itself, returned as its own lead, a deduplication failure reported rather than hidden. The next distinct lead was CHEMBL132070 (similarity 0.75), a close MPA analogue and ChEMBL-recorded active whose recorded assay value was not relied upon here.

### 2.3 Benchmark re-dock with class and wrong-mechanism controls

Structure 1B3O is the 2.9 Å ternary complex of human type-II IMPDH with 6-Cl-IMP and selenazole adenine dinucleotide, the structure that defined ligand binding and drug-design implications for this enzyme [2]. HETATM audit: SAE (chain A, residue 600), the NAD analogue occupying the cofactor site, defines the grid centre (−17.42, 28.58, −0.28); CPR, the 6-Cl-IMP substrate analogue, sits in the IMP site about 12 Å away, and a set of UNX unknown atoms in chain B was ignored. Centring on SAE is pharmacologically deliberate: MPA is uncompetitive and binds the NAD site of the enzyme–IMP complex, so the cofactor-analogue centroid, not the substrate centroid, is the MPA pocket. Compounds: MPA (query; docked four times in total across pipeline, self-lead and duplicate entries, all the same molecule); lead CHEMBL132070; mizoribine (CID 104762), docked as the parent nucleoside with the explicit caveat that its active species is the monophosphate, which was not docked; azathioprine (CID 2265), a thiopurine immunosuppressant included deliberately as wrong-mechanism control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise; MPA's four scores (−6.02, −6.00, −5.90, −5.73) span 0.29 kcal/mol, showing reproducibility, not accuracy. The receptor is one rigid ternary-complex conformation at 2.9 Å; the catalytic cycle (IMP binding, hydride transfer to NAD+, covalent intermediate hydrolysis, product release), the flap dynamics that create the MPA site, IMPDH1-versus-IMPDH2 selectivity, intracellular phosphorylation of mizoribine, and lymphocyte guanine-nucleotide depletion are all unmodelled. Because the box is centred on a dinucleotide centroid, it spans parts of both cofactor and substrate sites, which flattens score differences further. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL132070 | pipeline lead, similarity 0.75 | −6.51 | 318.4 | 3.29 | none |
| Mycophenolic acid | approved IMPDH inhibitor (same molecule, four docks) | −6.02 / −6.00 / −5.90 / −5.73 | 320.3 | 2.73 | none |
| Mizoribine | IMPDH inhibitor (parent; active form is monophosphate) | −5.75 | 259.2 | −2.70 | none |
| Azathioprine | thiopurine immunosuppressant (wrong mechanism) | −5.65 | 277.3 | 1.15 | none |
| Metformin | negative control | −4.20 | 129.2 | −1.24 | none |

The headline is the flatness. Every pharmacologically real compound in the table — approved inhibitor, close analogue lead, second class member, and wrong-mechanism control — scores between −5.65 and −6.51 kcal/mol, a total spread of 0.86 kcal/mol, smaller than the noise in a single score. Azathioprine at −5.65 sits inside the range MPA itself produced across four docks of the identical molecule, so by this protocol's own replicate yardstick the wrong-mechanism control is indistinguishable from the drug. Mizoribine's parent nucleoside scores −5.75, but that number describes the wrong chemical species: the monophosphate that actually inhibits IMPDH was not docked, and its score would not be comparable anyway. The lead CHEMBL132070, a genuine close analogue (similarity 0.75), leads MPA by about 0.5–0.8 kcal/mol, well within noise and consistent with its slightly higher lipophilicity. What docking does show is coarse separation from the small negative control metformin (−4.20), as expected from size alone. The honest claim template is: "CHEMBL132070 docked within noise of mycophenolic acid, mizoribine and azathioprine at 1B3O; IMPDH2 inhibition and IMPDH1 selectivity are untested."

## 4. Discussion

The reframe is that IMPDH2 exposes a different weakness from the kinase and receptor benchmarks in this series: not a control that wins, but a table in which nothing separates. The NAD site of a dehydrogenase is a polar, solvent-exposed, dinucleotide-shaped pocket; a 22.5 Å box centred on the dinucleotide centroid offers many shallow poses to many chemotypes, and Vina returns similar middling scores for all of them. The pharmacology that matters — uncompetitive binding to the enzyme–IMP complex, flap closure over MPA, IMPDH2 preference over IMPDH1, and selective guanine starvation of lymphocytes [1,2] — lives in kinetics and isoform differences that a single rigid structure cannot express. Two correctable pipeline choices also deserve naming. The lead list again returned the query drug as its own top lead at similarity 1.0, the second time today, which would have been reported as a top hit by any workflow that does not deduplicate against the query. And docking mizoribine parent instead of its monophosphate is a species error that a careful benchmark must either fix or flag, as done here. Neither correction rescues a ranking claim: with a wrong-mechanism control inside the drug's replicate range, this protocol at this centre has no demonstrated ability to rank IMPDH2 inhibitors. The lead is a real MPA analogue and a ChEMBL-recorded active, which is a reason to test it in an enzyme assay, not a reason to call it a candidate.

Testable hypotheses: (i) in a single-format IMPDH2 enzyme assay at saturating IMP, MPA inhibits uncompetitively while azathioprine does not inhibit at matched concentrations, separating what docking could not; (ii) CHEMBL132070 inhibits IMPDH2 no more potently than MPA and shows no IMPDH1 sparing beyond MPA's; (iii) mizoribine monophosphate, not parent, reproduces class inhibition, confirming the species caveat. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish an IMPDH2 NADH-formation assay with MPA and azathioprine controls; weeks 4–7, dose–response for the lead at varied IMP and NAD+ to test uncompetitive behaviour; weeks 8–10, IMPDH1 counter-screen and mizoribine-monophosphate comparison; weeks 11–12, write up with the wrong-mechanism control stated in the abstract. Only a selective IMPDH2 inhibitor earns further work.

## 5. Limitations

1. One rigid ternary-complex conformation (1B3O, 2.9 Å); catalytic cycle, flap dynamics and uncompetitive kinetics are unmodelled.
2. A wrong-mechanism thiopurine scored inside MPA's own replicate range; mechanistic specificity of this protocol is not demonstrated.
3. The box centred on a dinucleotide centroid spans cofactor and substrate sites, flattening score differences.
4. Mizoribine was docked as parent nucleoside; its active monophosphate was not docked, so its row describes the wrong species.
5. The pipeline returned MPA as its own top lead (CHEMBL866, similarity 1.0); deduplication against the query is not automatic.
6. IMPDH1-versus-IMPDH2 selectivity, the tolerability-relevant quantity, cannot be inferred from one structure.
7. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, selectivity, efficacy or safety.
8. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses IMPDH; that gap is named, not filled.

## 6. Conclusion

At an audited IMPDH2 NAD site, the approved inhibitor, its close analogue lead, a second class member and a wrong-mechanism control all dock within noise of each other. That flat table is the yardstick every claim from this protocol must clear. Docking is triage, not proof; the enzyme assay, with its IMPDH1 counter-screen, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to deduplicate lead lists against the query drug, to dock a wrong-mechanism control from the same therapeutic class under the same protocol, and to state the docked chemical species when a drug acts through an intracellular metabolite, so that parent-compound scores are never presented as active-species potency. **Reversal condition:** if independent audits show query deduplication, wrong-mechanism controls and species reporting are routine, the requirement can be retired. The principle is *hifz al-'aql* (protection of intellect) alongside *hifz al-nafs* (protection of life): transplant recipients, for whom mycophenolate's benefit is real and its gastrointestinal and infection risks are managed daily [1], are harmed by inflated lead claims that divert scarce laboratory resources. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for transplant policy, and no classical authority addressed IMPDH). Honest control reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Fulton B, Markham A. Mycophenolate mofetil: a review of its pharmacodynamic and pharmacokinetic properties and clinical efficacy in renal transplantation. *Drugs*. 1996. doi:10.2165/00003495-199651020-00007. PMID: 8808168.
2. Colby TD, Vanderveen K, Strickler MD, Markham GD, Goldstein BM. Crystal structure of human type II inosine monophosphate dehydrogenase: implications for ligand binding and drug design. *Proceedings of the National Academy of Sciences of the United States of America*. 1999. doi:10.1073/pnas.96.7.3531. PMID: 10097070.
3. RCSB Protein Data Bank. 1B3O: ternary complex of human type-II IMPDH with 6-Cl-IMP and selenazole adenine dinucleotide (2.9 Å). Accessed 26 December 2026.
4. UniProt P12268 (human IMPDH2); ChEMBL target CHEMBL2002 (single-protein component P12268) — verified live 26 December 2026.
5. PubChem compound records: mycophenolic acid CID 446541; mizoribine CID 104762; azathioprine CID 2265; metformin CID 4091. Accessed 26 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on the SAE NAD analogue with CPR substrate-analogue exclusion in 1B3O, are retained in the project workspace (`hidden_files/dock-HP-287-2026-12-26.json`, `dock-HP-287-2026-12-26-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
