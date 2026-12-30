# The Top Lead Was the Query Drug Itself: Moclobemide, Harmine and Pipeline Leads at Monoamine Oxidase A (2Z5Y)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 27 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Monoamine oxidase A (MAO-A) deaminates serotonin, noradrenaline and dopamine, and its reversible inhibitor moclobemide is an established antidepressant. We asked whether a standard automated docking pipeline can benchmark MAO-A ligands against moclobemide. Identity audit passed: UniProt P21397 (human MAO-A), ChEMBL CHEMBL1951 (single-protein component P21397). The benchmark used PDB 2Z5Y, the 2.17 Å human MAO-A G110A mutant complexed with harmine, centred on the co-crystallised harmine (HRM, chain A), with the FAD cofactor excluded from centre selection. Docking gave pipeline leads CHEMBL5280524 −10.33 kcal/mol, CHEMBL5290358 −10.30 and CHEMBL5178014 −9.96, harmine −8.46, moclobemide −8.30, −8.31 and −8.29 across three docks, the MAO-B inhibitor selegiline −7.46 as a wrong-isoform control, clorgyline −7.40, and metformin −5.21 as negative control. The pipeline's second-ranked lead, CHEMBL86304, proved on audit to be moclobemide itself, returned as its own lead at similarity 1.0. Lead margins over moclobemide exceed 1.6 kcal/mol but sit inside Vina's ±1–2 kcal/mol noise, and irreversible inhibitors such as clorgyline cannot be ranked by a non-covalent score at all. The claim would be refuted if a single-format MAO-A assay, with an MAO-B counter-screen, reproduced the docked order with selegiline inactive at MAO-A.

**Keywords:** monoamine oxidase A; moclobemide; harmine; depression; molecular docking; AutoDock Vina; benchmark; isoform selectivity

---

## 1. Introduction

Monoamine oxidase A is a flavin-dependent enzyme on the outer mitochondrial membrane that oxidatively deaminates serotonin, noradrenaline, dopamine and dietary tyramine. Inhibiting it raises monoamine availability, which is why MAO-A inhibitors are antidepressants — and why non-selective irreversible inhibition carries the tyramine pressor risk that made early MAO inhibitors difficult drugs. Moclobemide is a reversible inhibitor of MAO-A (a RIMA) whose pharmacology and therapeutic use in depressive illness were reviewed at its introduction [1]; reversibility and isoform preference are its clinical point. Harmine, a beta-carboline, is a potent reversible MAO-A inhibitor whose complex with human MAO-A defines the structure used here [2]. Clorgyline is the classical irreversible MAO-A inhibitor, and selegiline is the classical MAO-B-preferring irreversible inhibitor; the pair marks the isoform boundary any MAO-A claim must respect. The membrane-bound mitochondrial monoamine oxidases, their FAD cofactor and their substrate cavities are reviewed by Edmondson and colleagues [3]. A docking pipeline that reports new MAO-A leads owes a benchmark against moclobemide, against the co-crystallised harmine, and against selegiline, the wrong-isoform control that should score poorly if the protocol carries any isoform specificity. It also owes an identity check on its own lead list — which, in this run, caught the query drug returning as its own lead.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark MAO-A ligands against moclobemide well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, enzyme inhibition, isoform selectivity, antidepressant effect, tyramine safety, or clinical benefit.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 27 December 2026 plus the computation below. Every reference was verified against its Europe PMC, RCSB or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing monoamine oxidase, moclobemide or modern antidepressant pharmacology; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 27 December 2026 with target "Monoamine oxidase A (MAOA)" and query compound moclobemide (PubChem CID 4235). Identity audit passed. UniProt resolved to P21397, human amine oxidase [flavin-containing] A. ChEMBL target CHEMBL1951 was verified live as the single-protein target "Amine oxidase [flavin-containing] A", *Homo sapiens*, with sole component P21397. Forty-four bioactivities were retrieved and 26 leads ranked. The audit finding: the second-ranked lead, CHEMBL86304, at similarity 1.0 to the query and identical molecular weight (268.7), was verified live in ChEMBL as MOCLOBEMIDE itself, carrying a recorded Ki of 0.5 nM in the retrieved bioactivity set. The pipeline therefore returned the query drug as its own lead, and that recorded value — whose source assay format was not re-audited here — travelled with it. The genuine distinct leads were CHEMBL5280524 (similarity 0.209, recorded Ki 0.1 nM), CHEMBL5290358 (0.200, recorded Ki 0.1 nM) and CHEMBL5178014 (0.184, recorded IC50 0.4 nM). Those recorded values are ChEMBL assay records, not measurements made here. Their low similarity to moclobemide means they are not moclobemide analogues and must not be described as such.

### 2.3 Benchmark re-dock with class and wrong-isoform controls

Structure 2Z5Y is human MAO-A carrying the G110A mutation, complexed with harmine at 2.17 Å [2,4]. The mutant status is stated plainly: this is not wild-type MAO-A, and any score inherits that caveat. HETATM audit: the file contains harmine (HRM, chain A), the FAD cofactor (53 atoms), detergent molecules (DCX) and waters. The grid centre (−40.58, −26.77, −14.68) is the HRM centroid; FAD is the catalytic cofactor and DCX is detergent, so both were excluded from centre selection — centring on FAD would have benchmarked the flavin, not the substrate cavity harmine occupies. Compounds: moclobemide (query, docked three times across pipeline and benchmark runs, including its duplicate return as CHEMBL86304); the three distinct pipeline leads above; harmine (CID 5280953), the co-crystallised reversible MAO-A inhibitor; clorgyline (CID 4380), irreversible MAO-A inhibitor; selegiline (CID 26757), MAO-B-preferring irreversible inhibitor included deliberately as wrong-isoform control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise; moclobemide's three scores (−8.30, −8.31, −8.29) show tight reproducibility, which is not the same as accuracy. Two structural limits bite harder here than usual. First, 2Z5Y is a G110A mutant, so the cavity is not exactly the wild-type cavity moclobemide meets in a patient. Second, clorgyline and selegiline inhibit by covalent reaction with the FAD cofactor; a non-covalent docking score cannot represent that chemistry, so their scores measure pocket fit only and cannot rank their potency. MAO-B selectivity, tyramine pressor risk, serotonin-syndrome interactions, and antidepressant efficacy are all unmodelled. No binding, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL5280524 | pipeline lead, similarity 0.209, recorded Ki 0.1 nM | −10.33 | 361.9 | 4.52 | none |
| CHEMBL5290358 | pipeline lead, similarity 0.200, recorded Ki 0.1 nM | −10.30 | 373.9 | 4.69 | none |
| CHEMBL5178014 | pipeline lead, similarity 0.184, recorded IC50 0.4 nM | −9.96 | 401.9 | 3.41 | none |
| Harmine | co-crystallised MAO-A inhibitor | −8.46 | 212.3 | 3.03 | none |
| Moclobemide | reversible MAO-A inhibitor (query, three docks incl. duplicate CHEMBL86304) | −8.30 / −8.31 / −8.29 | 268.7 | 1.40 | none |
| Selegiline | MAO-B inhibitor (wrong isoform) | −7.46 | 187.3 | 2.18 | none |
| Clorgyline | irreversible MAO-A inhibitor | −7.40 | 272.2 | 3.33 | none |
| Metformin | negative control | −5.21 | 129.2 | −1.24 | none |

The headline is the duplicate. A pipeline that returns moclobemide as its own second-ranked lead — at similarity 1.0, with a recorded Ki attached — will, without an identity audit, report the query drug as a discovered lead and quote its recorded potency as a finding. The audit, not the docking, is what prevented that here. The docking itself separates coarsely and ranks poorly. The three distinct leads score −9.96 to −10.33, ahead of harmine (−8.46) and moclobemide (−8.30), but the margin over moclobemide (1.66–2.03 kcal/mol) sits inside or at the edge of Vina's ±1–2 kcal/mol noise, and the leads are 93–133 Da heavier and far more lipophilic (logP 3.41–4.69 versus 1.40), so size and hydrophobicity explain part of the gap before any binding argument begins. Harmine, the ligand whose experimental complex defines the grid, finishes behind all three leads. The wrong-isoform control behaves better here than in kinase benchmarks from this series: selegiline (−7.46) scores behind moclobemide and harmine, though it ties clorgyline (−7.40), the irreversible MAO-A inhibitor whose covalent mechanism the score cannot see — a reminder that the bottom of this table mixes weak fit with invisible chemistry. Metformin (−5.21) separates as expected. The honest claim template is: "CHEMBL5280524 docked within noise of two other recorded MAO-A actives and ahead of moclobemide at a G110A mutant structure; MAO-A inhibition, MAO-B selectivity and tyramine safety are untested here."

## 4. Discussion

The reframe is that identity auditing is not bookkeeping; it is the difference between a benchmark and a circular claim. Similarity ranking against a query that is itself in the target's bioactivity set will retrieve the query, and any downstream sentence of the form "lead X, Ki 0.5 nM, docks at −8.31" would have been moclobemide describing itself. The same failure mode — a wrong target, a wrong subunit, a duplicate query — has appeared repeatedly in this benchmark series, and each time the audit, not the score, carried the paper. The pharmacology underneath is equally unforgiving. Moclobemide's clinical value is reversibility and MAO-A preference, which together limit tyramine pressor risk [1]; a docking table at a mutant structure measures neither. Harmine's presence as co-crystal ligand is a structural anchor, not a therapeutic one, given its wider pharmacology. And the irreversible inhibitors expose a hard method limit: when potency comes from covalent FAD chemistry [3], non-covalent docking will systematically under-rank exactly the compounds that define the class historically. Two correctable choices remain. First, deduplicate the query from the lead list by structure, not by name, before ranking. Second, report molecular weight and logP beside every lead claim, because in a hydrophobic substrate cavity those descriptors predict score before binding does.

Testable hypotheses: (i) in a single-format MAO-A assay, the three distinct leads inhibit MAO-A potently while selegiline is substantially weaker, confirming the coarse docked separation; (ii) moclobemide's measured potency in that assay is far from the recorded 0.5 nM that travelled with its duplicate entry, exposing the un-audited bioactivity record; (iii) clorgyline inhibits MAO-A time-dependently at concentrations its −7.40 score would never predict. An 8–12-week validation path for a university pharmacology laboratory: weeks 1–3, establish an MAO-A activity assay with moclobemide and harmine controls; weeks 4–7, dose–response for the three leads; weeks 8–10, MAO-B counter-screen including selegiline and a time-dependence check for clorgyline; weeks 11–12, write up with the duplicate-lead audit stated in the abstract. Only a reversible, MAO-A-preferring inhibitor earns further work.

## 5. Limitations

1. One rigid G110A mutant MAO-A conformation (2Z5Y, 2.17 Å), not wild-type; cavity differences from the clinical target are unquantified.
2. The pipeline returned moclobemide itself as lead CHEMBL86304; without the identity audit this paper would have reported a circular lead.
3. Clorgyline and selegiline inhibit covalently via FAD; non-covalent scores cannot rank their potency.
4. Raw Vina scores favour large lipophilic molecules; the leads outweigh moclobemide by 93–133 Da with logP up to 4.69 versus 1.40.
5. Recorded ChEMBL values (Ki 0.1–0.5 nM, IC50 0.4 nM) come from source assays whose formats were not re-audited here.
6. Pipeline leads have low similarity to moclobemide (0.184–0.209); they are not moclobemide analogues.
7. MAO-B selectivity, tyramine pressor risk and antidepressant efficacy cannot be inferred from docking.
8. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, selectivity, efficacy or safety.
9. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses monoamine oxidase; that gap is named, not filled.

## 6. Conclusion

At an audited MAO-A centre, three recorded leads dock ahead of harmine and moclobemide within noise, the wrong-isoform control scores behind both, and the pipeline's second lead was moclobemide itself. The audit row is the yardstick every claim from this protocol must clear. Docking is triage, not proof; the enzyme assay, with its counter-screen, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to deduplicate the query compound from lead lists by structure, to dock the co-crystallised ligand and a wrong-isoform or wrong-target control under the same protocol, and to flag mutant structures and covalent-mechanism compounds wherever scores are reported. **Reversal condition:** if independent audits show structural deduplication and control reporting are routine, the requirement can be retired. The principle is *hifz al-'aql* (protection of intellect) alongside *hifz al-nafs* (protection of life): patients with depression, for whom reversible MAO-A inhibition is an established option [1], are harmed when circular lead claims divert scarce laboratory resources from real candidates. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for antidepressant policy, and no classical authority addressed monoamine oxidase). Honest audit reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Fitton A, Faulds D, Goa KL. Moclobemide. A review of its pharmacological properties and therapeutic use in depressive illness. *Drugs*. 1992. doi:10.2165/00003495-199243040-00009. PMID: 1377119.
2. Son SY, Ma J, Kondou Y, Yoshimura M, Yamashita E, Tsukihara T. Structure of human monoamine oxidase A at 2.2-A resolution: the control of opening the entry for substrates/inhibitors. *Proceedings of the National Academy of Sciences of the United States of America*. 2008. doi:10.1073/pnas.0710626105. PMID: 18391214.
3. Edmondson DE, Binda C, Wang J, Upadhyay AK, Mattevi A. Molecular and mechanistic properties of the membrane-bound mitochondrial monoamine oxidases. *Biochemistry*. 2009. doi:10.1021/bi900413g. PMID: 19371079.
4. RCSB Protein Data Bank. 2Z5Y: Crystal structure of human monoamine oxidase A (G110A) with harmine (2.17 Å). Accessed 27 December 2026.
5. UniProt P21397 (human MAO-A); ChEMBL target CHEMBL1951 (single-protein component P21397); ChEMBL molecule CHEMBL86304 verified as moclobemide — verified live 27 December 2026.
6. PubChem compound records: moclobemide CID 4235; harmine CID 5280953; clorgyline CID 4380; selegiline CID 26757; metformin CID 4091. Accessed 27 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on HRM with FAD exclusion in 2Z5Y and the CHEMBL86304 duplicate identification, are retained in the project workspace (`hidden_files/dock-HP-268-2026-12-27.json`, `health-papers-agent/extra-HP-268.json`) and are available from the author on request. No new experimental data were generated.
