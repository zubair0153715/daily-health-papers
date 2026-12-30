# The Prodrug Ties Its Active Metabolite: Teriflunomide, Leflunomide, Brequinar and Pipeline Leads at DHODH (4OQV)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 27 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Human dihydroorotate dehydrogenase (DHODH) catalyses a rate-limiting step in de novo pyrimidine synthesis, and its inhibitor teriflunomide is an approved oral therapy for relapsing multiple sclerosis. We asked whether a standard automated docking pipeline can benchmark DHODH ligands against teriflunomide. Identity audit passed: UniProt Q02127 (human DHODH), ChEMBL CHEMBL1966 (single-protein component Q02127). The benchmark used PDB 4OQV, the 1.23 Å human DHODH structure bound with the inhibitor DSM338, centred on the co-crystallised DSM338 (2V6, chain A), with the FMN cofactor and orotate excluded from centre selection. Docking gave pipeline lead CHEMBL5083643 −9.87 kcal/mol, teriflunomide −9.22 and −9.34 in duplicate, leflunomide −9.30, brequinar −9.10, leads CHEMBL5077700 −8.93, CHEMBL5590963 −8.03 and CHEMBL5171223 −7.21, and metformin −5.55 as negative control. Leflunomide is a prodrug whose activity requires conversion to teriflunomide, yet the two score identically, and all inhibitor scores sit within Vina's ±1–2 kcal/mol noise. The claim would be refuted if a single-format DHODH enzyme assay, without metabolic activation, reproduced the docked order with leflunomide as potent as teriflunomide.

**Keywords:** dihydroorotate dehydrogenase; teriflunomide; leflunomide; multiple sclerosis; molecular docking; AutoDock Vina; benchmark; prodrug

---

## 1. Introduction

Dihydroorotate dehydrogenase is a mitochondrial, FMN-dependent enzyme that oxidises dihydroorotate to orotate in the de novo pyrimidine biosynthesis pathway, coupling the reaction to the respiratory chain through ubiquinone. Rapidly dividing lymphocytes depend on de novo pyrimidine synthesis, so inhibiting DHODH is immunosuppressive in a targeted way. Teriflunomide, the active metabolite of leflunomide, inhibits DHODH and reduced relapse rates in relapsing multiple sclerosis in the TEMSO randomised trial [1]; it is an approved oral disease-modifying therapy. Leflunomide itself is a prodrug: its clinical activity in rheumatoid arthritis and its DHODH inhibition are attributed to teriflunomide formed by ring opening in vivo, so docking leflunomide as if it were the active species is a category error a benchmark should catch. Brequinar is an earlier experimental DHODH inhibitor from oncology development, and DHODH has since been identified as a ferroptosis defence vulnerability in cancer [2], widening interest in the target beyond autoimmunity. The structure used here, human DHODH bound with the triazolopyrimidine inhibitor DSM338 at 1.23 Å [3], shows the ubiquinone-channel inhibitor pocket that teriflunomide-class compounds occupy. A docking pipeline that reports new DHODH leads owes a benchmark against teriflunomide, against brequinar, and against leflunomide as the prodrug control that should score differently if the protocol could see metabolic activation — which, by construction, it cannot.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark DHODH ligands against teriflunomide well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, enzyme inhibition, prodrug conversion, lymphocyte suppression, multiple sclerosis efficacy, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 27 December 2026 plus the computation below. Every reference was verified against its Europe PMC, RCSB or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing dihydroorotate dehydrogenase, teriflunomide or multiple sclerosis; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 27 December 2026 with target "Dihydroorotate dehydrogenase (DHODH)" and query compound teriflunomide (PubChem CID 54684141). Identity audit passed. UniProt resolved to Q02127, human dihydroorotate dehydrogenase (quinone), mitochondrial. ChEMBL target CHEMBL1966 was verified live as the single-protein target "Dihydroorotate dehydrogenase (quinone), mitochondrial", *Homo sapiens*, with sole component Q02127. Forty-two bioactivities were retrieved and 26 leads ranked. The distinct leads docked were CHEMBL5077700 (similarity to teriflunomide 0.143, recorded IC50 0.179 nM), CHEMBL5083643 (0.159, recorded IC50 0.195 nM), CHEMBL5171223 (0.140, recorded IC50 0.3 nM) and CHEMBL5590963 (0.133, recorded IC50 0.2 nM). Audit note: the next lead, CHEMBL5180161, has identical connectivity, molecular weight and logP to CHEMBL5590963, differing only in specified stereochemistry, so the lead list again counts one chemotype twice. Recorded values are ChEMBL assay records, not measurements made here, and their assay formats were not re-audited. The leads are also much larger than teriflunomide (MW 479.5–534.9 versus 270.2) with logP up to 6.15, which matters for interpretation.

### 2.3 Benchmark re-dock with prodrug and class controls

Structure 4OQV is human DHODH bound with DSM338 at 1.23 Å [3]. HETATM audit: the file contains DSM338 (2V6, chain A), the FMN cofactor, orotate (ORO, the reaction product), acetate, glycerol, sulfate, sodium ions and waters. The grid centre (5.35, −35.83, −3.08) is the 2V6 centroid in the ubiquinone-channel inhibitor pocket; FMN is the catalytic cofactor and orotate sits in the substrate site, so both were excluded from centre selection — centring on either would have benchmarked the catalytic centre, not the inhibitor channel teriflunomide occupies. Compounds: teriflunomide (query, docked twice across pipeline and benchmark runs); the four pipeline leads above; leflunomide (CID 3899), the prodrug parent, included deliberately as the wrong-form control; brequinar (CID 57030), experimental DHODH inhibitor; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise; teriflunomide's duplicate scores (−9.22, −9.34) show reproducibility, not accuracy. The receptor is one rigid conformation crystallised with DSM338, a fluorinated triazolopyrimidine, so the channel shape may favour DSM338-like hydrophobic ligands — consistent with the large, lipophilic leads scoring well. The assay chemistry is unmodelled: ubiquinone competition, FMN redox state, membrane environment, and the lymphocyte pyrimidine dependence that makes DHODH inhibition therapeutic in multiple sclerosis [1] are all absent. Above all, prodrug activation is invisible: nothing in a docking score knows that leflunomide must be converted to teriflunomide before it inhibits DHODH. No binding, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL5083643 | pipeline lead, similarity 0.159, recorded IC50 0.195 nM | −9.87 | 485.8 | 6.15 | none |
| Teriflunomide | approved DHODH inhibitor (query, two docks) | −9.22 / −9.34 | 270.2 | 3.00 | none |
| Leflunomide | prodrug of teriflunomide (wrong-form control) | −9.30 | 270.2 | 3.25 | none |
| Brequinar | experimental DHODH inhibitor | −9.10 | 375.4 | 5.85 | none |
| CHEMBL5077700 | pipeline lead, similarity 0.143, recorded IC50 0.179 nM | −8.93 | 479.5 | 5.34 | none |
| CHEMBL5590963 | pipeline lead, similarity 0.133, recorded IC50 0.2 nM | −8.03 | 521.8 | 3.45 | none |
| CHEMBL5171223 | pipeline lead, similarity 0.140, recorded IC50 0.3 nM | −7.21 | 534.9 | 2.72 | none |
| Metformin | negative control | −5.55 | 129.2 | −1.24 | none |

The headline is the tie that should not happen. Leflunomide (−9.30) scores between teriflunomide's two duplicate docks (−9.22, −9.34): the prodrug and its active metabolite are indistinguishable to this protocol, although only one of them is the DHODH inhibitor in a patient. Any pipeline sentence of the form "leflunomide docks at −9.30, comparable to teriflunomide" would be technically true and pharmacologically false. The rest of the table is flat in the familiar way. The top lead CHEMBL5083643 (−9.87) leads teriflunomide by about 0.6 kcal/mol — well inside noise — while outweighing it by 216 Da with logP 6.15, so size and hydrophobicity in a ubiquinone channel explain the margin before binding does. Brequinar (−9.10), a genuine DHODH inhibitor, sits inside the same band. Two leads with recorded sub-nanomolar IC50 values (CHEMBL5590963, CHEMBL5171223) score −8.03 and −7.21, behind the approved drug, so recorded potency and docked score do not track each other here either. Metformin (−5.55) separates as expected. The honest claim template is: "CHEMBL5083643 docked within noise of teriflunomide, leflunomide and brequinar at 4OQV; DHODH inhibition and lymphocyte effects are untested here."

## 4. Discussion

The reframe is that chemical form is part of the assay, just as functional state was for the GPCR benchmark in this series. Prodrugs, active metabolites, salts and stereoisomers are different pharmacological objects, and a pipeline that treats a SMILES string as the drug will tie leflunomide with teriflunomide, count one chemotype twice when stereochemistry is specified differently, and quote recorded IC50 values whose assay formats it never checked. None of these failures appears in the score column; all of them appear in the audit. The underlying pharmacology is unforgiving about form: teriflunomide's benefit in relapsing multiple sclerosis [1] depends on sustained DHODH inhibition in lymphocytes, its risks include hepatotoxicity and teratogenicity, and its long half-life reflects enterohepatic recycling — none of which a channel-pocket score can see. The newer ferroptosis rationale for DHODH inhibition in cancer [2] raises the same demand from the other direction: a lead claimed for oncology must show DHODH-dependent ferroptosis in cells, not a −9.87 in a ubiquinone channel. Two correctable choices follow. First, label every docked compound's form — prodrug, active metabolite, salt — and refuse potency claims for the wrong form. Second, report molecular weight and logP beside every lead claim, because in a hydrophobic channel those descriptors predict score before binding does.

Testable hypotheses: (i) in a single-format DHODH enzyme assay without metabolic activation, teriflunomide and brequinar inhibit DHODH while leflunomide is substantially weaker, breaking the docked tie; (ii) CHEMBL5083643 inhibits DHODH no more potently than teriflunomide once its size and logP are accounted for; (iii) lymphocyte proliferation assays separate the leads by pyrimidine rescue in a way docking cannot. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish a DHODH enzyme assay with teriflunomide and brequinar controls; weeks 4–7, dose–response for the distinct leads plus leflunomide as wrong-form control; weeks 8–10, lymphocyte proliferation with uridine rescue; weeks 11–12, write up with the prodrug tie stated in the abstract. Only a DHODH inhibitor with cellular pyrimidine dependence earns further work.

## 5. Limitations

1. One rigid DHODH conformation (4OQV, 1.23 Å) crystallised with DSM338; channel bias toward hydrophobic ligands is possible and unquantified.
2. Leflunomide tied teriflunomide (−9.30 versus −9.22/−9.34); prodrug activation is invisible to this protocol.
3. Raw Vina scores favour large lipophilic molecules; the top lead outweighs teriflunomide by 216 Da with logP 6.15.
4. CHEMBL5590963 and CHEMBL5180161 are the same connectivity counted twice in the lead list.
5. Recorded ChEMBL IC50 values (0.179–0.3 nM) come from source assays whose formats were not re-audited here, and do not track docked score.
6. Pipeline leads have low similarity to teriflunomide (0.133–0.159); they are not teriflunomide analogues.
7. Ubiquinone competition, FMN redox state, lymphocyte selectivity, hepatotoxicity and teratogenicity cannot be inferred from docking.
8. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, efficacy or safety.
9. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses DHODH; that gap is named, not filled.

## 6. Conclusion

At an audited DHODH centre, the top lead, teriflunomide, its prodrug leflunomide and brequinar all dock within noise of each other, and the prodrug ties the active metabolite. Chemical form is the yardstick every claim from this protocol must clear. Docking is triage, not proof; the enzyme assay decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to label the chemical form docked (prodrug, active metabolite, salt, stereoisomer), to refuse potency claims for prodrug forms docked as if active, and to deduplicate leads by connectivity. **Reversal condition:** if independent audits show form labelling and connectivity deduplication are routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients with multiple sclerosis, for whom teriflunomide is an approved oral therapy [1], are harmed when form-blind docking tables divert scarce laboratory resources toward compounds whose activity was never tested in the right form. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for multiple sclerosis policy, and no classical authority addressed DHODH). Honest form reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. O'Connor P, Wolinsky JS, Confavreux C, Comi G, Kappos L, Olsson TP, et al. Randomized trial of oral teriflunomide for relapsing multiple sclerosis. *New England Journal of Medicine*. 2011. doi:10.1056/NEJMoa1014656. PMID: 21991951.
2. Mao C, Liu X, Zhang Y, Lei G, Yan Y, Lee H, et al. DHODH-mediated ferroptosis defence is a targetable vulnerability in cancer. *Nature*. 2021. doi:10.1038/s41586-021-03539-7. PMID: 33981038.
3. RCSB Protein Data Bank. 4OQV: High resolution crystal structure of human dihydroorotate dehydrogenase bound with DSM338 (1.23 Å). Accessed 27 December 2026.
4. UniProt Q02127 (human DHODH); ChEMBL target CHEMBL1966 (single-protein component Q02127) — verified live 27 December 2026.
5. PubChem compound records: teriflunomide CID 54684141; leflunomide CID 3899; brequinar CID 57030; metformin CID 4091. Accessed 27 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on 2V6 with FMN/orotate exclusion in 4OQV and the CHEMBL5590963/CHEMBL5180161 connectivity duplicate, are retained in the project workspace (`hidden_files/dock-HP-288-2026-12-27.json`, `health-papers-agent/extra-HP-288.json`) and are available from the author on request. No new experimental data were generated.
