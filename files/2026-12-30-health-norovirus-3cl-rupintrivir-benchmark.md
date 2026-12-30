# The Pipeline Picked a Gut Enzyme, Not the Viral Protease: Rupintrivir and Wrong-Target Leads at Norovirus 3CL Protease (9DAJ)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 30 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Human norovirus is a leading cause of acute gastroenteritis and has no approved antiviral therapy; its 3CL-like protease, which processes the viral polyprotein, is a candidate drug target. We asked whether a standard automated docking pipeline can benchmark norovirus protease ligands against rupintrivir, an investigational covalent protease inhibitor. Identity audit failed at the ligand step: UniProt resolved correctly to Q83883, the Norwalk virus genome polyprotein, but the ChEMBL target actually used for ligand retrieval was CHEMBL2074, human maltase-glucoamylase, a gut carbohydrate enzyme, not the viral protease. The four pipeline "leads" are therefore recorded maltase-glucoamylase ligands, not norovirus compounds. We re-docked them, rupintrivir and metformin at the audited rupintrivir site of PDB 9DAJ, the 2.50 Å human norovirus GII.4 Sydney protease complex. Rupintrivir scored −7.82 kcal/mol, the wrong-target leads −6.47 to −5.41, and metformin −4.43 as negative control. The separation is in the right direction but the lead margin is inside Vina's ±1–2 kcal/mol noise, and non-covalent docking cannot capture rupintrivir's covalent mechanism. The claim would be refuted if a norovirus protease enzyme assay showed any of the four wrong-target leads inhibiting the protease at concentrations comparable to rupintrivir.

**Keywords:** norovirus; 3CL protease; rupintrivir; gastroenteritis; molecular docking; AutoDock Vina; target audit; benchmark

---

## 1. Introduction

Human norovirus causes acute gastroenteritis in all age groups, spreads efficiently in households, hospitals and other closed settings, and still has no approved antiviral drug, so management remains supportive [1,2]. The viral genome is translated as a polyprotein that must be cleaved into functional proteins by the viral 3CL-like protease, a cysteine protease whose catalytic site is therefore a rational point of attack [1]. Rupintrivir is an investigational peptidomimetic protease inhibitor, originally developed against rhinovirus 3C protease, that reacts covalently with the catalytic cysteine through its unsaturated ester warhead; recent structural work has determined its complexes with several human norovirus protease variants and shown that protease conformational flexibility is a critical factor in designing broad-spectrum inhibitors [2]. That combination — a validated viral enzyme, a covalent reference inhibitor with a co-crystal structure, and no approved therapy — makes norovirus protease a good test case for automated docking pipelines. It also makes it a dangerous one: a pipeline that silently retrieves ligands for the wrong enzyme will produce a confident-looking table that means nothing. This paper reports exactly that failure, and then the corrected benchmark.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark norovirus 3CL protease ligands against rupintrivir well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one protease conformation; they cannot establish protease inhibition, covalent bond formation, antiviral effect, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 30 December 2026 plus the computation below. Every reference was verified against its PubMed or RCSB record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing norovirus or viral proteases; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 30 December 2026 with target "Norovirus 3CL-like protease" and query compound rupintrivir (PubChem CID 6440352). Identity audit gave a split result. UniProt resolved correctly to Q83883, the genome polyprotein of Norwalk virus (human norovirus GI), 1,789 amino acids. But the ChEMBL target used for ligand retrieval was CHEMBL2074, verified live as "Maltase-glucoamylase", *Homo sapiens*, single protein — a human intestinal brush-border enzyme, not the viral protease. Fifty-five bioactivities were retrieved from that wrong target and 25 leads ranked by similarity to rupintrivir; the similarities were low (0.101–0.128 for the top four), which was itself a warning sign. The top leads were CHEMBL5555209 (similarity 0.128, ChEMBL-recorded IC50 440 nM), CHEMBL332802 (0.126, Ki 28 nM), CHEMBL120226 (0.110, Ki 4.0 nM) and CHEMBL120488 (0.101, Ki 10 nM); three of the four are silicon-bearing iminosugar-like structures consistent with glycosidase, not protease, chemistry. Those recorded values describe maltase-glucoamylase assays, not norovirus protease, and must not be quoted as antiviral potency. The pipeline's own docking at PDB 5DGJ (1.00 Å norovirus protease with a macrocyclic inhibitor) gave rupintrivir −6.43 and the leads −5.96 to −4.75 kcal/mol — the same ordering pattern at weaker absolute scores.

### 2.3 Benchmark re-dock with controls

Structure 9DAJ is the human norovirus GII.4 Sydney protease in complex with rupintrivir at 2.50 Å [2]. HETATM audit: the only hetero group above the size threshold is rupintrivir itself (AG7, chain A, 84 HETATM records for a 43-heavy-atom ligand, consistent with alternate conformations); no cofactor, glycan, lipid or modified residue competed for centre selection. The grid centre (−39.73, −31.09, −7.99) is the chain-A AG7 centroid. Compounds: the four wrong-target pipeline leads above; rupintrivir (CID 6440352), the co-crystallised reference; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert. Docking is non-covalent: it does not model the covalent bond rupintrivir forms with the catalytic cysteine.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one GII.4 Sydney conformation crystallised with rupintrivir, and the structural literature shows this protease is conformationally flexible across variants, so a single structure cannot support a broad-spectrum claim [2]. The covalent step of rupintrivir inhibition, protease processing of the polyprotein in infected cells, viral replication, and host toxicity are all unmodelled. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| Rupintrivir | investigational covalent reference (co-crystal ligand) | −7.82 | 598.7 | 2.82 | none |
| CHEMBL120226 | wrong-target lead (maltase-glucoamylase Ki 4.0 nM recorded) | −6.47 | 337.5 | −0.54 | none |
| CHEMBL5555209 | wrong-target lead (recorded IC50 440 nM) | −6.27 | 377.4 | 2.36 | none |
| CHEMBL120488 | wrong-target lead (recorded Ki 10 nM) | −6.26 | 339.5 | −0.25 | none |
| CHEMBL332802 | wrong-target lead (recorded Ki 28 nM) | −5.41 | 325.5 | −0.51 | none |
| Metformin | negative control | −4.43 | 129.2 | −1.24 | none |

Three readings are honest and one is not. First, the identity audit, not the docking, is the main result: the pipeline's ligand set belongs to a human gut enzyme, so none of the four leads has any recorded norovirus protease activity, and their nanomolar recorded values are irrelevant to this virus. Second, at the audited rupintrivir site the reference separates in the right direction, −7.82 against −6.47 for the best wrong-target lead and −4.43 for metformin, and the same ordering appeared at the pipeline's own structure (5DGJ). Third, that 1.35 kcal/mol margin over the best lead is inside Vina noise, and because rupintrivir's real potency includes a covalent step that docking cannot see, even a perfect score comparison would understate the reference. The dishonest reading would be "CHEMBL120226 is a 4 nM norovirus protease inhibitor docking within 1.35 kcal/mol of rupintrivir." The honest claim template is: "The pipeline retrieved maltase-glucoamylase ligands for a norovirus query; at the audited 9DAJ site rupintrivir outscored those wrong-target compounds and the negative control; protease inhibition by any lead is untested and unsupported."

## 4. Discussion

The reframe is that a correct UniProt hit does not make a pipeline run correct. Here the protein identification was right and the ligand retrieval was wrong, because the ChEMBL target actually queried (CHEMBL2074) was never checked against the requested viral protease. A ChEMBL search on 30 December 2026 shows why this is easy to get wrong: the norovirus protease entries are strain-specific single-protein records (for example CHEMBL4295547, protease of Norovirus Hu/GII.4-2002/Weert) sitting among organism-level records, so a name-matching step that does not verify organism and protein together can land on an unrelated human enzyme. The low similarities (0.10–0.13) were a second, independent warning that the retrieved chemistry did not resemble the query. Two correctable choices follow. First, every pipeline run should print and verify the ChEMBL target name and organism before docking, and stop if they do not match the requested target — the audit in this paper took minutes and changed the conclusion completely. Second, covalent reference inhibitors should be labelled as such in benchmark tables, because a non-covalent score comparison against them is a floor, not a fair race. None of this makes the four compounds interesting as antivirals; it makes the audit step non-optional. Norovirus drug development is limited by variant diversity and protease flexibility [2], not by a shortage of docking tables, and a wrong-target table adds noise exactly where the field can least afford it.

Testable hypotheses: (i) in a norovirus protease enzyme assay, rupintrivir inhibits GII.4 protease in a time-dependent manner consistent with covalent inhibition, while the four wrong-target leads show no inhibition at the highest soluble concentration; (ii) re-running ligand retrieval against the correct strain-specific ChEMBL protease target returns peptidomimetic chemistry with substantially higher similarity to rupintrivir than 0.10–0.13; (iii) rupintrivir's docked score varies across the available variant structures (GII.4 Sydney, GII.4 Houston, GII.3) by more than the lead margin reported here, showing single-structure benchmarks cannot rank broad-spectrum potential. An 8–12-week validation path for a university virology or biochemistry laboratory: weeks 1–3, establish a fluorogenic norovirus protease assay with rupintrivir as covalent control; weeks 4–7, test the four wrong-target leads as predicted negatives; weeks 8–10, repeat retrieval against the correct ChEMBL target and dock the genuine leads; weeks 11–12, write up with the identity audit in the abstract. Only a compound with measured protease inhibition earns further work.

## 5. Limitations

1. The pipeline ligand set is for the wrong enzyme (human maltase-glucoamylase, CHEMBL2074); no lead has recorded norovirus protease activity.
2. One rigid GII.4 Sydney protease conformation (9DAJ, 2.50 Å) crystallised with rupintrivir; variant flexibility is documented and unmodelled [2].
3. Rupintrivir is a covalent inhibitor; non-covalent docking cannot capture its mechanism or true potency.
4. The margin over the best wrong-target lead (1.35 kcal/mol) is inside Vina ±1–2 kcal/mol noise.
5. Similarities to rupintrivir were 0.10–0.13 and carried little ranking information.
6. Recorded ChEMBL values (4.0–440 nM) describe maltase-glucoamylase assays whose formats were not re-audited here.
7. Polyprotein processing, viral replication, resistance and host toxicity cannot be inferred from docking.
8. No laboratory data of any kind were generated; nothing here is evidence of protease inhibition, antiviral efficacy or safety.
9. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses norovirus; that gap is named, not filled.

## 6. Conclusion

At an audited norovirus protease centre, rupintrivir outscored four compounds that turned out to belong to a human gut enzyme, because the pipeline's ChEMBL target was never verified. The audit is the result; the docking only confirms the reference behaves. Docking is triage, not proof; the protease assay, with its covalent control, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to print the verified database target name and organism used for ligand retrieval, and to stop and correct the run when they do not match the requested target. **Reversal condition:** if independent audits show target-identity verification is routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients with norovirus gastroenteritis are harmed when wrong-target compound lists divert scarce laboratory resources from genuine antiviral candidates. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for antiviral policy, and no classical authority addressed norovirus). Honest target reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Zhao B, Hu L, Song Y, Patil K, Ramani S, Atmar RL, Estes MK, Prasad BVV. Norovirus protease structure and antivirals development. *Viruses*. 2021;13:2069. doi:10.3390/v13102069. PMID: 34696498.
2. Pham S, Zhao B, Neetu N, Sankaran B, Patil K, Ramani S, Song Y, Estes MK, et al. Conformational flexibility is a critical factor in designing broad-spectrum human norovirus protease inhibitors. *J Virol*. 2025;99:e0175724. doi:10.1128/jvi.01757-24. PMID: 39873493.
3. RCSB Protein Data Bank. 9DAJ: Human norovirus GII.4 Sydney protease in complex with rupintrivir (2.50 Å); 5DGJ: Norovirus 3CL protease with macrocyclic inhibitor (1.00 Å). Accessed 30 December 2026.
4. UniProt Q83883 (Norwalk virus genome polyprotein); ChEMBL target CHEMBL2074 (maltase-glucoamylase, *Homo sapiens*) and CHEMBL4295547 (norovirus GII.4 protease) — verified live 30 December 2026.
5. PubChem compound records: rupintrivir CID 6440352; metformin CID 4091. Accessed 30 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the identity audit showing CHEMBL2074 maltase-glucoamylase retrieval and the centre audit on chain-A AG7 in 9DAJ, are retained in the project workspace (`hidden_files/dock-HP-292-2026-12-30.json`, `health-papers-agent/extra-HP-292.json`) and are available from the author on request. No new experimental data were generated.
