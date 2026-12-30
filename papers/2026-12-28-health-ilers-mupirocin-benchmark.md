# The Pipeline Picked the Wrong Enzyme: Mupirocin, Fusidic Acid and Correct-Target Leads at Isoleucyl-tRNA Synthetase (1JZS)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 28 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Mupirocin is a topical antibiotic that inhibits bacterial isoleucyl-tRNA synthetase (IleRS), blocking isoleucine charging of tRNA(Ile) in Staphylococcus aureus skin infection and nasal carriage; resistance arises from target mutations and from plasmid-borne resistant IleRS enzymes. We asked whether a standard automated docking pipeline can benchmark IleRS ligands against mupirocin. Identity audit failed at the pipeline step: UniProt resolved correctly to P41368 (S. aureus IleRS), but the pipeline selected ChEMBL CHEMBL2074, human maltase-glucoamylase, so its 55 bioactivities and ranked leads are for the wrong enzyme and were discarded. The correct ChEMBL target is CHEMBL1982 (S. aureus isoleucine--tRNA ligase, component P41972, 49 activities), from which four IleRS-described leads with recorded IC50 values of 50–300 nM were taken. Docking at PDB 1JZS, the 2.50 Å Thermus thermophilus IleRS complex with mupirocin, centred on co-crystallised mupirocin (MRC), gave leads CHEMBL340359 −9.87, CHEMBL538163 −9.38, CHEMBL125075 −9.37 and CHEMBL123796 −9.22 kcal/mol, fusidic acid −8.38 as a wrong-target control, mupirocin itself −7.57, and metformin −4.92. A topical drug for another target outscored the co-crystallised ligand, and the structure is a thermophile surrogate, not S. aureus IleRS, so the table cannot rank anti-staphylococcal potency. The claim would be refuted if a single-format S. aureus IleRS assay reproduced the docked order with fusidic acid inactive.

**Keywords:** isoleucyl-tRNA synthetase; mupirocin; Staphylococcus aureus; fusidic acid; antimicrobial resistance; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

Isoleucyl-tRNA synthetase charges tRNA(Ile) with isoleucine; without charged tRNA(Ile), bacterial protein synthesis stalls. Mupirocin, a natural product of *Pseudomonas fluorescens*, binds the IleRS active site in competition with the isoleucyl-adenylate intermediate and is used topically against *Staphylococcus aureus*, including methicillin-resistant strains, in skin infection and nasal decolonisation. Its target is unique among antibiotic classes, so cross-resistance is not expected, but mupirocin resistance itself is well documented: low-level resistance from mutations in the native IleRS and high-level resistance from plasmid-borne resistant IleRS enzymes (mupA/mupB type). The structural basis of mupirocin recognition was established in *Thermus thermophilus* IleRS, whose complex with mupirocin shows the antibiotic occupying the isoleucyl-adenylate site [1]. Fusidic acid is another topical anti-staphylococcal agent, but it targets elongation factor G, not IleRS, which makes it a clean wrong-target control: a specific IleRS protocol should score it poorly. A docking pipeline that reports new IleRS leads owes a benchmark against mupirocin, against fusidic acid, and against a negative control — and, first, proof that it retrieved ligands for the right enzyme.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark IleRS ligands against mupirocin well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one surrogate structure; they cannot establish binding, enzyme inhibition, antibacterial activity, resistance liability, skin exposure, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 28 December 2026 plus the computation below. Every reference was verified against its RCSB or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing aminoacyl-tRNA synthetases or mupirocin; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and identity audit — failed, leads discarded

The LeadForge pipeline was run on 28 December 2026 with target "Isoleucyl-tRNA synthetase (Staphylococcus aureus)" and query compound mupirocin. UniProt resolved correctly to P41368, *S. aureus* isoleucine--tRNA ligase (gene ileS, 1024 residues). The pipeline then selected ChEMBL target CHEMBL2074 — which is human maltase-glucoamylase, a carbohydrate-digesting enzyme with no relation to IleRS. Its 55 retrieved bioactivities and 26 ranked leads (top: CHEMBL432221, recorded Ki 2.3 nM against maltase-glucoamylase) are therefore wrong-enzyme data and were discarded in full; none is reported as an IleRS lead anywhere in this paper. A direct ChEMBL search found the correct target: CHEMBL1982, "Isoleucine--tRNA ligase", *Staphylococcus aureus*, component P41972 (a different strain accession from P41368), with 49 recorded activities. Even there, audit mattered: several activities under CHEMBL1982 carry assay descriptions naming leucyl-tRNA synthetase, not IleRS, so only compounds whose assay description names *S. aureus* isoleucyl-tRNA synthetase were taken: CHEMBL125075 (recorded IC50 50 nM), CHEMBL340359 (130 nM), CHEMBL123796 (240 nM) and CHEMBL538163 (300 nM). Those recorded values are ChEMBL assay records, not measurements made here, and their assay formats were not re-audited.

### 2.3 Benchmark re-dock with wrong-target control

No experimental *S. aureus* IleRS structure was used; the benchmark structure is PDB 1JZS, *Thermus thermophilus* IleRS complexed with mupirocin at 2.50 Å [1], and it is a surrogate, stated as such in every claim below. HETATM audit: the only drug-like HETATM group is co-crystallised mupirocin (MRC, chain A, 35 atoms); the grid centre (−26.78, 8.88, −29.40) is its centroid. Compounds: the four correct-target leads above; mupirocin (PubChem CID 446596), the query drug and co-crystallised ligand; fusidic acid (CID 3000226), a topical anti-staphylococcal agent whose target is elongation factor G, included deliberately as wrong-target control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert. Fusidic acid carries logP 5.67, which matters for interpretation below.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is a thermophile enzyme, not *S. aureus* IleRS, crystallised with mupirocin itself, so pocket shape may favour mupirocin-like poses and species differences are unmodelled. Human cytoplasmic and mitochondrial IleRS selectivity — the distinction that decides whether an IleRS inhibitor is usable — bacterial uptake, efflux, plasmid-borne resistant IleRS, and skin exposure are all unmodelled. No binding, enzyme, antibacterial, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL340359 | correct-target lead, recorded IC50 130 nM | −9.87 | 565.7 | 1.88 | none |
| CHEMBL538163 | correct-target lead, recorded IC50 300 nM | −9.38 | 515.6 | 0.73 | none |
| CHEMBL125075 | correct-target lead, recorded IC50 50 nM | −9.37 | 515.6 | 0.73 | none |
| CHEMBL123796 | correct-target lead, recorded IC50 240 nM | −9.22 | 500.6 | 0.19 | none |
| Fusidic acid | EF-G inhibitor (wrong target) | −8.38 | 516.7 | 5.67 | none |
| Mupirocin | IleRS inhibitor (query, co-crystallised) | −7.57 | 500.6 | 2.59 | none |
| Metformin | negative control | −4.92 | 129.2 | −1.24 | none |

Three readings are honest and one is not. First, the identity audit is the result: without it, this paper would have reported maltase-glucoamylase inhibitors as IleRS leads with nanomolar recorded values, and every downstream number would have been about the wrong enzyme. Second, the coarse separation partly works — all four correct-target leads score between −9.22 and −9.87 and metformin scores −4.92 — but the specificity test fails: fusidic acid, which does not target IleRS, docks at −8.38, ahead of mupirocin itself (−7.57), the ligand whose experimental complex defines the grid. A large lipophilic molecule (logP 5.67) finds a favourable pose in this pocket whether or not it inhibits the enzyme. Third, the lead order does not track recorded potency: the 50 nM lead (CHEMBL125075, −9.37) sits behind the 130 nM lead and ties the 300 nM lead, all within Vina noise. The dishonest reading would be "CHEMBL340359 beats mupirocin by 2.30 kcal/mol and is therefore the better anti-staphylococcal drug." The recorded 130 nM IC50 is a reason to test that compound in an *S. aureus* IleRS assay; the docked margin over the co-crystallised ligand, in a thermophile surrogate, with a wrong-target drug in between, is not evidence of superiority. The honest claim template is: "CHEMBL340359 docked ahead of mupirocin and of a wrong-target control at 1JZS; *S. aureus* IleRS inhibition, human IleRS selectivity and antibacterial activity are untested here."

## 4. Discussion

The reframe is that this benchmark's most important row is not in the table: it is CHEMBL2074, the wrong enzyme the pipeline selected. Automated target resolution failed silently — the run reported success, retrieved 55 bioactivities and ranked 26 leads — and only a component-level identity check (does the ChEMBL target's protein match the UniProt accession and organism?) caught it. That check costs one API call and should be a hard gate, not a manual audit step: if the selected ChEMBL target's organism or component does not match the resolved UniProt entry, the run should stop and say so. The second lesson is the fusidic acid row. Mupirocin's clinical value rests on a unique target and topical exposure; a protocol that ranks a wrong-target topical drug ahead of mupirocin at its own co-crystal site cannot be used to claim target specificity for new leads. The third lesson is species: 1JZS is *T. thermophilus* IleRS. Mupirocin inhibits eubacterial and archaeal IleRS but not the eukaryotic enzymes [1], and residue differences between thermophile, *S. aureus* and human IleRS are exactly where selectivity and resistance live. Docking into the surrogate can triage chemotypes; it cannot speak to *S. aureus* potency, to mupA-type resistant enzymes, or to human safety.

Testable hypotheses: (i) in a single-format *S. aureus* IleRS aminoacylation assay, the four leads inhibit at nanomolar concentrations while fusidic acid is inactive, reversing the docked specificity order; (ii) the leads lose activity against a mupA-type resistant IleRS, or retain it, in ways the surrogate structure cannot predict; (iii) the leads inhibit human cytoplasmic IleRS only at much higher concentrations, defining a selectivity window docking cannot see. An 8–12-week validation path for a university microbiology laboratory: weeks 1–3, establish an IleRS aminoacylation or thermal-shift assay with mupirocin and fusidic acid controls; weeks 4–7, dose–response for the four leads; weeks 8–10, *S. aureus* MIC testing including a mupirocin-resistant isolate where available; weeks 11–12, write up with the wrong-enzyme pipeline failure and the wrong-target control stated in the abstract. Only a selective, resistance-aware IleRS inhibitor earns further work.

## 5. Limitations

1. The pipeline selected the wrong ChEMBL target (CHEMBL2074, human maltase-glucoamylase); its leads were discarded, but other runs without a manual identity audit would not catch this.
2. The benchmark structure is *Thermus thermophilus* IleRS (1JZS, 2.50 Å), a surrogate for *S. aureus* IleRS, crystallised with mupirocin itself.
3. A wrong-target drug, fusidic acid, outscored the co-crystallised ligand; target specificity of this protocol is not demonstrated.
4. Recorded ChEMBL IC50 values (50–300 nM) come from source assays whose formats were not re-audited, and some CHEMBL1982 activities describe leucyl-tRNA synthetase assays and were excluded by description, not by re-measurement.
5. The correct ChEMBL target's component (P41972) is a different strain accession from the pipeline's UniProt entry (P41368).
6. Human IleRS selectivity, bacterial uptake, efflux and mupA-type resistance cannot be inferred from docking.
7. Raw Vina scores favour large lipophilic molecules; fusidic acid (logP 5.67) is the clearest example in this table.
8. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, antibacterial activity, efficacy or safety.
9. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses IleRS; that gap is named, not filled.

## 6. Conclusion

The pipeline retrieved ligands for the wrong enzyme and reported success; the identity audit caught it, and the corrected benchmark still ranks a wrong-target drug ahead of mupirocin at its own co-crystal site in a thermophile surrogate. Those two failures are the yardstick every claim from this protocol must clear. Docking is triage, not proof; the *S. aureus* IleRS assay, with its controls, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to state the UniProt accession, the ChEMBL target ID, its organism and its protein component side by side, and to discard — visibly, in the report — any lead retrieved for a target whose component does not match; require a wrong-target control drug under the same protocol beside any specificity claim. **Reversal condition:** if independent audits show component-level identity reporting and wrong-target controls are routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients with *S. aureus* skin infection, including resistant strains, are harmed when wrong-enzyme leads divert scarce laboratory resources from real antibacterial candidates. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for antibiotic policy, and no classical authority addressed IleRS). Honest identity reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Nakama T, Nureki O, Yokoyama S. Structural basis for the recognition of isoleucyl-adenylate and an antibiotic, mupirocin, by isoleucyl-tRNA synthetase. *Journal of Biological Chemistry*. 2001;276:47387-47393. doi:10.1074/jbc.M109089200. PMID: 11584022. (Structure 1JZS, *Thermus thermophilus* IleRS–mupirocin, 2.50 Å.)
2. RCSB Protein Data Bank. 1JZS: Isoleucyl-tRNA synthetase complexed with mupirocin (2.50 Å). Accessed 28 December 2026.
3. UniProt P41368 (*Staphylococcus aureus* isoleucine--tRNA ligase); ChEMBL target CHEMBL1982 (component P41972) and wrongly selected CHEMBL2074 (human maltase-glucoamylase) — verified live 28 December 2026.
4. PubChem compound records: mupirocin CID 446596; fusidic acid CID 3000226; metformin CID 4091. Accessed 28 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the wrong-target selection (CHEMBL2074) and the centre audit on co-crystallised mupirocin (MRC) in 1JZS, are retained in the project workspace (`hidden_files/dock-HP-290-2026-12-28.json`, `health-papers-agent/extra-HP-290.json`) and are available from the author on request. No new experimental data were generated.
