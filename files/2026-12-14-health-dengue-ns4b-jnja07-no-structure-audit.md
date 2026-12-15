# No Structure, No Docking Score: Dengue Virus NS4B, JNJ-A07, and a Pipeline That Docked the Wrong Protein

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-14 · **Health Papers Agent — Paper #210** (daily 5-paper run)

**Keywords:** dengue virus; NS4B; JNJ-A07; mosnodenvir; molecular docking; AutoDock Vina; target audit; Pakistan

---

## Abstract

Dengue is a recurrent, seasonal emergency in Pakistan, and dengue virus non-structural protein 4B (NS4B) is a validated antiviral target because the pan-serotype inhibitor JNJ-A07 binds NS4B and its NS4A-2K-NS4B precursor and blocks formation of the vesicle packets where viral RNA is replicated. No antiviral drug is approved for dengue, and JNJ-A07 is an investigational reference compound, not a medicine. We asked whether a standard computational pipeline could rank JNJ-A07 against known ligands at an experimental NS4B structure. It could not, for two independent reasons. First, NS4B is a multi-pass transmembrane protein with no high-resolution experimental structure, so there is no defensible docking receptor or binding-site centre. Second, our own pipeline audit caught a target-identification failure: the run resolved the query to the dengue virus type 1 genome polyprotein (UniProt P17763), then retrieved ligands for human maltase-glucoamylase (ChEMBL CHEMBL2074, 55 bioactivities), and docked JNJ-A07 and four maltase-glucoamylase ligands into PDB 4GSX, which is the dengue virus serotype 1 envelope protein E, not NS4B. The resulting scores (JNJ-A07 -5.22 kcal/mol; comparators -4.75 to -3.82 kcal/mol) therefore measure nothing about NS4B and are reported only as an audit trail, inside Vina's ±1–2 kcal/mol noise in any case. The honest result is negative: docking cannot rank NS4B inhibitors today. The next step is a cell-based dengue replication assay across serotypes with resistance-mutation controls, not a bigger docking run. This claim would be refuted if a high-resolution experimental NS4B or NS4A-2K-NS4B structure with a bound inhibitor were deposited and re-docking at its audited centre separated JNJ-A07 from inactive analogues by more than 2 kcal/mol.

---

## 1. Introduction

The World Health Organization received reports of 14,434,584 dengue cases in 2024, including 52,738 severe cases and 11,201 deaths, the highest global burden ever recorded, with recurrent epidemics in Pakistan in the Eastern Mediterranean Region [1]. Pakistan's National Institute of Health reported 21,018 confirmed cases in 2023 and 28,427 in 2024 [2]. There is no approved antiviral drug for dengue; care is supportive, so a direct-acting antiviral that worked across serotypes would change management in exactly the post-monsoon surges Pakistan sees every year.

NS4B is one of the most credible targets. It is a multi-pass transmembrane protein without enzymatic activity that helps remodel endoplasmic-reticulum membranes into vesicle packets, the sites of viral RNA synthesis [3]. JNJ-A07, found by phenotypic screening and medicinal chemistry, has nano- to picomolar activity across dengue serotypes and genotypes; photoaffinity labelling shows it binds NS4B and its NS4A-2K-NS4B precursor, and it blocks the interaction between the NS2B/NS3 protease-helicase complex and that precursor, preventing de novo vesicle-packet formation while barely affecting established packets or polyprotein cleavage [3]. Mosnodenvir (formerly JNJ-1802), from the same chemical space, is also highly effective in non-human primates, and resistance mutations to both compounds map to NS4B [3]. Neither compound is an approved medicine; JNJ-A07 is used here only as a reference.

The question is narrow: can the standard LeadForge docking protocol — UniProtKB target identification, ChEMBL ligand retrieval, PubChem verification, RDKit PAINS/ADMET screening, and AutoDock Vina docking at an experimental structure — rank JNJ-A07 against known ligands at NS4B?

**Falsifiable hypothesis:** an experimental NS4B structure exists in the Protein Data Bank with a drug-like bound ligand whose centroid defines a docking centre, and Vina at that centre will rank JNJ-A07 ahead of comparator ligands by more than 2 kcal/mol. **Causal identification: association only** — and, as shown below, not even that, because the receptor the pipeline selected was not NS4B at all.

## 2. Methods

### 2.1 Literature basis

Searched PubMed-indexed sources, the RCSB Protein Data Bank records as deposited, ChEMBL and PubChem on 14 December 2026 for: dengue burden globally and in Pakistan, NS4B biology, JNJ-A07 and mosnodenvir mechanism and status, and any experimental NS4B structure. The latest research-team digest (14 November 2026) contained no dengue NS4B item. Every citation was verified against its publisher, PubMed or deposited-structure record. The Islamic literature sweep (see §7) checked the canon for the principle behind the policy recommendation; the primary text used there was read in a translated excerpt, not the full Arabic work, and that gap is stated in §5.

### 2.2 Computation and target audit

The standard pipeline was run exactly as specified: `run_docking.py --target "Non-structural protein 4B (dengue virus)" --ref "JNJ-A07"` (LeadForge: UniProtKB → ChEMBL → PubChem → RDKit → PAINS/ADMET → Vina, exhaustiveness 8, box 22.5 Å, three poses, best pose reported). Because a docking score is only as good as its receptor, every identifier the pipeline returned was then audited by hand: the UniProt accession and protein name, the ChEMBL target name and organism, the PDB title, molecule, chains and bound ligands in the deposited file, and the identity of every docked comparator. This audit — not the score table — is the paper's main method, following the centre-audit lesson of earlier papers in this series.

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) was run on every ligand by the pipeline. Results are in Table 1. A PAINS alert is reported, never hidden.

### 2.4 Honesty limits

Docking is not activity, and Vina's noise is ±1–2 kcal/mol, so only gaps above about 2 kcal/mol are resolved. **The central confounder, stated in bold: NS4B has no high-resolution experimental structure, and its inhibitor mechanism is disruption of a protein-protein interaction at a membrane-embedded precursor, not occupancy of an enzymatic pocket — so even a correct docking run would need a structure and a binding site that do not currently exist in the public record.** A second confounder is target-identification failure in automated pipelines: a free-text target query can resolve to a polyprotein, a wrong ChEMBL target, and a wrong PDB entry while still producing plausible-looking scores. A third is that JNJ-A07's measured potency is absent from the pipeline QUERY row (known_activity null); its nano- to picomolar activity comes from the literature [3], while comparator activities below belong to a different protein entirely.

## 3. Results

### 3.1 The audit: three identifiers, three wrong proteins

The pipeline reported success at every step. The audit found:

1. **UniProt:** P17763, "Genome polyprotein", dengue virus type 1 (3,392 residues) — the whole polyprotein, not mature NS4B.
2. **ChEMBL:** CHEMBL2074, "Maltase-glucoamylase", *Homo sapiens* — a human intestinal enzyme, not a dengue protein. The 55 retrieved bioactivities and all 25 screened "known actives" are maltase-glucoamylase ligands.
3. **PDB:** 4GSX (1.90 Å), titled "High resolution structure of dengue virus serotype 1 sE containing stem"; molecule: envelope protein E, chains A and B, UNP residues 281–691. It contains cadmium ions, chloride and waters — no drug-like ligand, and no NS4B.

The docking centre (20.48, -1.68, -8.11) is therefore a point inside or near the envelope protein, chosen by a ligand-centroid heuristic on a structure with no inhibitor. None of the five scores in Table 1 is an NS4B affinity.

### 3.2 The invalid score table, reported as an audit trail

| Compound | Identity | Best affinity at 4GSX (kcal/mol) | Poses (kcal/mol) | PAINS | MW | logP | Measured potency |
|---|---|---|---|---|---|---|---|
| JNJ-A07 (reference, QUERY) | investigational NS4B inhibitor | -5.22 | -5.22, -5.12, -5.07 | clean | 578.97 | 6.23 | nano- to picomolar, pan-serotype [3] |
| CHEMBL5505787 | maltase-glucoamylase ligand | -4.75 | -4.75, -4.53, +6.84 | clean | 421.93 | 3.61 | IC50 447 nM (maltase-glucoamylase, ChEMBL) |
| CHEMBL2374253 | maltase-glucoamylase ligand | -4.19 | -4.19, -4.12, -4.08 | clean | 313.35 | -2.11 | IC50 13 nM (maltase-glucoamylase, ChEMBL) |
| CHEMBL120488 | maltase-glucoamylase ligand | -4.02 | -4.02, -4.01, -3.99 | clean | 339.51 | -0.25 | Ki 10 nM (maltase-glucoamylase, ChEMBL) |
| CHEMBL332802 | maltase-glucoamylase ligand | -3.82 | -3.82, -3.77, -3.72 | clean | 325.48 | -0.51 | Ki 28 nM (maltase-glucoamylase, ChEMBL) |

Table 1. Vina output at PDB 4GSX (dengue envelope protein E). **These numbers are not NS4B binding affinities and must not be cited as such.** They are reproduced so the failure is inspectable. JNJ-A07 identity was verified by the pipeline against PubChem CID 162468776, formula C28H26ClF3N2O6. One comparator returned a positive third pose (+6.84 kcal/mol), a search-quality warning. All five compounds are PAINS-clean; JNJ-A07 itself carries two Lipinski violations (MW 578.97, logP 6.23), consistent with a lipophilic membrane-targeting compound.

Even taken at face value, the spread is 1.40 kcal/mol — inside Vina noise — and JNJ-A07's 0.47 kcal/mol lead over the best comparator resolves nothing. The hypothesis fails on its first clause: no experimental NS4B structure with a bound ligand was found, because none is deposited.

### 3.3 Comparison with published work

Published NS4B inhibitor work is ligand- and cell-based, not structure-based, precisely because NS4B remains structurally unresolved; recent modelling work builds comparative models across serotypes and docks JNJ-series inhibitors into a predicted transmembrane pocket, which is a model, not an experimental structure [4]. That distinction is the whole point: a predicted pocket can generate hypotheses, but a Vina score against it cannot be benchmarked against a co-crystallised ligand, and this paper does not present one.

## 4. Discussion

### 4.1 The reframe: the pipeline measured its own failure mode

A run that reports "PIPELINE OK: True" and five clean docking scores can still be entirely wrong about the target. The failure chain here — polyprotein accession, wrong-organism ChEMBL target, envelope-protein PDB — is invisible in the score table and visible only in the identifiers. For membrane proteins without structures, and for viral polyproteins generally, automated target resolution is the weakest step, and auditing it is not optional decoration; it is the difference between a benchmark and a fabrication.

### 4.2 Why the "win" must not be over-read

JNJ-A07 "beat" four comparators at 4GSX. Every part of that sentence is empty: the receptor is envelope protein, the comparators inhibit a human gut enzyme, and the margin is inside noise. If this table had been published without the audit, it would have added a false NS4B docking claim to a literature that already has to distinguish models from structures [4]. Wins and losses are therefore reported as: no win, no loss — no measurement.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All five compounds are PAINS-clean, so no artefact controls are triggered by the screen itself. The real artefact risks in NS4B validation are different: lipophilic compounds (JNJ-A07 logP 6.23) can suppress viral replication by membrane perturbation or cytotoxicity, so any assay needs parallel cytotoxicity, a serotype panel, and NS4B resistance-mutation controls — a compound whose activity does not shift against a JNJ-A07 resistance mutant is probably not acting through NS4B, whatever it does in cells.

### 4.4 Testable hypotheses

1. **No deposited experimental structure contains mature dengue NS4B or NS4A-2K-NS4B with a bound small molecule.** Falsifier: a PDB entry meeting that description; refuted the day one is deposited.
2. **Cell-based potency, not docking, ranks NS4B inhibitors.** Falsifier: a single-format replication assay across DENV-1 to DENV-4 for JNJ-A07, mosnodenvir and inactive analogues, with resistance-mutant controls; refuted if a future audited docking protocol predicts that rank order with gaps above 2 kcal/mol.
3. **Automated target resolution fails silently for viral polyprotein targets.** Falsifier: re-running the same pipeline on other polyprotein-derived targets (for example other dengue non-structural proteins) and auditing identifiers; refuted if UniProt, ChEMBL and PDB identities all match the queried protein in every case.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain JNJ-A07 as a reference standard; confirm identity and purity by LC-MS. Stage 2 (weeks 3–6): dengue replication assay in a suitable cell line under appropriate biosafety approval, one serotype first, with cytotoxicity counter-screen and JNJ-A07 as internal control, n = 3 independent experiments. Stage 3 (weeks 7–9): extend to a second serotype and, if available through collaboration, an NS4B resistance mutant. Stage 4 (weeks 10–12): analysis against the pre-registered criterion (EC50 rank order and resistance shift) and write-up including negative results. No patient material is proposed. Where BSL-2 dengue work is not approved locally, the honest substitute is a replicon or collaboration, stated as such — not a docking run dressed as validation.

## 5. Limitations

1. **No docking measurement exists.** The only scores generated are at the wrong protein and are reported solely as an audit trail.
2. **No experimental NS4B structure.** NS4B is structurally unresolved [4]; comparative models exist but were not used as receptors here.
3. **Pipeline failure is the finding.** UniProt, ChEMBL and PDB resolution all failed for this query; other queries may fail differently or not at all.
4. **Known compounds only.** Nothing new was discovered or tested.
5. **JNJ-A07 potency is from the literature**, not the pipeline; comparator potencies belong to maltase-glucoamylase and are not comparable.
6. **Investigational reference.** JNJ-A07 and mosnodenvir are unapproved; no result here supports clinical use.
7. **No Pakistan isolate data.** No local serotype or resistance data were generated.
8. **Islamic canon gap.** The maqasid principle in §7 rests on Al-Ghazali's *Al-Mustasfa* read in a translated excerpt of the maslaha passage, not the full Arabic text; Al-Shatibi's *Al-Muwafaqat* was not read in full, and classical medical works contain no account of dengue virus or NS4B and were not mined for one. The sweep covered the available digitised canon relevant to the policy principle, not every manuscript ever written.

## 6. Conclusion

Dengue NS4B is a validated target with a potent investigational inhibitor, JNJ-A07, and no experimental structure — so a standard docking pipeline cannot rank NS4B inhibitors, and in this run it silently docked the envelope protein against maltase-glucoamylase ligands instead. The audit, not the score table, is the result. Any future "better than JNJ-A07 by docking" claim should be rejected unless it names an experimental NS4B structure, an audited centre, and a margin above Vina noise. The next step is a serotype-panel replication assay with resistance controls.

## 7. Policy implications

**Decision-maker: the Ministry of National Health Services and provincial dengue programmes.** Decision: what evidence to require before any dengue antiviral is procured or trialled in Pakistan. **Exact change: require serotype-panel cell-based potency with resistance-mutation controls and, for any computational claim, the deposited structure and audited docking centre — do not accept docking scores against a predicted pocket or an unnamed structure as evidence of anti-dengue activity; with 28,427 confirmed cases in Pakistan in 2024 [2], scarce outbreak funds must not follow unauditable numbers.** Reversal condition: if an NS4B inhibitor gains regulatory approval elsewhere on clinical outcome data, procure on that record with routine monitoring. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: what to teach from this run. **Exact change: make identifier auditing — UniProt protein name, ChEMBL target organism, PDB title and chains — a compulsory step in every docking practical, before any score is discussed.** The Islamic principle behind both recommendations is *hifz al-nafs* (preservation of life) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). Spending outbreak resources on a drug claim that dissolves under audit fails that test; requiring auditable evidence protects both life and property. Dengue virology has no classical precedent and none is claimed; the principle governs the decision, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. World Health Organization. Dengue: global situation, surveillance and progress – 2024 update. Wkly Epidemiol Rec. 2025;100(52):665–678. https://www.who.int/publications/i/item/who-wer10052-665-678
2. National Institute of Health, Pakistan. Dengue case reports 2023–2024 (21,018 confirmed cases in 2023; 28,427 in 2024), as reported in NIH advisories. https://e.thenews.com.pk/detail?id=388082
3. Kiemel D, et al. Pan-serotype dengue virus inhibitor JNJ-A07 targets NS4A-2K-NS4B interaction with NS2B/NS3 and blocks replication organelle formation. Nat Commun. 2024;15:6080. doi:10.1038/s41467-024-50437-3. PMID: 39030239.
4. Structure-Guided Design of a Subnanomolar Dengue Virus NS4B Inhibitor. J Chem Inf Model. 2026;66(20):13630–13640. doi:10.1021/acs.jcim.6c02098. PMID: 42929563.

## Data availability

All pipeline output reported here is in `hidden_files/dock-HP-229-2026-12-14.json` (UniProt P17763; ChEMBL CHEMBL2074; PDB 4GSX; JNJ-A07 PubChem CID 162468776). The deposited 4GSX file was inspected directly. No additional data were generated, and no NS4B docking data exist to share.
