# The Leads Beat Terbinafine on the Wrong Species' Enzyme: A Human Squalene Epoxidase Benchmark for a Fungal-Drug Topic

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 1 January 2027
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Squalene epoxidase (SQLE) catalyses a rate-limiting step in sterol synthesis, and terbinafine treats dermatophyte skin and nail infections by inhibiting the fungal enzyme. We asked whether a standard automated docking pipeline can benchmark SQLE ligands against terbinafine. Identity audit passed at the name level (UniProt Q14534, human SQLE; ChEMBL CHEMBL3592, squalene monooxygenase, Homo sapiens), but that is the first problem: the topic is fungal infection, while every structure and lead available to the pipeline is human SQLE, a cholesterol-pathway and cancer target. The pipeline also retrieved zero bioactivities although CHEMBL3592 has 67 recorded activities with pChEMBL values, leaving only the query compound as its own lead list. The corrected benchmark used PDB 6C6N, the 2.3 Å human SQLE catalytic domain with FAD and an inhibitor, centred on the co-crystallised inhibitor. Four corrected ChEMBL leads docked at -11.57 to -12.66 kcal/mol; terbinafine scored -9.90 and metformin -4.68 as negative control. The best lead, CHEMBL15929 (-12.66, recorded IC50 20.0 nM), leads terbinafine by 2.76 kcal/mol on the human enzyme, but that margin says nothing about dermatophyte killing, because terbinafine's clinical target is fungal SQLE and human SQLE inhibition is a safety question, not an efficacy one. The claim would be refuted if fungal SQLE and dermatophyte growth assays showed the leads separating from terbinafine while human SQLE inhibition was absent.

**Keywords:** squalene epoxidase; SQLE; terbinafine; dermatophyte; molecular docking; AutoDock Vina; ChEMBL; benchmark

---

## 1. Introduction

Squalene epoxidase (squalene monooxygenase, SQLE) converts squalene to 2,3-oxidosqualene in sterol biosynthesis. Terbinafine, an allylamine antifungal, inhibits fungal SQLE, depleting ergosterol and accumulating squalene in dermatophytes, which is why it treats tinea and onychomycosis. Human SQLE sits in the cholesterol pathway and is studied as a cancer target; the human catalytic-domain structure 6C6N, with FAD and a bound inhibitor, was determined to explain human SQLE inhibition [1]. A benchmark that docks human-SQLE leads against terbinafine therefore mixes two different questions: antifungal efficacy (fungal enzyme) and human off-target or cholesterol-pathway inhibition (human enzyme). This paper separates them.

**Hypothesis (falsifiable).** A standard automated docking pipeline can benchmark SQLE ligands against terbinafine well enough to prioritise antifungal candidates for experimental testing. **Causal identification: association only.** Docking scores are computational associations with the human enzyme conformation; they cannot establish fungal SQLE inhibition, dermatophyte killing, human cholesterol effects or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 1 January 2027 plus the computation below. Every reference was verified against its PubMed or RCSB record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing squalene epoxidase or terbinafine; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The pipeline was run on 1 January 2027 with target "Squalene epoxidase (SQLE)" and query compound terbinafine. Name-level identity audit passed for the human enzyme: UniProt Q14534, human SQLE; ChEMBL target CHEMBL3592, "Squalene monooxygenase", Homo sapiens, single protein. Two problems followed. First, species mismatch: the topic is dermatophyte infection, but the retrieved target, structure and leads are all human SQLE; no fungal SQLE structure or activity set entered the run. Second, bioactivity retrieval returned zero records and the lead list contained only the query compound, although a direct ChEMBL query on 1 January 2027 returned 67 CHEMBL3592 activities with pChEMBL values. Corrected leads are the top recorded-potency CHEMBL3592 activities: CHEMBL15929 (recorded IC50 20.0 nM), CHEMBL27885 (IC50 20.0 nM), CHEMBL108692 (IC50 30.0 nM) and CHEMBL107546 (IC50 30.0 nM). Those values are ChEMBL assay records against human SQLE, not measurements made here.

### 2.3 Benchmark re-dock with controls

Structure 6C6N is the human SQLE catalytic domain with FAD and inhibitor Cmpd-4 at 2.3 Å [1]. HETATM audit: each chain carries FAD (53 atoms) and the inhibitor (EKV, 32 atoms), plus detergent-like CPS molecules, glycerol and sulfate; the centre was placed on the inhibitor, not on FAD or detergent. The grid centre (-20.22, 74.11, 55.27) is the chain-A EKV centroid, matching the pipeline's auto-picked centre. Compounds: the four corrected leads above; terbinafine (PubChem CID 1549008) as reference drug; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported, identical for every compound. The receptor preparation keeps protein atoms only, so FAD, detergent and solvent are stripped before docking. RDKit PAINS (A/B/C) screening found no alerts in any docked compound, including terbinafine.

### 2.4 Honesty limits

Vina scores carry roughly ±1-2 kcal/mol noise. The receptor is the human, not fungal, enzyme in one rigid conformation without FAD or membrane context; SQLE is membrane-associated in cells. Human-enzyme scores cannot rank antifungal efficacy, and strong human SQLE binding by an antifungal candidate would be a safety flag. No enzyme, fungal-growth, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL15929 | corrected lead, recorded IC50 20.0 nM (human SQLE) | -12.66 | 444.7 | 5.52 | none |
| CHEMBL108692 | corrected lead, recorded IC50 30.0 nM (human SQLE) | -12.36 | 433.7 | 5.96 | none |
| CHEMBL107546 | corrected lead, recorded IC50 30.0 nM (human SQLE) | -12.01 | 444.7 | 5.52 | none |
| CHEMBL27885 | corrected lead, recorded IC50 20.0 nM (human SQLE) | -11.57 | 449.7 | 7.48 | none |
| Terbinafine | reference drug (fungal SQLE inhibitor) | -9.90 | 291.4 | 4.88 | none |
| Metformin | negative control | -4.68 | 129.2 | -1.24 | none |

Three readings are honest and one is not. First, on the human enzyme the table separates cleanly: leads dock at -11.57 to -12.66, terbinafine at -9.90, metformin at -4.68, and the best margin over terbinafine is 2.76 kcal/mol, above the usual Vina noise band. Second, that margin answers the wrong clinical question: these leads were selected for human SQLE potency, so beating a fungal drug on the human enzyme is expected and carries no antifungal meaning; if anything, potent human SQLE inhibition is what an antifungal should avoid. Third, the leads are highly lipophilic (logP 5.52-7.48), so part of their score is size and hydrophobicity in a greasy sterol pocket. The dishonest reading would be "CHEMBL15929 beats terbinafine and is a dermatophyte candidate." The honest claim template is: "Four human-SQLE ligands out-dock terbinafine on human SQLE at 6C6N; fungal SQLE and dermatophyte assays must decide any antifungal claim, and human SQLE inhibition must be counted as a safety signal."

## 4. Discussion

The reframe is that species is part of target identity. "SQLE" in a human database and "SQLE" in a dermatophyte are homologues with different drug sensitivities; terbinafine's clinical selectivity comes precisely from that difference. A pipeline that resolves a fungal topic to the human enzyme, retrieves no activities, and docks the query drug alone has not failed loudly enough. Two correctable choices follow. First, state species in the target string and verify it in UniProt and ChEMBL before retrieval; a human target for a fungal topic should stop the run or relabel the paper. Second, for anti-infective topics, report the human homologue score as a selectivity counter-screen, where a strong score is bad news, not a win. Read that way, this table is still useful: it warns that all four leads bind human SQLE strongly in silico.

Testable hypotheses: (i) in fungal SQLE or dermatophyte growth assays, terbinafine separates from the leads despite the human-enzyme table; (ii) the leads inhibit human SQLE in vitro at concentrations consistent with their recorded IC50 values, confirming the safety flag; (iii) species-verified target resolution prevents human-enzyme benchmarks for fungal topics. An 8-12-week validation path for a university pharmacology laboratory: weeks 1-3, establish dermatophyte growth inhibition testing with terbinafine and metformin controls; weeks 4-7, dose-response for the leads against dermatophyte isolates; weeks 8-10, human SQLE counter-screen or cholesterol-pathway readout; weeks 11-12, write up with the species limit stated. Only a compound that kills dermatophytes without potent human SQLE inhibition earns further work.

## 5. Limitations

1. Human, not fungal, SQLE throughout: target, structure (6C6N, 2.3 Å) and leads are human; no dermatophyte enzyme was modelled.
2. The pipeline retrieved zero bioactivities for a target with 67 recorded activities; leads were corrected manually.
3. FAD, detergent and membrane context stripped or absent; one rigid catalytic-domain conformation.
4. The best margin over terbinafine (2.76 kcal/mol) is on the human enzyme and has no antifungal interpretation; leads are highly lipophilic (logP up to 7.48).
5. Recorded IC50 values are human-SQLE assay records that were not re-audited here.
6. No laboratory data of any kind were generated; nothing here is evidence of antifungal efficacy, human cholesterol effects or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses squalene epoxidase; that gap is named, not filled.

## 6. Conclusion

At an audited human SQLE centre, four human-SQLE leads out-docked terbinafine by up to 2.76 kcal/mol, clear of the negative control, but on the wrong species' enzyme for a dermatophyte topic, where strong human binding is a safety flag rather than a win. Docking is triage, not proof; the fungal assay decides efficacy, and species-verified target identity decides whether the benchmark was about the right organism.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission. **Exact change:** require publicly funded computational anti-infective reports to state target species and human-homologue counter-screen results for every ranked lead list, and to withdraw candidate claims when the docked enzyme is human and the topic is fungal. **Reversal condition:** if independent audits show species-verified reporting is routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients are harmed when antifungal resources chase human-enzyme scores, or when human off-target binding is sold as efficacy. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for antifungal policy, and no classical authority addressed squalene epoxidase). Honest species reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Padyana AK, Gross S, Jin L, et al. Structure and inhibition mechanism of the catalytic domain of human squalene epoxidase. *Nat Commun*. 2019. doi:10.1038/s41467-018-07928-x. PMID: 30626872.
2. RCSB Protein Data Bank. 6C6N: Human squalene epoxidase (SQLE, squalene monooxygenase) structure with FAD and Cmpd-4 (2.3 Å). Accessed 1 January 2027.
3. UniProt Q14534 (human squalene monooxygenase); ChEMBL target CHEMBL3592 (squalene monooxygenase, Homo sapiens) — verified live 1 January 2027.
4. PubChem compound records: terbinafine CID 1549008; metformin CID 4091. Accessed 1 January 2027.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the failed retrieval and the centre audit on chain-A EKV in 6C6N, are retained in the project workspace (`hidden_files/dock-HP-311-2027-01-01.json`, `health-papers-agent/extra-HP-311.json`) and are available from the author on request. No new experimental data were generated.
