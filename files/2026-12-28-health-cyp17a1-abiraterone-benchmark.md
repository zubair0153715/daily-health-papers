# The Same Drug Docked Twice, 0.68 Apart: Abiraterone, Ketoconazole and Pipeline Leads at CYP17A1 (3RUK)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 28 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Cytochrome P450 17A1 (CYP17A1) performs the 17alpha-hydroxylase and 17,20-lyase steps required for androgen biosynthesis, and abiraterone, given as its acetate prodrug, is an approved CYP17A1 inhibitor in castration-resistant prostate cancer. We asked whether a standard automated docking pipeline can benchmark CYP17A1 ligands against abiraterone. Identity audit passed: UniProt P05093 (human CYP17A1), ChEMBL CHEMBL3522 (single-protein component P05093). The pipeline's top lead, CHEMBL254328, has similarity 1.0 to abiraterone and identical molecular weight and logP: it is abiraterone itself, retrieved as its own lead. Docking at PDB 3RUK, the 2.6 Å human CYP17A1 complex with abiraterone, centred on co-crystallised abiraterone (AER, chain A) with the haem cofactor excluded from centre selection, gave CHEMBL271227 −10.63, the duplicate abiraterone −10.50, ketoconazole −10.14 as a non-selective CYP control with a PAINS alert, CHEMBL79829 −9.98, abiraterone from PubChem −9.82, CHEMBL5852196 −9.04 and metformin −4.68 kcal/mol. The same molecule docked from two sources differed by 0.68 kcal/mol, the receptor preparation strips the haem iron that abiraterone's pyridine coordinates, and every margin sits inside Vina's ±1–2 kcal/mol noise, so the table cannot rank potency or lyase selectivity. The claim would be refuted if a single-format CYP17A1 assay, with CYP21A2 counter-screen, reproduced the docked order.

**Keywords:** CYP17A1; abiraterone; ketoconazole; prostate cancer; androgen biosynthesis; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

Androgen biosynthesis requires CYP17A1 twice over: its 17alpha-hydroxylase activity makes 17alpha-hydroxypregnenolone and 17alpha-hydroxyprogesterone, and its 17,20-lyase activity cleaves them to the androgen precursors dehydroepiandrosterone and androstenedione. Prostate cancers that progress despite castration often remain androgen-driven, and abiraterone — administered as abiraterone acetate and deacetylated in vivo — blocks CYP17A1, lowering circulating androgens and improving survival in castration-resistant prostate cancer. The crystal structure of human CYP17A1 with abiraterone shows the steroid core packed against the I helix and the pyridine nitrogen coordinating the haem iron [1]. That haem coordination is the pharmacophore, and it is also the selectivity problem: abiraterone inhibits the hydroxylase as well as the lyase, disturbing mineralocorticoid balance, and off-target inhibition of CYP21A2 contributes to hypertension, hypokalemia and edema; analogue programmes have sought lyase-selective, CYP21A2-sparing inhibitors [2]. Ketoconazole, an antifungal that inhibits many CYP enzymes non-selectively, was used historically against prostate cancer for exactly this reason and makes a clean non-selective control: a specific CYP17A1 protocol should separate it from abiraterone. A docking pipeline that reports new CYP17A1 leads owes a benchmark against abiraterone, against ketoconazole, and against a negative control.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark CYP17A1 ligands against abiraterone well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure stripped of its haem; they cannot establish binding, hydroxylase versus lyase inhibition, CYP21A2 selectivity, androgen suppression, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 28 December 2026 plus the computation below. Every reference was verified against its RCSB or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing CYP17A1 or androgen biosynthesis; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 28 December 2026 with target "Steroid 17-alpha-hydroxylase/17,20 lyase (CYP17A1)" and query compound abiraterone (PubChem CID 132971). Identity audit passed. UniProt resolved to P05093, human CYP17A1. ChEMBL target CHEMBL3522 was verified live as the single-protein target "Steroid 17-alpha-hydroxylase/17,20 lyase", *Homo sapiens*, with sole component P05093. Forty-six bioactivities were retrieved and 26 leads ranked. The top lead, CHEMBL254328, has similarity 1.0 to the query, identical molecular weight (349.5) and logP (5.40), and a recorded IC50 of 2.0 nM: it is abiraterone itself, retrieved from ChEMBL as its own lead. The remaining top leads were CHEMBL271227 (similarity 0.712, recorded IC50 2.5 nM), CHEMBL79829 (0.627, IC50 2.5 nM) and CHEMBL5852196 (0.587, IC50 3.0 nM). Those recorded values are ChEMBL assay records, not measurements made here, and their assay formats — hydroxylase, lyase, or combined — were not re-audited. The pipeline's own docking at PDB 6WR1 (1.85 Å) gave the duplicate −10.82, CHEMBL79829 −10.48, CHEMBL271227 −10.38, abiraterone −9.97 and CHEMBL5852196 −9.38 kcal/mol.

### 2.3 Benchmark re-dock with non-selective control

Structure 3RUK is human CYP17A1 in complex with abiraterone at 2.6 Å [1]. HETATM audit: the file contains four chains, each with co-crystallised abiraterone (AER) and haem (HEM). The grid centre (27.83, −2.02, 32.32) is the chain-A AER centroid; the haem cofactor was excluded from centre selection — centring on haem would have benchmarked the cofactor, not the drug pocket. Compounds: the four pipeline leads above, including the duplicate; abiraterone (CID 132971) from PubChem, so the same molecule enters twice from two sources; ketoconazole (CID 47576), a non-selective CYP inhibitor included deliberately as control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; ketoconazole triggered one PAINS alert (anil_di_alk_C), reported, not hidden. The receptor preparation used here keeps protein atoms only, so the haem iron that abiraterone's pyridine coordinates [1] is absent from the docked receptor.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise, and Vina does not model haem-iron coordination, the interaction that defines this drug class. The receptor is one rigid conformation crystallised with abiraterone itself. Hydroxylase-versus-lyase selectivity, CYP21A2 and wider CYP selectivity, mineralocorticoid consequences, and androgen suppression are all unmodelled. No binding, enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL271227 | pipeline lead, similarity 0.712, recorded IC50 2.5 nM | −10.63 | 391.6 | 5.97 | none |
| CHEMBL254328 | pipeline lead, similarity 1.0 — abiraterone itself | −10.50 | 349.5 | 5.40 | none |
| Ketoconazole | non-selective CYP inhibitor (control) | −10.14 | 531.4 | 4.21 | anil_di_alk_C |
| CHEMBL79829 | pipeline lead, similarity 0.627, recorded IC50 2.5 nM | −9.98 | 351.5 | 5.48 | none |
| Abiraterone | CYP17A1 inhibitor (query, co-crystallised) | −9.82 | 349.5 | 5.40 | none |
| CHEMBL5852196 | pipeline lead, similarity 0.587, recorded IC50 3.0 nM | −9.04 | 380.6 | 4.68 | none |
| Metformin | negative control | −4.68 | 129.2 | −1.24 | none |

Three readings are honest and one is not. First, the duplicate is the calibration: abiraterone docked from its ChEMBL structure scored −10.50 and the same molecule docked from PubChem scored −9.82, a 0.68 kcal/mol spread for an identical compound in an identical protocol, before any chemistry is compared. Any lead margin smaller than that is representation noise, and every margin in this table is within Vina's ±1–2 kcal/mol band anyway. Second, the specificity test fails: ketoconazole, the non-selective CYP inhibitor, docks at −10.14, ahead of abiraterone and of two of the four leads, with a PAINS alert besides. A large lipophilic molecule (MW 531.4) finds a favourable pose in this hydrophobic steroid pocket whether or not it is selective, and the haem iron whose coordination distinguishes designed CYP17A1 inhibitors is absent from the receptor. Third, the coarse separation works only at the bottom: metformin scores −4.68 while every steroid-like or CYP-active compound scores between −9.04 and −10.63. The dishonest reading would be "CHEMBL271227 beats abiraterone by 0.81 kcal/mol and is therefore the better CYP17A1 drug." The recorded 2.5 nM IC50 is a reason to test that compound in hydroxylase and lyase assays; a margin barely larger than the same-drug duplicate spread, in a haem-free receptor, is not evidence of superiority or selectivity. The honest claim template is: "CHEMBL271227 docked within noise of abiraterone and ketoconazole at 3RUK; CYP17A1 inhibition, lyase selectivity and CYP21A2 sparing are untested here."

## 4. Discussion

The reframe is that this benchmark contains its own error bar, measured rather than assumed. Series papers usually quote Vina's ±1–2 kcal/mol noise from the literature; here the duplicate abiraterone rows measure a 0.68 kcal/mol spread from structure representation alone, in the same run, and the pipeline's second structure (6WR1) gave yet another pair of values for the same two entries (−10.82 and −9.97). A lead table that does not deduplicate the query drug will always "discover" the query drug as a top lead, and a reader shown only the ranked list would see CHEMBL254328 at −10.50 as a finding instead of a mirror. The ketoconazole row makes the complementary point about selectivity: CYP17A1 drug development since abiraterone has been a selectivity programme — lyase over hydroxylase, CYP17A1 over CYP21A2 [2] — and a protocol that ranks the archetypal non-selective CYP inhibitor second cannot measure the property the field is optimising. Removing the haem makes this worse, not better: pyridine–iron coordination is the designed interaction, and without iron the pocket rewards generic hydrophobic bulk, which ketoconazole has in excess. Two correctable choices follow. First, deduplicate leads against the query by structure identity before ranking, and report the duplicate score as the run's measured noise floor. Second, for haem enzymes, either retain the haem in the receptor or state in the abstract that the defining coordination interaction is unmodelled.

Testable hypotheses: (i) in single-format CYP17A1 hydroxylase and lyase assays, CHEMBL271227 and CHEMBL79829 inhibit at low nanomolar concentrations while ketoconazole is far weaker and non-selective across CYP21A2; (ii) none of the leads separates lyase from hydroxylase activity by more than abiraterone does; (iii) re-docking with haem retained reverses the ketoconazole-versus-abiraterone order. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish CYP17A1 activity assays with abiraterone and ketoconazole controls; weeks 4–7, dose–response for the distinct leads; weeks 8–10, CYP21A2 counter-screen; weeks 11–12, write up with the duplicate-drug noise floor and PAINS alert stated in the abstract. Only a lyase-selective, CYP21A2-sparing inhibitor earns further work.

## 5. Limitations

1. The pipeline's top lead is abiraterone itself (similarity 1.0); deduplication against the query is not performed by the pipeline and was done manually here.
2. The same molecule from two sources docked 0.68 kcal/mol apart at 3RUK and 0.85 apart at 6WR1; margins below this are representation noise.
3. The docked receptor lacks the haem iron that abiraterone's pyridine coordinates; the defining interaction of this drug class is unmodelled.
4. A non-selective CYP inhibitor, ketoconazole, outscored abiraterone and carries a PAINS alert; selectivity of this protocol is not demonstrated.
5. Recorded ChEMBL IC50 values (2.0–3.0 nM) come from source assays whose hydroxylase/lyase format was not re-audited here.
6. Leads are close abiraterone analogues (similarity 0.587–0.712) with logP up to 5.97; they are not novel chemotypes and must not be described as such.
7. Hydroxylase-versus-lyase selectivity, CYP21A2 sparing and mineralocorticoid consequences cannot be inferred from docking.
8. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, selectivity, efficacy or safety.
9. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses CYP17A1; that gap is named, not filled.

## 6. Conclusion

At an audited CYP17A1 centre, the pipeline's top lead was abiraterone itself, the same drug docked twice differed by 0.68 kcal/mol, and non-selective ketoconazole outscored abiraterone in a haem-free receptor. Those control rows are the yardstick every claim from this protocol must clear. Docking is triage, not proof; the hydroxylase and lyase assays, with counter-screens, decide.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to deduplicate ranked leads against the query compound by structure identity, to publish the duplicate or re-docked reference score as the run's measured noise floor, and to declare when receptor preparation removes a cofactor — haem, metal or NADPH — that the reference drug engages. **Reversal condition:** if independent audits show deduplication, noise-floor and cofactor reporting are routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): men with castration-resistant prostate cancer are harmed when mirror-image "leads" and sub-noise margins divert scarce laboratory resources from genuinely selective inhibitors. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for prostate-cancer policy, and no classical authority addressed CYP17A1). Honest deduplication and noise reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. DeVore NM, Scott EE. Structures of cytochrome P450 17A1 with prostate cancer drugs abiraterone and TOK-001. *Nature*. 2012;482:116-119. doi:10.1038/nature10743. PMID: 22266943. (Structure 3RUK, CYP17A1–abiraterone, 2.6 Å.)
2. Fehl C, Vogt CD, Yadav R, Li K, Scott EE, Aubé J. Structure-based design of inhibitors with improved selectivity for steroidogenic cytochrome P450 17A1 over cytochrome P450 21A2. *Journal of Medicinal Chemistry*. 2018;61:4946-4960. (Structure 6CHI.)
3. RCSB Protein Data Bank. 3RUK: Human cytochrome P450 CYP17A1 in complex with abiraterone (2.6 Å). Accessed 28 December 2026.
4. UniProt P05093 (human CYP17A1); ChEMBL target CHEMBL3522 (single-protein component P05093) — verified live 28 December 2026.
5. PubChem compound records: abiraterone CID 132971; ketoconazole CID 47576; metformin CID 4091. Accessed 28 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the duplicate-lead identification and the centre audit on chain-A AER with haem exclusion in 3RUK, are retained in the project workspace (`hidden_files/dock-HP-276-2026-12-28.json`, `health-papers-agent/extra-HP-276.json`) and are available from the author on request. No new experimental data were generated.
