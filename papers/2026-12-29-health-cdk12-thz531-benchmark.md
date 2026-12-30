# The Same Compound Docked Twice, 1.26 Apart: THZ531 and Pipeline Leads at CDK12 (5ACB)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 29 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

CDK12 is a transcriptional cyclin-dependent kinase with no approved selective inhibitor; THZ531 is an investigational covalent CDK12/13 inhibitor that reacts with Cys1039 outside the kinase domain. We asked whether a standard automated docking pipeline can benchmark CDK12 ligands against THZ531. Identity audit passed: UniProt Q9NYV4 (human cyclin-dependent kinase 12), ChEMBL CHEMBL3559692 (cyclin-dependent kinase 12, single protein). The benchmark used PDB 5ACB, the 2.7 Å CDK12–cyclin K complex with THZ531, centred on THZ531 (5I1, chain C), with phosphothreonine residues excluded from centre selection. The pipeline's top lead, CHEMBL4163879, has similarity 1.0 to THZ531 and identical molecular weight and logP: it is THZ531 itself. Docked from the ChEMBL structure it scored −8.82 kcal/mol; docked from the PubChem structure, THZ531 scored −10.08, a 1.26 kcal/mol gap for the same compound. Other leads scored −8.57 to −8.34, dinaciclib −8.58, and metformin −4.31 as negative control. Non-covalent Vina docking also cannot see the covalent bond that makes THZ531 selective. The claim would be refuted if re-docking both structure records with identical preparation reproduced one score, and a CDK12 kinase assay then separated the leads from THZ531 beyond assay noise.

**Keywords:** CDK12; THZ531; covalent inhibitor; transcription; cancer; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

Cyclin-dependent kinases 12 and 13 regulate gene transcription through phosphorylation of the RNA polymerase II C-terminal domain, and their inhibition suppresses DNA-damage-response and super-enhancer-associated transcription factor genes, inducing apoptosis in transcription-addicted cancer cells [1]. THZ531 was rationally designed as a first-in-class covalent CDK12/13 inhibitor: its reversible scaffold binds the ATP pocket while an acrylamide warhead reaches out to react irreversibly with Cys1039, a cysteine in the C-terminal extension outside the kinase domain, giving IC50 values of 158 nM for CDK12 and 69 nM for CDK13 against 8.5–10.5 µM for CDK7 and CDK9 [1]. No selective CDK12 inhibitor is an approved therapy; THZ531 is an investigational chemical probe, and this paper treats it as a reference only. That covalent mechanism is exactly what standard docking cannot model: AutoDock Vina scores non-covalent contacts and has no term for bond formation with Cys1039, reaction kinetics, or time-dependent inhibition. A pipeline that reports new CDK12 leads therefore owes a benchmark against THZ531, against a non-covalent CDK inhibitor, and against a negative control.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark CDK12 ligands against THZ531 well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one covalent-inhibitor-bound structure; they cannot establish kinase inhibition, covalent engagement, CDK12-over-CDK13 selectivity, transcriptional effect, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 29 December 2026 plus the computation below. Every reference was verified against its RCSB or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing cyclin-dependent kinases or covalent inhibitors; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 29 December 2026 with target "Cyclin-dependent kinase 12 (CDK12)" and query compound THZ531 (PubChem CID 118025540). Identity audit passed. UniProt resolved to Q9NYV4, human cyclin-dependent kinase 12. ChEMBL target CHEMBL3559692 was verified live as the single-protein target "Cyclin-dependent kinase 12", *Homo sapiens*. Thirty-eight bioactivities were retrieved and 25 leads ranked. The top lead was CHEMBL4163879 with similarity 1.0 to THZ531 and a ChEMBL-recorded IC50 of 14.1 nM — similarity 1.0 with identical descriptors identifies it as THZ531 itself, not a new lead. The next leads were CHEMBL5929886 (0.484, IC50 21.3 nM), CHEMBL4781207 (0.192, Kd 25.0 nM) and CHEMBL4778676 (0.185, IC50 32.0 nM). Those recorded values are ChEMBL assay records, not measurements made here, and their assay formats were not re-audited. The pipeline's own docking failed for every compound at its auto-picked structure 4NST ("pdb parse failed"); that failure is reported, not hidden, and the benchmark below uses 5ACB instead.

### 2.3 Benchmark re-dock with controls

Structure 5ACB is the human CDK12–cyclin K complex with THZ531 at 2.7 Å, showing THZ531 bound to the ATP pocket and connected to Cys1039 via its flexible linker [1]. HETATM audit: the file contains THZ531 (5I1, chains C and D, 40 atoms each) and phosphothreonine residues (TPO, chains C and D). The grid centre (1.41, −17.98, 39.45) is the chain-C 5I1 centroid; the TPO residues were excluded from centre selection. Compounds: the four pipeline leads above, including the THZ531 duplicate; THZ531 itself from PubChem (CID 118025540); dinaciclib (CID 46926350), a non-covalent pan-CDK inhibitor, as comparator; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert. THZ531 and its duplicate both carry MW 558.1 and logP 5.05.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise, and here the same compound from two structure records already differs by 1.26 kcal/mol, so record preparation (stereochemistry, protonation, tautomer) is a measurable error source. The receptor is one rigid conformation crystallised with covalently bound THZ531; the C-terminal extension conformation that presents Cys1039 may not suit non-covalent leads. Covalent reaction kinetics, CDK13 cross-reactivity, transcriptional selectivity and toxicity are unmodelled. No kinase, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| THZ531 (PubChem record) | investigational covalent CDK12/13 inhibitor (query) | −10.08 | 558.1 | 5.05 | none |
| CHEMBL4163879 | pipeline "lead", similarity 1.0 — THZ531 itself | −8.82 | 558.1 | 5.05 | none |
| CHEMBL4781207 | pipeline lead, similarity 0.192, recorded Kd 25.0 nM | −8.57 | 391.5 | 3.23 | none |
| Dinaciclib | non-covalent pan-CDK inhibitor comparator | −8.58 | 396.5 | 2.28 | none |
| CHEMBL4778676 | pipeline lead, similarity 0.185, recorded IC50 32.0 nM | −8.50 | 377.4 | 2.84 | none |
| CHEMBL5929886 | pipeline lead, similarity 0.484, recorded IC50 21.3 nM | −8.34 | 401.9 | 2.59 | none |
| Metformin | negative control | −4.31 | 129.2 | −1.24 | none |

Three readings are honest and one is not. First, the coarse separation works: every CDK ligand docks between −8.34 and −10.08, while metformin scores −4.31. Second, the headline comparison is a duplicate. The pipeline's top lead is THZ531 itself, and the same compound docked from two database records differs by 1.26 kcal/mol (−8.82 from ChEMBL, −10.08 from PubChem) at identical MW and logP. Any lead-versus-THZ531 margin smaller than that record-to-record gap is uninterpretable, which covers every other row in the table. Third, the non-covalent leads and dinaciclib cluster at −8.34 to −8.58, indistinguishable within noise, and none of these scores includes the covalent bond to Cys1039 that gives THZ531 its selectivity and time-dependent potency. The dishonest reading would be "CHEMBL4781207 nearly matches THZ531 and is therefore a selective CDK12 lead." The honest claim template is: "Recorded CDK12 ligands docked in the ATP pocket near a non-covalent CDK inhibitor, while THZ531's own score moved 1.26 kcal/mol between structure records and its covalent mechanism is invisible to the protocol; kinase inhibition is untested here."

## 4. Discussion

The reframe is that this benchmark's most useful result is a measurement of its own error. Duplicate leads are usually treated as a bookkeeping embarrassment; here the duplicate is a free replicate experiment. Same target, same centre, same protocol, same compound, two structure records: −8.82 and −10.08. That 1.26 kcal/mol spread is the same size as the margins typically used to declare a lead "better than" a reference drug in this series, and it arises before any biology is considered — from how the input structure was recorded and prepared. It also interacts with the covalent problem: THZ531's published selectivity comes from reacting with Cys1039, a mechanism Vina does not score, so even a perfectly reproducible THZ531 score would not be the yardstick for a non-covalent lead's selectivity. CDK12 drug development does not fail for lack of nanomolar binders — the recorded values here are 14–32 nM — it depends on CDK12-versus-CDK13 and CDK7/9 selectivity, covalent engagement kinetics where relevant, and a therapeutic window in transcription-addicted tumours. None of that is in this table. Two correctable choices contribute to the flat result. First, pipelines should deduplicate similarity-1.0 leads against the query and report them as the query, not as discoveries. Second, every benchmark should dock the reference drug from two independent structure records and report the spread as the protocol's local error bar.

Testable hypotheses: (i) in a single-format CDK12 kinase assay, CHEMBL4781207 and CHEMBL4778676 inhibit CDK12 but do not separate from dinaciclib by the docked margins; (ii) THZ531 shows time-dependent inhibition that the non-covalent leads do not, confirming the covalent mechanism docking cannot see; (iii) re-preparing both THZ531 records identically collapses the 1.26 kcal/mol gap to under 0.3 kcal/mol. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish a CDK12–cyclin K kinase assay with THZ531 and dinaciclib controls, including pre-incubation time courses; weeks 4–7, dose–response for the three genuine leads; weeks 8–10, CDK13 and CDK9 counter-screens; weeks 11–12, write up with the duplicate-record spread stated in the abstract. Only a selective CDK12 inhibitor earns further work.

## 5. Limitations

1. The top pipeline lead is THZ531 itself (similarity 1.0); it is a duplicate, not a discovery.
2. The same compound from two structure records differs by 1.26 kcal/mol, setting a local error floor for every margin in the table.
3. Non-covalent Vina docking cannot score THZ531's covalent bond to Cys1039 or its time-dependent inhibition.
4. One rigid CDK12–cyclin K conformation (5ACB, 2.7 Å) crystallised with covalently bound THZ531; the C-terminal extension conformation may bias poses.
5. The pipeline's own docking failed at 4NST for every compound (pdb parse failed); the benchmark structure was chosen manually.
6. THZ531 is investigational with no approved CDK12 therapy anchoring the scale; it also inhibits CDK13.
7. Recorded ChEMBL values (14.1–32.0 nM) come from source assays whose formats were not re-audited here.
8. CDK13/CDK7/CDK9 selectivity, transcriptional effect and toxicity cannot be inferred from docking.
9. No laboratory data of any kind were generated; nothing here is evidence of kinase inhibition, efficacy or safety.
10. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses CDK12; that gap is named, not filled.

## 6. Conclusion

At an audited CDK12 centre, the pipeline's top lead was THZ531 itself, and THZ531 docked 1.26 kcal/mol apart from two structure records while its covalent mechanism stayed invisible to the protocol. That spread is the yardstick every claim from this protocol must clear. Docking is triage, not proof; the kinase assay, with its time course and counter-screens, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to deduplicate leads against the query compound, to dock the reference drug from two independent structure records and report the spread, and to state when the reference drug's mechanism is covalent and therefore unscored by non-covalent docking. **Reversal condition:** if independent audits show duplicate removal and record-spread reporting are routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients with transcription-addicted cancers are harmed when duplicate leads and invisible covalent mechanisms divert scarce laboratory resources. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for kinase policy, and no classical authority addressed CDK12). Honest error reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Zhang T, Kwiatkowski N, Olson CM, Dixon-Clarke SE, Abraham BJ, Greifenberg AK, et al. Covalent targeting of remote cysteine residues to develop CDK12 and CDK13 inhibitors. *Nat Chem Biol*. 2016;12:876-884. doi:10.1038/nchembio.2166. PMID: 27571479.
2. RCSB Protein Data Bank. 5ACB: Crystal structure of the human CDK12–cyclin K complex with THZ531 (2.7 Å). Accessed 29 December 2026.
3. UniProt Q9NYV4 (human cyclin-dependent kinase 12); ChEMBL target CHEMBL3559692 (cyclin-dependent kinase 12) — verified live 29 December 2026.
4. PubChem compound records: THZ531 CID 118025540; dinaciclib CID 46926350; metformin CID 4091. Accessed 29 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on chain-C 5I1 with TPO exclusion in 5ACB and the failed 4NST pipeline docking, are retained in the project workspace (`hidden_files/dock-HP-282-2026-12-29.json`, `health-papers-agent/extra-HP-282.json`) and are available from the author on request. No new experimental data were generated.
