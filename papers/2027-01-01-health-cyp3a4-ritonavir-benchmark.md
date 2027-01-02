# The Pipeline Docked the Wrong Enzyme: A CYP3A4 Benchmark Against Ritonavir After an Identity Audit Caught a Maltase-Glucoamylase Target

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 1 January 2027
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Cytochrome P450 3A4 (CYP3A4) metabolises a large share of prescribed drugs, and ritonavir is used clinically as a potent CYP3A4 inhibitor that raises plasma levels of co-administered drugs. We asked whether a standard automated docking pipeline can benchmark CYP3A4 ligands against ritonavir. The identity audit failed first: the pipeline resolved a non-reviewed UniProt entry (A0A499FJM4) and retrieved bioactivities for ChEMBL target CHEMBL2074, which is maltase-glucoamylase, not CYP3A4, so its 26 ranked leads were for the wrong enzyme and were discarded. The corrected target is UniProt P08684 (human CYP3A4, 503 residues) and ChEMBL CHEMBL340, verified by component accession. Benchmark docking used PDB 3NXU, the 2.0 Å human CYP3A4-ritonavir complex, centred on the co-crystallised ritonavir. Three corrected ChEMBL leads docked at -8.50 to -10.28 kcal/mol; ritonavir scored -8.74 and metformin -4.80 as negative control; a fourth lead failed to dock because its ChEMBL structure is a two-fragment salt. The best lead, CHEMBL3407558 (-10.28, recorded IC50 0.0503 nM), leads ritonavir by 1.54 kcal/mol, inside or near Vina's ±1-2 kcal/mol noise, so no beat is proven. Docking also strips the haem cofactor, so ritonavir's defining thiazole-haem iron coordination is not modelled. The claim would be refuted if a single-format CYP3A4 inhibition assay showed CHEMBL3407558 separating from ritonavir by the docked margin while the uncorrected pipeline leads showed no CYP3A4 activity.

**Keywords:** cytochrome P450 3A4; CYP3A4; ritonavir; drug-drug interactions; molecular docking; AutoDock Vina; ChEMBL; benchmark

---

## 1. Introduction

CYP3A4 is the major human drug-metabolising enzyme in liver and gut, and its inhibition is a routine clinical tool: ritonavir, an HIV protease inhibitor, potently inactivates CYP3A4 and is co-prescribed to raise plasma concentrations of other drugs oxidised by CYP3A4 [1]. That same potency makes CYP3A4 inhibition a drug-interaction hazard in polypharmacy, which is the Pakistan-burden angle of this topic: a patient on several medicines can be harmed by an inhibitor nobody flagged. A computational screen that ranks CYP3A4 ligands could help prioritise interaction testing, but only if the screen is actually aimed at CYP3A4. This paper reports what happened when a standard automated pipeline was pointed at CYP3A4, and what a corrected benchmark shows.

**Hypothesis (falsifiable).** A standard automated docking pipeline can benchmark CYP3A4 ligands against ritonavir well enough to prioritise compounds for experimental interaction testing. **Causal identification: association only.** Docking scores are computational associations with one inhibitor-bound conformation; they cannot establish inhibition potency, mechanism-based inactivation, drug-interaction magnitude or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 1 January 2027 plus the computation below. Every reference was verified against its PubMed or RCSB record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing cytochrome P450 enzymes or drug-drug interactions; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and identity audit

The pipeline was run on 1 January 2027 with target "Cytochrome P450 3A4 (CYP3A4)" and query compound ritonavir. The identity audit failed. UniProt resolved to A0A499FJM4, a non-reviewed entry, and the ChEMBL bioactivities retrieved (55 records, 26 ranked leads) were for target CHEMBL2074. Direct verification showed CHEMBL2074 is maltase-glucoamylase (Homo sapiens), a gut carbohydrate enzyme with no relation to CYP3A4. The pipeline leads were therefore discarded in full; none is reported as a CYP3A4 lead. The corrected identity was established by accession: reviewed UniProt P08684 is human CYP3A4 (503 residues), and the ChEMBL target whose component accession is P08684 is CHEMBL340, "Cytochrome P450 3A4", Homo sapiens, single protein. Corrected leads are the top recorded-potency CHEMBL340 activities: CHEMBL1819091 (recorded Ki 0.022 nM), CHEMBL1819089 (Ki 0.026 nM), CHEMBL3407558 (IC50 0.0503 nM) and CHEMBL3125537 (IC50 0.0962 nM). Those values are ChEMBL assay records, not measurements made here, and Ki and IC50 records from different assays are not head-to-head comparable.

### 2.3 Benchmark re-dock with controls

Structure 3NXU is the human CYP3A4-ritonavir complex at 2.0 Å; ritonavir fits the active-site cavity and binds the haem iron through its thiazole nitrogen [1]. HETATM audit: chains A and B each carry haem (HEM) and ritonavir (RIT, 50 atoms), plus DMSO solvent molecules; no glycan, lipid or modified residue competed for centre selection. The grid centre (36.69, -15.69, 29.69) is the chain-A ritonavir centroid. Compounds: the four corrected leads above; ritonavir (PubChem CID 392622) as reference drug; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported, identical for every compound. The receptor preparation keeps protein atoms only, so the haem cofactor is stripped before docking; haem-iron coordination is therefore not modelled, and this is stated wherever scores are interpreted. RDKit PAINS (A/B/C) screening found no alerts in any docked compound, including ritonavir.

### 2.4 Honesty limits

Vina scores carry roughly ±1-2 kcal/mol noise, comparable to the headline gap in this table. The receptor is one rigid inhibitor-bound conformation without haem, membrane, redox partner or substrate competition. Mechanism-based inactivation, time-dependent inhibition and gut-versus-liver exposure are all unmodelled. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL3407558 | corrected lead, recorded IC50 0.0503 nM | -10.28 | 729.7 | 7.78 | none |
| CHEMBL1819091 | corrected lead, recorded Ki 0.022 nM | -9.10 | 438.5 | 1.81 | none |
| Ritonavir | reference drug (CYP3A4 inhibitor) | -8.74 | 721.0 | 5.91 | none |
| CHEMBL3125537 | corrected lead, recorded IC50 0.0962 nM | -8.50 | 580.6 | 6.52 | none |
| CHEMBL1819089 | corrected lead, recorded Ki 0.026 nM | docking failed (two-fragment salt) | 446.9 | 1.45 | none |
| Metformin | negative control | -4.80 | 129.2 | -1.24 | none |

Three readings are honest and one is not. First, the identity failure is the main result: an unaudited pipeline run would have published 26 maltase-glucoamylase leads as a CYP3A4 paper, with plausible-looking scores. Second, after correction, separation from the negative control works: every docked CYP3A4 ligand scores between -8.50 and -10.28, well clear of metformin at -4.80. Third, no lead beats ritonavir beyond noise: the best margin is 1.54 kcal/mol, the best lead is a large lipophilic molecule (MW 729.7, logP 7.78) whose score partly reflects size, and ritonavir's own score is understated because its haem-iron bond was stripped from the receptor. The dishonest reading would be "CHEMBL3407558 beats ritonavir and is a stronger CYP3A4 inhibitor." The honest claim template is: "After an identity audit discarded a wrong-enzyme lead list, three corrected CYP3A4 ligands docked around ritonavir at 3NXU with no proven beat; an inhibition assay must decide."

## 4. Discussion

The reframe is that for drug-metabolising enzymes, target identity is not bookkeeping; it is the experiment. CYP3A4, maltase-glucoamylase and other gut and liver proteins sit in the same search space, and a name-based target lookup that returns the wrong ChEMBL target produces a complete, confident, wrong paper. Two correctable choices follow. First, every automated run should verify the ChEMBL target by component UniProt accession before retrieving activities, and fail loudly on mismatch. Second, benchmark reports for haem enzymes should state in the abstract whether the haem was present in the receptor; here it was not, so ritonavir is handicapped in its own benchmark. The corrected table still has triage value: it separates known CYP3A4 ligands from a negative control and gives a short list for assay, nothing more.

Testable hypotheses: (i) in a single-format CYP3A4 inhibition assay, CHEMBL3407558 does not separate from ritonavir by the docked margin; (ii) the discarded maltase-glucoamylase leads show no CYP3A4 inhibition at comparable concentrations, confirming the audit mattered; (iii) re-docking with haem retained improves ritonavir's relative rank. An 8-12-week validation path for a university pharmacology laboratory: weeks 1-3, establish a CYP3A4 activity assay (recombinant enzyme or microsomes) with ritonavir and metformin controls; weeks 4-7, dose-response for the corrected leads; weeks 8-10, test the discarded wrong-target leads as audit controls; weeks 11-12, write up with the identity limit stated. Only a compound that inhibits in vitro earns interaction-risk discussion.

## 5. Limitations

1. The pipeline's own lead list was for the wrong enzyme (CHEMBL2074, maltase-glucoamylase) and was discarded; only the corrected CHEMBL340 leads were docked.
2. One inhibitor-bound CYP3A4 conformation (3NXU, 2.0 Å) with haem stripped by receptor preparation; haem-iron coordination, membrane and redox partner were not modelled.
3. The best margin over ritonavir is 1.54 kcal/mol, inside or near Vina ±1-2 kcal/mol noise; no beat is proven.
4. Recorded activities mix Ki and IC50 formats from source assays that were not re-audited here; one lead (CHEMBL1819089) could not be docked because its ChEMBL structure is a two-fragment salt.
5. Mechanism-based inactivation and time-dependent inhibition cannot be inferred from docking.
6. No laboratory data of any kind were generated; nothing here is evidence of inhibition potency, drug-interaction risk or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses cytochrome P450 enzymes; that gap is named, not filled.

## 6. Conclusion

An identity audit caught an automated pipeline benchmarking the wrong enzyme, and the corrected CYP3A4 table shows three ligands docking around ritonavir with no proven beat, clear of the negative control but unrankable against a haem-binding inhibitor docked without haem. Docking is triage, not proof; the inhibition assay decides, and the accession check decides whether the paper is about the right protein at all.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission. **Exact change:** require publicly funded computational drug-interaction reports to state the verified UniProt accession and ChEMBL target ID for every ranked lead list, and to withdraw candidate claims when the target identity was not accession-verified. **Reversal condition:** if independent audits show accession-verified reporting is routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients are harmed when interaction warnings, or false reassurance, are built on the wrong enzyme. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for pharmacovigilance policy, and no classical authority addressed cytochrome P450 enzymes). Honest target identification is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Sevrioukova IF, Poulos TL. Structure and mechanism of the complex between cytochrome P4503A4 and ritonavir. *Proc Natl Acad Sci U S A*. 2010;107:18422-18427. doi:10.1073/pnas.1010693107. PMID: 20937904.
2. RCSB Protein Data Bank. 3NXU: Crystal structure of human cytochrome P4503A4 bound to an inhibitor ritonavir (2.0 Å). Accessed 1 January 2027.
3. UniProt P08684 (human cytochrome P450 3A4, reviewed); ChEMBL target CHEMBL340 (cytochrome P450 3A4, Homo sapiens) and CHEMBL2074 (maltase-glucoamylase, Homo sapiens) — verified live 1 January 2027.
4. PubChem compound records: ritonavir CID 392622; metformin CID 4091. Accessed 1 January 2027.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the failed-identity pipeline run and the centre audit on chain-A ritonavir in 3NXU, are retained in the project workspace (`hidden_files/dock-HP-312-2027-01-01.json`, `health-papers-agent/extra-HP-312.json`) and are available from the author on request. No new experimental data were generated.
