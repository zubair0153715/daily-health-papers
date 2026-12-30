# Finasteride Docks Against Its Own Adduct: Finasteride, Dutasteride and Pipeline Leads at Steroid 5-Alpha-Reductase 2 (7BW1)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 29 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Steroid 5-alpha-reductase 2 (SRD5A2) converts testosterone to dihydrotestosterone, and finasteride is an approved SRD5A2 inhibitor for benign prostatic hyperplasia whose inhibition involves an NADP-dihydrofinasteride adduct. We asked whether a standard automated docking pipeline can benchmark SRD5A2 ligands against finasteride. Identity audit passed: UniProt P31213 (human 3-oxo-5-alpha-steroid 4-dehydrogenase 2), ChEMBL CHEMBL1856 (same name, single protein). The benchmark used PDB 7BW1, the 2.8 Å human SRD5A2 structure with the NADP-dihydrofinasteride adduct (NDX, chain A), centred on that adduct, with lipid and sulfate residues excluded from centre selection. The pipeline's top lead, CHEMBL710, has similarity 1.0 to finasteride: it is finasteride itself, scoring −11.65 kcal/mol from the ChEMBL record against −10.87 from the PubChem record. Other leads scored −12.39 to −11.70, dutasteride −12.08, and metformin −5.11 as negative control. Because the grid centre is the whole cofactor-drug adduct and docking cannot model adduct formation, no lead can be ranked above finasteride or dutasteride within Vina's ±1–2 kcal/mol noise. The claim would be refuted if a single-format SRD5A2 enzyme assay with NADPH reproduced the docked order, with the leads separating clearly from both approved drugs.

**Keywords:** steroid 5-alpha-reductase 2; SRD5A2; finasteride; dutasteride; benign prostatic hyperplasia; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

Human steroid 5-alpha-reductase 2 (SRD5A2) is an integral membrane enzyme in steroid metabolism that catalyses the NADPH-dependent reduction of testosterone to dihydrotestosterone (DHT), the androgen that drives prostate growth. Finasteride and dutasteride are widely used SRD5A2 inhibitors for benign prostatic hyperplasia; finasteride is associated with an irreversible action on SRD5A2, and the crystal structure of human SRD5A2 at 2.8 Å revealed a seven-transmembrane topology with an intermediate adduct of finasteride and NADPH — NADP-dihydrofinasteride — in a largely enclosed binding cavity inside the membrane, with residues E57 and Y91 implicated in catalysis and finasteride inhibition [1]. That adduct is the pharmacology: finasteride is not simply a reversible occupant of a pocket, it is processed by the enzyme into a stable cofactor adduct. Standard docking knows none of this. It places finasteride, dutasteride or a lead into a rigid cavity whose centre, in this benchmark, is the centroid of the entire 75-atom adduct. A pipeline that reports new SRD5A2 leads therefore owes a benchmark against finasteride, against dutasteride, and against a negative control, with the adduct caveat stated wherever the scores are printed.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark SRD5A2 ligands against finasteride well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one adduct-bound membrane structure; they cannot establish enzyme inhibition, adduct formation, SRD5A1-versus-SRD5A2 selectivity, prostate effect, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 29 December 2026 plus the computation below. Every reference was verified against its RCSB or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing steroid 5-alpha-reductase or benign prostatic hyperplasia pharmacology; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 29 December 2026 with target "Steroid 5-alpha-reductase 2 (SRD5A2)" and query compound finasteride (PubChem CID 57363). Identity audit passed. UniProt resolved to P31213, human 3-oxo-5-alpha-steroid 4-dehydrogenase 2. ChEMBL target CHEMBL1856 was verified live as the single-protein target of the same name, *Homo sapiens*. Forty-eight bioactivities were retrieved and 25 leads ranked. The top lead was CHEMBL710 with similarity 1.0 to finasteride and a ChEMBL-recorded IC50 of 0.18 nM — similarity 1.0 with identical descriptors identifies it as finasteride itself, not a new lead. The next leads were CHEMBL322592 (0.705, IC50 0.1 nM), CHEMBL324210 (0.717, IC50 0.2 nM) and CHEMBL321617 (0.694, IC50 0.2 nM). Those recorded values are ChEMBL assay records, not measurements made here, and their assay formats were not re-audited. The pipeline's own docking at 7BW1 gave CHEMBL322592 −12.40, CHEMBL321617 −11.72, CHEMBL324210 −11.70, CHEMBL710 −11.60 and finasteride −10.86 kcal/mol, consistent with the benchmark below.

### 2.3 Benchmark re-dock with controls

Structure 7BW1 is the crystal structure of human steroid 5-alpha-reductase 2 in complex with finasteride at 2.8 Å, in which the modelled ligand is the NADP-dihydrofinasteride adduct [1]. HETATM audit: the file contains the adduct (NDX, chain A, 75 atoms), a monoolein lipid (OLC, chain A) and two sulfate ions (SO4, chain A). The grid centre (−30.88, 15.65, 36.45) is the NDX centroid; the lipid and sulfates were excluded from centre selection. This centre is a compromise and is stated as one: it is the centroid of cofactor plus drug together, so the 22.5 Å box covers both the NADPH site and the steroid site, and docked poses may occupy either. Compounds: the four pipeline leads above, including the finasteride duplicate; finasteride itself from PubChem (CID 57363); dutasteride (CID 6918296), the second approved 5-alpha-reductase inhibitor; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert. Dutasteride carries logP 6.58, well above the usual drug-like range, as expected for a steroid-site ligand in a membrane cavity.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise, and finasteride itself differs by 0.78 kcal/mol between its two structure records here. The receptor is one rigid membrane conformation crystallised with the finasteride adduct; the preparation does not retain NADPH as a separate cofactor, does not model the membrane, and cannot score hydride transfer or adduct formation — the actual mechanism of finasteride. SRD5A1/SRD5A3 selectivity, DHT suppression in prostate, and sexual or mood adverse effects are unmodelled. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL322592 | pipeline lead, similarity 0.705, recorded IC50 0.1 nM | −12.39 | 406.6 | 4.85 | none |
| Dutasteride | approved 5-alpha-reductase inhibitor | −12.08 | 528.5 | 6.58 | none |
| CHEMBL324210 | pipeline lead, similarity 0.717, recorded IC50 0.2 nM | −11.70 | 392.5 | 4.54 | none |
| CHEMBL321617 | pipeline lead, similarity 0.694, recorded IC50 0.2 nM | −11.70 | 410.5 | 4.68 | none |
| CHEMBL710 | pipeline "lead", similarity 1.0 — finasteride itself | −11.65 | 372.6 | 3.81 | none |
| Finasteride (PubChem record) | approved SRD5A2 inhibitor (query) | −10.87 | 372.6 | 3.81 | none |
| Metformin | negative control | −5.11 | 129.2 | −1.24 | none |

Three readings are honest and one is not. First, the coarse separation works emphatically: every steroid-site ligand docks between −10.87 and −12.39, while metformin scores −5.11, because the enclosed hydrophobic cavity rewards steroid-like molecules. Second, the top pipeline lead is again a duplicate: CHEMBL710 is finasteride, and the same compound from two records differs by 0.78 kcal/mol (−11.65 versus −10.87), which is larger than several margins in the table. Third, the genuine leads and dutasteride cluster within 0.69 kcal/mol of each other (−11.70 to −12.39), inside Vina noise, in a box centred on a cofactor-drug adduct that none of them can form in the simulation. The dishonest reading would be "CHEMBL322592 beats finasteride by 1.52 kcal/mol and dutasteride by 0.31, and is therefore the better BPH drug." The honest claim template is: "Recorded SRD5A2 ligands docked in the adduct cavity near dutasteride, while finasteride's own score moved 0.78 kcal/mol between records and its adduct mechanism is invisible to the protocol; enzyme inhibition is untested here."

## 4. Discussion

The reframe is that this table measures cavity fit, not inhibition. SRD5A2's enclosed membrane cavity is built for a steroid and a cofactor; any lipophilic steroid-like molecule placed in a box centred on their adduct will score strongly, which is why the whole table sits below −10.8 and the negative control sits at −5.11. Finasteride's clinical effect, however, comes from being processed into the NADP-dihydrofinasteride adduct — a chemical transformation, not a docking pose — and dutasteride's broader isoform coverage is likewise invisible here. The duplicate lead adds a second, independent caution: a similarity-1.0 "discovery" and a 0.78 kcal/mol record-to-record spread for the same drug. SRD5A2 development does not fail for lack of sub-nanomolar cavity binders — the recorded values here are 0.1–0.2 nM — it depends on isoform selectivity, prostate exposure, and tolerability over years of treatment for a benign condition. None of that is in this table. Two correctable choices contribute to the flat result. First, pipelines should deduplicate similarity-1.0 leads against the query and report them as the query. Second, adduct structures should be flagged wherever scores are printed, with the centre definition (whole adduct versus drug moiety) stated, because the box choice alone can move scores.

Testable hypotheses: (i) in a single-format SRD5A2 enzyme assay with NADPH and testosterone, the three genuine leads inhibit SRD5A2 but do not separate from dutasteride by the docked margins; (ii) finasteride shows time-dependent, effectively irreversible inhibition that the leads do not, confirming adduct formation docking cannot see; (iii) re-centring the box on the finasteride moiety alone, with NADPH retained, changes the lead order. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish an SRD5A2 activity assay measuring DHT formation with finasteride and dutasteride controls, including pre-incubation time courses; weeks 4–7, dose–response for the three genuine leads; weeks 8–10, SRD5A1 counter-screen; weeks 11–12, write up with the duplicate lead and adduct centre stated in the abstract. Only a selective SRD5A2 inhibitor earns further work.

## 5. Limitations

1. The top pipeline lead is finasteride itself (similarity 1.0); it is a duplicate, not a discovery.
2. Finasteride from two structure records differs by 0.78 kcal/mol, larger than several table margins.
3. The grid centre is the whole NADP-dihydrofinasteride adduct centroid; poses may occupy cofactor or steroid sites, and adduct formation is unscored.
4. One rigid membrane conformation (7BW1, 2.8 Å) without membrane or retained NADPH cofactor.
5. Raw Vina scores favour lipophilic steroid-like molecules in the enclosed cavity; dutasteride logP is 6.58.
6. Recorded ChEMBL values (0.1–0.2 nM) come from source assays whose formats were not re-audited here.
7. SRD5A1/SRD5A3 selectivity, prostate DHT suppression and long-term tolerability cannot be inferred from docking.
8. No laboratory data of any kind were generated; nothing here is evidence of enzyme inhibition, efficacy or safety.
9. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses SRD5A2; that gap is named, not filled.

## 6. Conclusion

At an audited SRD5A2 adduct centre, recorded ligands docked near dutasteride while the top lead was finasteride itself and finasteride's score moved 0.78 kcal/mol between records. Cavity fit is not inhibition, and the adduct mechanism is invisible to this protocol. Docking is triage, not proof; the enzyme assay, with its time course, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to deduplicate leads against the query compound, to state grid-centre definitions for adduct and cofactor structures, and to flag reference drugs whose mechanism involves chemical transformation by the target. **Reversal condition:** if independent audits show duplicate removal and centre-definition reporting are routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): men with benign prostatic hyperplasia, treated for years, are harmed when cavity-fit tables divert scarce laboratory resources from selective, tolerable inhibitors. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for urology policy, and no classical authority addressed SRD5A2). Honest centre and duplicate reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Xiao Q, Wang L, Supekar S, Shen T, Liu H, Ye F, Huang J, Fan H, Wei Z, Zhang C. Structure of human steroid 5α-reductase 2 with the anti-androgen drug finasteride. *Nat Commun*. 2020;11:5430. doi:10.1038/s41467-020-19249-z.
2. RCSB Protein Data Bank. 7BW1: Crystal structure of steroid 5-alpha-reductase 2 in complex with finasteride (2.8 Å). Accessed 29 December 2026.
3. UniProt P31213 (human 3-oxo-5-alpha-steroid 4-dehydrogenase 2); ChEMBL target CHEMBL1856 (same name) — verified live 29 December 2026.
4. PubChem compound records: finasteride CID 57363; dutasteride CID 6918296; metformin CID 4091. Accessed 29 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on chain-A NDX adduct with lipid/sulfate exclusion in 7BW1, are retained in the project workspace (`hidden_files/dock-HP-275-2026-12-29.json`, `health-papers-agent/extra-HP-275.json`) and are available from the author on request. No new experimental data were generated.
