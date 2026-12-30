# A 340-Fold Potency Range Docks as a Tie: Rifampicin and Pipeline Leads at M. tuberculosis RNA Polymerase (5UHB)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 30 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Rifampicin is a cornerstone of tuberculosis treatment; it binds the beta subunit (RpoB) of Mycobacterium tuberculosis RNA polymerase, and rpoB mutations are the classic route to rifampicin resistance. We asked whether a standard automated docking pipeline can benchmark RpoB ligands against rifampicin. Identity audit passed: UniProt P9WGY9 (M. tuberculosis DNA-directed RNA polymerase subunit beta, H37Rv), ChEMBL CHEMBL2006 (DNA-directed RNA polymerase subunit beta, M. tuberculosis, single protein), but only seven bioactivities were retrieved. The benchmark used PDB 5UHB, the 4.29 Å M. tuberculosis transcription initiation complex with rifampin, centred on rifampin (RFP, chain C). Because rifamycin macrocycles did not finish one ligand in over 17 minutes at the series-standard exhaustiveness 8, exhaustiveness 4 was used for every compound, stated here as a protocol deviation. Docking gave leads CHEMBL1911287 −7.57, CHEMBL1909658 −7.56, CHEMBL1911298 −7.42 and CHEMBL1911306 −7.37 kcal/mol, rifampicin −7.36, and metformin −4.35 as negative control. The leads' recorded IC50 values span 13 to 4,400 nM, yet all five rifamycins dock within 0.21 kcal/mol: the score cannot rank this series, and it says nothing about resistant RpoB. The claim would be refuted if a single-format M. tuberculosis RNA polymerase assay reproduced the docked order across this 340-fold recorded potency range.

**Keywords:** Mycobacterium tuberculosis; RpoB; rifampicin; RNA polymerase; drug-resistant tuberculosis; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

Rifampicin kills Mycobacterium tuberculosis by binding the beta subunit of bacterial RNA polymerase (RpoB) and blocking transcript elongation, which is why it anchors first-line tuberculosis regimens and why mutations in rpoB are the standard molecular marker of rifampicin resistance [1]. The structural basis of M. tuberculosis transcription and its inhibition was established with transcription initiation complexes, including the rifampin complex used here, showing exactly where rifampin sits in the polymerase [1]. For drug-resistant tuberculosis, the clinically decisive question is not whether a rifamycin docks into wild-type RpoB — the class was built for that pocket — but whether it retains activity against the mutant polymerases that patients actually carry, and whether it can be combined safely with the rest of a regimen. A docking benchmark against wild-type rifampicin therefore has to be read narrowly, and this paper tests how narrow: it asks whether the score can even rank rifamycins against each other on the wild-type target.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark M. tuberculosis RpoB ligands against rifampicin well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one wild-type transcription complex conformation; they cannot establish polymerase inhibition, antibacterial activity, activity against resistant mutants, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 30 December 2026 plus the computation below. Every reference was verified against its PubMed or RCSB record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing tuberculosis chemotherapy or RNA polymerase; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The pipeline was run on 30 December 2026 with target "Mycobacterium tuberculosis RNA polymerase beta subunit (RpoB)" and query compound rifampicin (PubChem CID 135398735). Identity audit passed. UniProt resolved to P9WGY9, DNA-directed RNA polymerase subunit beta of M. tuberculosis H37Rv. ChEMBL target CHEMBL2006 was verified live as the single-protein target "DNA-directed RNA polymerase subunit beta", *Mycobacterium tuberculosis*. Only seven bioactivities were retrieved — a thin evidence base that is reported, not padded — giving seven rifamycin leads. The top four were CHEMBL1911306 (similarity to rifampicin 0.661, ChEMBL-recorded IC50 139 nM), CHEMBL1909658 (0.750, IC50 13 nM), CHEMBL1911298 (0.655, IC50 142 nM) and CHEMBL1911287 (0.570, IC50 4,400 nM). Those recorded values are ChEMBL assay records, not measurements made here, and their assay formats were not re-audited. The full pipeline run, including its auto-picked docking structure, was stopped after more than 14 minutes in Vina on a rifamycin-sized ligand; steps 1–6 were re-run alone and docking was done separately below, so no pipeline docking scores are reported.

### 2.3 Benchmark re-dock with controls

Structure 5UHB is the M. tuberculosis transcription initiation complex in complex with rifampin at 4.29 Å [1]. HETATM audit: the only hetero group above the size threshold is rifampin itself (RFP, chain C, 59 atoms); no cofactor, glycan, lipid or modified residue competed for centre selection. The grid centre (164.10, 163.34, 20.42) is the chain-C RFP centroid. Compounds: the four pipeline leads above; rifampicin (CID 135398735) as the co-crystallised reference; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, three poses, best reported, identical for every compound — with one stated deviation: exhaustiveness 4 instead of the series-standard 8, because at exhaustiveness 8 a single rifamycin ligand did not finish in over 17 minutes on the available hardware, while at exhaustiveness 4 each rifamycin took 188–598 seconds. RDKit PAINS (A/B/C) and descriptors were computed for all; rifampicin triggered three PAINS alerts (phenol and keto-naphthol classes) and three leads triggered a quinone alert, reflecting the rifamycin chromophore rather than assay interference proven here.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise, far larger than every gap in this table, and reduced exhaustiveness adds sampling uncertainty on top. The receptor is one wild-type initiation complex at 4.29 Å; resistant RpoB mutants, transcription elongation, bacterial uptake, efflux, metabolism and drug interactions are all unmodelled. No polymerase, bacterial, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL1911287 | pipeline lead, similarity 0.570, recorded IC50 4,400 nM | −7.57 | 694.8 | 3.51 | quinone |
| CHEMBL1909658 | pipeline lead, similarity 0.750, recorded IC50 13 nM | −7.56 | 820.9 | 3.23 | quinone |
| CHEMBL1911298 | pipeline lead, similarity 0.655, recorded IC50 142 nM | −7.42 | 961.1 | 4.30 | quinone |
| CHEMBL1911306 | pipeline lead, similarity 0.661, recorded IC50 139 nM | −7.37 | 861.0 | 3.14 | none |
| Rifampicin | reference drug (co-crystal ligand) | −7.36 | 823.0 | 4.34 | 3 alerts |
| Metformin | negative control | −4.35 | 129.2 | −1.24 | none |

Three readings are honest and one is not. First, the separation from the negative control works: all rifamycins dock near −7.4, well clear of metformin at −4.35. Second, the ranking fails completely: recorded IC50 values spanning 13 to 4,400 nM — a 340-fold range — dock within 0.21 kcal/mol of each other, and the weakest recorded compound (CHEMBL1911287, 4,400 nM) scores first. Third, the PAINS alerts on rifampicin itself show why alert counts cannot be read as verdicts: an approved, effective drug triggers them because of its chromophore, so the alerts are a design constraint for assays, not a reason to discard the class. The dishonest reading would be "CHEMBL1911287 beats rifampicin and is a drug-resistant TB candidate." The honest claim template is: "Four rifamycin leads docked indistinguishably from rifampicin at wild-type 5UHB; docking cannot rank this series and says nothing about resistant RpoB."

## 4. Discussion

The reframe is that for a mature drug class against its own wild-type pocket, docking has nothing left to rank. Rifamycins were optimised over decades for this site; their recorded potency differences come from contacts, conformations and assay conditions that a rigid-receptor score at 4.29 Å cannot resolve, and the clinically important variation — activity against rpoB resistance mutants — is not in the structure at all. The thin ChEMBL evidence base (seven bioactivities) is a second warning: a pipeline that returns seven compounds and ranks them confidently is manufacturing certainty from scarcity. Two correctable choices follow. First, benchmark reports should state the retrieved bioactivity count and refuse ranking claims when the recorded potency range is wide but the score range is inside noise. Second, for resistance-driven targets, the benchmark structure should be a resistant mutant, or the report should state in the abstract that only wild-type binding was tested. Tuberculosis drug development is limited by resistance, regimen compatibility and treatment duration, none of which is visible in this table.

Testable hypotheses: (i) in a single-format M. tuberculosis RNA polymerase assay, the four leads separate by recorded potency, not by docked order; (ii) against a rifampicin-resistant RpoB mutant polymerase, all five rifamycins lose activity together, whatever their wild-type scores; (iii) exhaustiveness 8, given enough compute, does not change the tie. An 8–12-week validation path for a university microbiology laboratory with appropriate containment: weeks 1–3, establish a polymerase activity assay with rifampicin control; weeks 4–7, dose–response for the leads on wild-type enzyme; weeks 8–10, the same panel against a resistant-mutant enzyme or strain panel under proper biosafety approval; weeks 11–12, write up with the wild-type limit stated. Only a compound active against resistant RpoB earns further work.

## 5. Limitations

1. One wild-type transcription initiation complex (5UHB, 4.29 Å); resistant RpoB mutants were not modelled.
2. Exhaustiveness 4, not the series-standard 8, because rifamycin macrocycles timed out at 8; sampling uncertainty is higher.
3. All rifamycin scores lie within 0.21 kcal/mol, far inside Vina ±1–2 kcal/mol noise, across a 340-fold recorded potency range.
4. Only seven ChEMBL bioactivities were retrieved; the lead set is thin.
5. Recorded IC50 values (13–4,400 nM) come from source assays whose formats were not re-audited here.
6. PAINS alerts, including three on rifampicin itself, reflect the chromophore and are not proof of assay interference.
7. Uptake, efflux, metabolism, drug interactions and regimen effects cannot be inferred from docking.
8. No laboratory data of any kind were generated; nothing here is evidence of polymerase inhibition, antibacterial efficacy or safety.
9. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses tuberculosis chemotherapy; that gap is named, not filled.

## 6. Conclusion

At an audited wild-type RpoB centre, four rifamycin leads and rifampicin docked as a tie across a 340-fold recorded potency range, clear of the negative control but unrankable among themselves. Resistance, not wild-type score, is the question. Docking is triage, not proof; the polymerase assay, including its resistant mutant, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the National TB Control Programme. **Exact change:** require publicly funded computational tuberculosis reports to state whether wild-type or resistant-mutant RpoB was modelled, and to withdraw ranking claims when score ranges sit inside method noise. **Reversal condition:** if independent audits show mutant-aware reporting is routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients with drug-resistant tuberculosis are harmed when wild-type ties are sold as resistance candidates and divert scarce laboratory resources. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for tuberculosis policy, and no classical authority addressed RNA polymerase). Honest mutant reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Lin W, Mandal S, Degen D, Liu Y, Ebright YW, Li S, Feng Y, Zhang Y, et al. Structural basis of Mycobacterium tuberculosis transcription and transcription inhibition. *Mol Cell*. 2017;66:169-179.e8. doi:10.1016/j.molcel.2017.03.001. PMID: 28392175.
2. RCSB Protein Data Bank. 5UHB: Mycobacterium tuberculosis transcription initiation complex in complex with rifampin (4.29 Å). Accessed 30 December 2026.
3. UniProt P9WGY9 (M. tuberculosis DNA-directed RNA polymerase subunit beta); ChEMBL target CHEMBL2006 (DNA-directed RNA polymerase subunit beta, M. tuberculosis) — verified live 30 December 2026.
4. PubChem compound records: rifampicin CID 135398735; metformin CID 4091. Accessed 30 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the exhaustiveness-4 deviation, the stopped full pipeline run, and the centre audit on chain-C RFP in 5UHB, are retained in the project workspace (`hidden_files/dock-HP-294-2026-12-30.json`, `health-papers-agent/extra-HP-294.json`) and are available from the author on request. No new experimental data were generated.
