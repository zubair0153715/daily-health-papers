# One Lead Out-Scores Fulvestrant by 0.68 kcal/mol, and the Top Pipeline Lead Is the Hormone Itself: An ESR1 Benchmark on 3ERT

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 31 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Estrogen receptor alpha (ESR1) drives most breast cancers, and fulvestrant treats advanced disease by binding, blocking and degrading the receptor. We asked whether a standard automated docking pipeline can benchmark ESR1 ligands against fulvestrant. Identity audit passed: UniProt P03372 (human estrogen receptor, 595 residues), ChEMBL target CHEMBL206 (estrogen receptor, Homo sapiens, single protein), 42 bioactivities retrieved. Benchmark docking used PDB 3ERT, the 1.9 Å human ESR1 ligand-binding domain in complex with 4-hydroxytamoxifen, centred on the co-crystallised ligand. Four pipeline leads docked at -8.29 to -10.95 kcal/mol; fulvestrant scored -10.27 and metformin -4.58 as negative control. The best lead, CHEMBL5959890 (-10.95, recorded EC50 0.037 nM), leads fulvestrant by only 0.68 kcal/mol, inside Vina's ±1-2 kcal/mol noise, so no beat is proven. The sharper finding is a ranking failure: the top-ranked pipeline lead was CHEMBL135, estradiol itself (similarity 0.443, recorded ED50 0.00456 nM), an agonist that a breast-cancer antagonist screen should exclude, not promote. Docking also cannot see fulvestrant's defining action, receptor degradation. The claim would be refuted if a single-format ESR1 binding and degradation assay showed CHEMBL5959890 separating from fulvestrant while estradiol was correctly classified as agonist by the same pipeline.

**Keywords:** estrogen receptor alpha; ESR1; fulvestrant; breast cancer; molecular docking; AutoDock Vina; ChEMBL; benchmark

---

## 1. Introduction

Estrogen receptor alpha is a ligand-dependent transcription factor and the primary driver in estrogen-receptor-positive breast cancer. Fulvestrant is a selective estrogen receptor degrader: it binds the receptor, blocks estrogen signalling and accelerates receptor degradation, reducing cellular ER alpha levels [1]. That mechanism matters for any computational benchmark, because a docking score measures fit into one pocket conformation; it does not measure antagonism, agonism, dimerisation blockade or degradation. The crystal structure used here, 3ERT, shows the ESR1 ligand-binding domain bound to 4-hydroxytamoxifen, where helix 12 occludes the coactivator groove [2]. A pipeline that ranks ligands by similarity and recorded potency without asking whether a ligand activates or blocks the receptor can therefore promote exactly the wrong molecule. This paper tests that failure mode directly.

**Hypothesis (falsifiable).** A standard automated docking pipeline can benchmark ESR1 ligands against fulvestrant well enough to prioritise antagonist or degrader candidates for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one antagonist-bound conformation; they cannot establish binding affinity, agonist or antagonist function, receptor degradation, anticancer activity or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 31 December 2026 plus the computation below. Every reference was verified against its PubMed or RCSB record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing estrogen receptors or breast-cancer endocrine therapy; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The pipeline was run on 31 December 2026 with target "Estrogen receptor alpha (ESR1)" and query compound fulvestrant. Identity audit passed. UniProt resolved to P03372, human estrogen receptor. ChEMBL target CHEMBL206 was verified as the single-protein target "Estrogen receptor", Homo sapiens. Forty-two bioactivities were retrieved, giving 26 ranked leads. The top four non-query leads were CHEMBL135 (similarity to fulvestrant 0.443, recorded ED50 0.00456 nM), CHEMBL6009034 (0.138, recorded IC50 0.05 nM), CHEMBL4759597 (0.148, recorded IC50 0.0631 nM) and CHEMBL5959890 (0.218, recorded EC50 0.037 nM). Those recorded values are ChEMBL assay records, not measurements made here, and their assay formats differ; ED50, IC50 and EC50 records are not head-to-head comparable. CHEMBL135 is estradiol, the endogenous agonist, identified by its molecular weight and record; its presence at rank one is reported, not removed.

### 2.3 Benchmark re-dock with controls

Structure 3ERT is the human ESR1 ligand-binding domain in complex with 4-hydroxytamoxifen at 1.9 Å [2]. HETATM audit: the only hetero group above the size threshold is 4-hydroxytamoxifen itself (OHT, chain A, 29 atoms); no cofactor, glycan, lipid or modified residue competed for centre selection. The grid centre (31.57, -1.59, 25.60) is the chain-A OHT centroid. Compounds: the four pipeline leads above; fulvestrant (PubChem CID 104741) as reference drug; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported, identical for every compound. RDKit PAINS (A/B/C) screening found no alerts in any docked compound, including fulvestrant.

### 2.4 Honesty limits

Vina scores carry roughly ±1-2 kcal/mol noise, larger than the headline gap in this table. The receptor is one rigid antagonist-bound conformation; helix-12 movement, coactivator recruitment, receptor degradation, ESR1 resistance mutations, metabolism and tissue selectivity are all unmodelled. No binding, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL5959890 | pipeline lead, similarity 0.218, recorded EC50 0.037 nM | -10.95 | 459.6 | 6.31 | none |
| Fulvestrant | reference drug (SERD) | -10.27 | 606.8 | 8.68 | none |
| CHEMBL6009034 | pipeline lead, similarity 0.138, recorded IC50 0.05 nM | -9.52 | 475.5 | 4.92 | none |
| CHEMBL135 (estradiol) | top pipeline lead, similarity 0.443, recorded ED50 0.00456 nM | -9.12 | 272.4 | 3.61 | none |
| CHEMBL4759597 | pipeline lead, similarity 0.148, recorded IC50 0.0631 nM | -8.29 | 505.6 | 4.93 | none |
| Metformin | negative control | -4.58 | 129.2 | -1.24 | none |

Three readings are honest and one is not. First, separation from the negative control works: every ESR1 ligand docks between -8.29 and -10.95, well clear of metformin at -4.58. Second, no lead beats fulvestrant beyond noise: the best margin is 0.68 kcal/mol, and fulvestrant itself is a large, lipophilic molecule (MW 606.8, logP 8.68) whose score partly reflects size. Third, the ranking failure is the real result: the pipeline's top lead is estradiol, the hormone the drug is meant to oppose, because similarity plus recorded potency does not encode functional direction. The dishonest reading would be "CHEMBL5959890 beats fulvestrant and is a breast-cancer candidate." The honest claim template is: "Four ESR1 ligands docked around fulvestrant at 3ERT with no proven beat, and the ranking promoted an agonist; function must be screened before docking."

## 4. Discussion

The reframe is that for nuclear receptors, binding is not the question; direction is. Agonists, antagonists and degraders all fit the same pocket, and fulvestrant's clinical value comes from what happens after binding: an unstable complex, blocked signalling and receptor loss [1]. A docking table cannot rank those outcomes, and a similarity-ranked lead list that includes the endogenous hormone shows the pipeline answering "what binds ESR1?" when the clinical question is "what shuts ESR1 down?" Two correctable choices follow. First, ESR1 screens should carry a functional-direction filter, excluding known agonists and separating binding records from transactivation records before ranking. Second, benchmark reports for degraders should state in the abstract that degradation was not modelled. Endocrine resistance, including ESR1 ligand-binding-domain mutations that emerge under therapy, is also invisible in this wild-type antagonist structure.

Testable hypotheses: (i) in a single-format ESR1 binding assay, CHEMBL5959890 does not separate from fulvestrant by the docked margin; (ii) in a transactivation assay, CHEMBL135 activates while the other leads do not, confirming the direction failure; (iii) in a degradation assay, fulvestrant reduces ER alpha protein and the leads, whatever their scores, mostly do not. An 8-12-week validation path for a university pharmacology laboratory: weeks 1-3, establish an ESR1 binding or reporter assay with estradiol and fulvestrant controls; weeks 4-7, dose-response for the leads in antagonist mode; weeks 8-10, ER alpha protein-level measurement for degradation; weeks 11-12, write up with the direction limit stated. Only a compound that blocks signalling and reduces receptor earns further work.

## 5. Limitations

1. One antagonist-bound ESR1 conformation (3ERT, 1.9 Å); agonist and degrader conformations and ESR1 resistance mutants were not modelled.
2. The best margin over fulvestrant is 0.68 kcal/mol, inside Vina ±1-2 kcal/mol noise; no beat is proven.
3. Recorded activities mix ED50, IC50 and EC50 formats from source assays that were not re-audited here.
4. The top pipeline lead is estradiol, an agonist; the lead list was not functionally filtered, by design of this audit.
5. Receptor degradation, coactivator recruitment, metabolism and tissue selectivity cannot be inferred from docking.
6. No laboratory data of any kind were generated; nothing here is evidence of binding, antagonism, degradation, anticancer efficacy or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses estrogen receptors; that gap is named, not filled.

## 6. Conclusion

At an audited ESR1 centre, four pipeline leads docked around fulvestrant with no proven beat, clear of the negative control but unrankable against a degrader whose action docking cannot see. The pipeline also promoted the hormone itself. Docking is triage, not proof; the functional assay, including degradation, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission. **Exact change:** require publicly funded computational endocrine-therapy reports to state functional direction (agonist, antagonist or degrader) for every ranked lead and to withdraw candidate claims when the reference drug acts by degradation that was not modelled. **Reversal condition:** if independent audits show direction-aware reporting is routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients are harmed when an agonist is sold as a candidate and scarce laboratory resources follow it. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for endocrine policy, and no classical authority addressed estrogen receptors). Honest direction reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. A Review of Fulvestrant in Breast Cancer. 2017;5(1):17-29. doi:10.1007/s40487-017-0046-2. PMID: 28680952.
2. Shiau AK, Barstad D, Loria PM, Cheng L, Kushner PJ, Agard DA, Greene GL. The structural basis of estrogen receptor/coactivator recognition and the antagonism of this interaction by tamoxifen. *Cell*. 1998;95:927-937. doi:10.1016/S0092-8674(00)81717-1. PMID: 9875847.
3. RCSB Protein Data Bank. 3ERT: Human estrogen receptor alpha ligand-binding domain in complex with 4-hydroxytamoxifen (1.9 Å). Accessed 31 December 2026.
4. UniProt P03372 (human estrogen receptor); ChEMBL target CHEMBL206 (estrogen receptor, Homo sapiens) — verified live 31 December 2026.
5. PubChem compound records: fulvestrant CID 104741; metformin CID 4091. Accessed 31 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on chain-A OHT in 3ERT, are retained in the project workspace (`hidden_files/dock-HP-274-2026-12-31.json`, `health-papers-agent/extra-HP-274.json`) and are available from the author on request. No new experimental data were generated.
