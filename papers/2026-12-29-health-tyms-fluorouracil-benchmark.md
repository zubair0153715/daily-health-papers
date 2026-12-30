# A Prodrug Scores Like the Negative Control: Fluorouracil, Raltitrexed and Pipeline Leads at Thymidylate Synthase (1HVY)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 29 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Fluorouracil is a backbone chemotherapy drug in colorectal cancer, but it is a prodrug: cells convert it to fluorodeoxyuridine monophosphate (FdUMP), which inhibits thymidylate synthase (TYMS). We asked whether a standard automated docking pipeline can benchmark TYMS ligands against fluorouracil. Identity audit passed: UniProt P04818 (human thymidylate synthase), ChEMBL CHEMBL1952 (thymidylate synthase, single protein). The benchmark used PDB 1HVY, the 1.90 Å human TYMS complex with dUMP and the antifolate raltitrexed, centred on raltitrexed (D16, chain A), with dUMP, beta-mercaptoethanol and modified cysteine residues excluded from centre selection. Docking gave pipeline leads CHEMBL3099582 −10.33, CHEMBL5289121 −10.31, CHEMBL5288172 −10.19 and CHEMBL168524 −9.97 kcal/mol, raltitrexed −9.47, fluorouracil itself −5.15, and metformin −4.97 as negative control. Fluorouracil scores almost like metformin because the docked molecule is not the active inhibitor; the direct inhibitor raltitrexed is the honest yardstick, and the leads sit within Vina's ±1–2 kcal/mol noise of it. The claim would be refuted if a single-format TYMS enzyme assay reproduced the docked order with fluorouracil itself, without metabolic activation, inhibiting TYMS as weakly as metformin while the leads separated clearly from raltitrexed.

**Keywords:** thymidylate synthase; TYMS; fluorouracil; raltitrexed; colorectal cancer; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

Thymidylate synthase catalyses the reductive methylation of deoxyuridine monophosphate (dUMP) to deoxythymidine monophosphate (dTMP), the sole de novo source of thymidylate for DNA replication and repair, which makes it a validated target in colorectal and other cancers [1]. Fluorouracil (5-FU) is a uracil analogue that cells convert intracellularly to active metabolites, including FdUMP, which binds the nucleotide site of TYMS and forms a stable ternary complex with the enzyme and 5,10-methylenetetrahydrofolate, blocking dTMP synthesis [1]. Raltitrexed is different: it is a direct antifolate inhibitor of TYMS, approved for clinical use in several European countries, and its complex with human TYMS and dUMP was determined at 1.9 Å in the closed conformation [2]. This distinction decides how a docking benchmark must be read. Docking fluorouracil itself into TYMS tests a molecule that is not the inhibitor; docking raltitrexed tests a molecule that is. A pipeline that reports new TYMS leads therefore owes both controls, plus a negative control that should score poorly if the protocol carries any specificity.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark thymidylate synthase ligands against fluorouracil well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one closed conformation; they cannot establish enzyme inhibition, ternary-complex formation, cellular activation, antitumour effect, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 29 December 2026 plus the computation below. Every reference was verified against its RCSB or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing thymidylate synthase or antifolate chemotherapy; the policy section therefore cites the classical principle only, and names this gap rather than filling it. An earlier paper in this series (21 December 2026) audited a mouse TYMS structure with raltitrexed; this paper is distinct, using the human structure and the fluorouracil prodrug question.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 29 December 2026 with target "Thymidylate synthase (TYMS)" and query compound fluorouracil (PubChem CID 3385). Identity audit passed. UniProt resolved to P04818, human thymidylate synthase. ChEMBL target CHEMBL1952 was verified live as the single-protein target "Thymidylate synthase", *Homo sapiens*. Fifty-five bioactivities were retrieved and 25 leads ranked. The top distinct leads were CHEMBL5288172 (similarity to fluorouracil 0.099, ChEMBL-recorded IC50 3.0 nM), CHEMBL168524 (0.072, Ki 6.0 nM), CHEMBL5289121 (0.104, IC50 3.0 nM) and CHEMBL3099582 (0.127, Ki 3.3 nM). The similarities are near 0.1 because fluorouracil is a very small query molecule; similarity ranking against it carries little information, and the leads are in practice selected by recorded potency. Those recorded values are ChEMBL assay records, not measurements made here, and their assay formats were not re-audited. The pipeline's own docking at PDB 3GH2 (1.75 Å) gave CHEMBL5288172 −7.76, CHEMBL5289121 −7.19, CHEMBL3099582 −6.84, CHEMBL168524 −6.33 and fluorouracil −4.53 kcal/mol — the same ordering pattern at weaker absolute scores.

### 2.3 Benchmark re-dock with controls

Structure 1HVY is human thymidylate synthase complexed with dUMP and raltitrexed at 1.90 Å, in the closed conformation with a covalent bond between catalytic Cys195 and dUMP in both subunits [2]. HETATM audit: the file contains raltitrexed (D16, chains A–D, 32 atoms each), dUMP (UMP, chains A–D), beta-mercaptoethanol (BME) and S,S-(2-hydroxyethyl)thiocysteine modified residues (CME). The grid centre (0.40, 12.39, 17.77) is the chain-A D16 centroid; dUMP, BME and CME were excluded from centre selection. Compounds: the four pipeline leads above; fluorouracil (CID 3385), the prodrug query; raltitrexed (CID 135400182), the direct co-crystallised inhibitor; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid closed conformation crystallised with raltitrexed and covalently bound dUMP, so the folate pocket shape may favour raltitrexed-like poses, and the preparation does not model the ternary complex with 5,10-methylenetetrahydrofolate that makes FdUMP potent. Fluorouracil activation, dihydropyrimidine dehydrogenase catabolism, RNA incorporation, TYMS expression level and resistance are all unmodelled. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL3099582 | pipeline lead, similarity 0.127, recorded Ki 3.3 nM | −10.33 | 358.4 | 4.29 | none |
| CHEMBL5289121 | pipeline lead, similarity 0.104, recorded IC50 3.0 nM | −10.31 | 430.5 | 4.46 | none |
| CHEMBL5288172 | pipeline lead, similarity 0.099, recorded IC50 3.0 nM | −10.19 | 474.5 | 3.39 | none |
| CHEMBL168524 | pipeline lead, similarity 0.072, recorded Ki 6.0 nM | −9.97 | 427.5 | 2.12 | none |
| Raltitrexed | direct antifolate TYMS inhibitor (co-crystal ligand) | −9.47 | 458.5 | 1.98 | none |
| Fluorouracil | prodrug query (active metabolite is FdUMP) | −5.15 | 130.1 | −0.80 | none |
| Metformin | negative control | −4.97 | 129.2 | −1.24 | none |

Three readings are honest and one is not. First, the direct-inhibitor separation works: raltitrexed and all four leads dock between −9.47 and −10.33, well clear of metformin at −4.97. Second, fluorouracil scores −5.15, almost identical to the negative control, and that is the correct result for the wrong molecule: the docked species is the prodrug, not FdUMP, so a naive "leads beat fluorouracil by 5 kcal/mol" claim would be meaningless. Third, the leads' margin over raltitrexed (0.50–0.86 kcal/mol) is inside Vina noise, and the same compounds scored about 3 kcal/mol weaker at a second structure (3GH2), so absolute scores are structure-dependent. The dishonest reading would be "CHEMBL3099582 is a better colorectal cancer drug than fluorouracil because it docks 5.18 kcal/mol stronger." The honest claim template is: "Four recorded TYMS ligands docked near raltitrexed at 1HVY, while fluorouracil itself docked like the negative control, as expected for a prodrug; enzyme inhibition is untested here."

## 4. Discussion

The reframe is that fluorouracil's weak score validates the benchmark rather than embarrassing it. A protocol that gave fluorouracil a strong TYMS score would be inventing binding for a molecule whose pharmacology requires metabolic activation; a protocol that places it beside metformin, while placing the direct inhibitor raltitrexed and four recorded nanomolar ligands near −10, is behaving as the chemistry says it should. The useful comparison is therefore leads versus raltitrexed, and there the result is a tie within noise. That tie is still informative for triage: the leads are plausible folate-site binders worth an enzyme assay, no more. TYMS drug development does not fail for lack of nanomolar enzyme inhibitors — the recorded values here are already 3–6 nM — it is limited by selectivity over normal tissue, folate transport and polyglutamation, TYMS amplification as a resistance mechanism, and toxicity. None of those is visible in this table. Two correctable choices contribute to the flat result. First, prodrug queries should always be benchmarked with their active metabolite or a direct inhibitor as the yardstick, never alone. Second, similarity ranking against a tiny query such as fluorouracil (similarities 0.07–0.13) should be reported as uninformative, so readers do not mistake potency-selected leads for similarity-selected ones.

Testable hypotheses: (i) in a single-format TYMS enzyme assay with dUMP and folate cofactor, the four leads inhibit TYMS in the nanomolar-to-micromolar range but do not separate from raltitrexed by the docked margin; (ii) fluorouracil itself shows no direct TYMS inhibition in the same cell-free assay, while FdUMP does; (iii) lead potency collapses or shifts when folate cofactor concentration changes, showing ternary-complex dependence docking cannot see. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish a spectrophotometric TYMS assay with raltitrexed and FdUMP controls; weeks 4–7, dose–response for the four leads; weeks 8–10, fluorouracil-versus-FdUMP control pair and folate-dependence checks; weeks 11–12, write up with the prodrug control stated in the abstract. Only a direct TYMS inhibitor with a selectivity argument earns further work.

## 5. Limitations

1. One rigid closed TYMS conformation (1HVY, 1.90 Å) crystallised with raltitrexed and covalent dUMP; pocket bias toward antifolate poses is possible.
2. Fluorouracil is a prodrug; its docked score does not measure FdUMP binding or ternary-complex stability.
3. Lead margins over raltitrexed (0.50–0.86 kcal/mol) are inside Vina ±1–2 kcal/mol noise.
4. The same compounds scored about 3 kcal/mol weaker at 3GH2; absolute scores are structure-dependent.
5. Similarity to the tiny fluorouracil query is 0.07–0.13 and carries little ranking information.
6. Recorded ChEMBL values (3.0–6.0 nM) come from source assays whose formats were not re-audited here.
7. Folate transport, polyglutamation, TYMS amplification, DPD catabolism and toxicity cannot be inferred from docking.
8. No laboratory data of any kind were generated; nothing here is evidence of enzyme inhibition, efficacy or safety.
9. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses thymidylate synthase; that gap is named, not filled.

## 6. Conclusion

At an audited human TYMS centre, four recorded ligands docked near raltitrexed while fluorouracil itself docked like the negative control, exactly as prodrug chemistry predicts. Raltitrexed, not fluorouracil, is the yardstick. Docking is triage, not proof; the enzyme assay, with its FdUMP control, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to state whether the reference drug is a prodrug, and where it is, to benchmark against its active metabolite or a direct inhibitor of the same target under the same protocol. **Reversal condition:** if independent audits show prodrug-aware benchmarking is routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients with colorectal cancer are harmed when meaningless prodrug comparisons divert scarce laboratory resources from direct, testable inhibitors. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for chemotherapy policy, and no classical authority addressed thymidylate synthase). Honest yardstick reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Longley DB, Harkin DP, Johnston PG. 5-Fluorouracil: mechanisms of action and clinical strategies. *Nat Rev Cancer*. 2003;3:330-338. doi:10.1038/nrc1074. PMID: 12724731.
2. Phan J, Koli S, Minor W, Dunlap RB, Berger SH, Lebioda L. Human thymidylate synthase is in the closed conformation when complexed with dUMP and raltitrexed, an antifolate drug. *Biochemistry*. 2001;40:1897-1902. doi:10.1021/bi002413i. PMID: 11329255.
3. RCSB Protein Data Bank. 1HVY: Human thymidylate synthase complexed with dUMP and raltitrexed (1.90 Å). Accessed 29 December 2026.
4. UniProt P04818 (human thymidylate synthase); ChEMBL target CHEMBL1952 (thymidylate synthase) — verified live 29 December 2026.
5. PubChem compound records: fluorouracil CID 3385; raltitrexed CID 135400182; metformin CID 4091. Accessed 29 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on chain-A D16 with dUMP/BME/CME exclusion in 1HVY, are retained in the project workspace (`hidden_files/dock-HP-286-2026-12-29.json`, `health-papers-agent/extra-HP-286.json`) and are available from the author on request. No new experimental data were generated.
