# The Reference Drug Barely Beats the Negative Control: A GABA Transaminase Benchmark Against Vigabatrin on a Pig-Enzyme Structure

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 1 January 2027
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

GABA transaminase (ABAT) breaks down the inhibitory neurotransmitter GABA, and vigabatrin treats epilepsy by irreversibly inactivating this enzyme, raising GABA levels. We asked whether a standard automated docking pipeline can benchmark ABAT ligands against vigabatrin. Identity audit passed: UniProt P80404 (human 4-aminobutyrate aminotransferase, mitochondrial), ChEMBL target CHEMBL2044 verified by component accession, but only 7 bioactivities were retrieved, giving 7 ranked leads with recorded potencies in the micromolar range. Benchmark docking used PDB 1OHW, the 2.3 Å pig GABA aminotransferase inactivated by vigabatrin, centred on the co-crystallised vigabatrin; no human ABAT crystal structure was used because the available vigabatrin complex is the pig enzyme. Four pipeline leads docked at -5.41 to -7.15 kcal/mol; vigabatrin scored -5.50 and metformin -5.18 as negative control. The reference drug therefore separates from the negative control by only 0.32 kcal/mol, far inside Vina's ±1-2 kcal/mol noise, and the best lead, CHEMBL4522930 (-7.15, recorded Ki 2622.51 nM), leads vigabatrin by 1.65 kcal/mol, also inside noise, so no beat is proven. Docking strips the pyridoxal phosphate cofactor, so vigabatrin's defining irreversible covalent inactivation chemistry is not modelled at all. The claim would be refuted if a single-format human ABAT activity assay, with time-dependent inactivation measured, showed the leads separating from vigabatrin by the docked margin.

**Keywords:** GABA transaminase; ABAT; vigabatrin; epilepsy; molecular docking; AutoDock Vina; ChEMBL; benchmark

---

## 1. Introduction

4-Aminobutyrate aminotransferase (GABA transaminase, ABAT) is the mitochondrial enzyme that catabolises GABA, the main inhibitory neurotransmitter. Vigabatrin (gamma-vinyl GABA) is an antiepilepsy drug that irreversibly inactivates this enzyme, so GABA accumulates [1]. Its clinical use is constrained by visual-field defects, which is why safer ABAT inhibitors remain an open problem, including for epilepsy care in Pakistan where specialist monitoring is scarce. A computational screen could in principle prioritise reversible ABAT ligands, but vigabatrin is a mechanism-based covalent inactivator acting through the pyridoxal 5'-phosphate (PLP) cofactor [1]; a docking score against a PLP-stripped receptor measures none of that chemistry. This paper tests how badly that mismatch distorts a standard benchmark.

**Hypothesis (falsifiable).** A standard automated docking pipeline can benchmark ABAT ligands against vigabatrin well enough to prioritise candidates for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one pig-enzyme conformation; they cannot establish human ABAT inhibition, irreversible inactivation, antiseizure activity or retinal safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 1 January 2027 plus the computation below. Every reference was verified against its PubMed or RCSB record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing GABA transaminase or vigabatrin; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The pipeline was run on 1 January 2027 with target "4-aminobutyrate aminotransferase (ABAT)" and query compound vigabatrin. Identity audit passed. UniProt resolved to P80404, human 4-aminobutyrate aminotransferase, mitochondrial. ChEMBL target CHEMBL2044 was verified as the same single protein by component accession P80404. Only 7 bioactivities were retrieved, giving 7 ranked leads; this is a thin evidence base, and the top four non-query leads were CHEMBL353363 (similarity to vigabatrin 0.242, recorded Ki 9000.0 nM), CHEMBL4746439 (0.146, IC50 9690.0 nM), CHEMBL378577 (0.171, IC50 5480.0 nM) and CHEMBL4522930 (0.069, Ki 2622.51 nM). Those recorded values are ChEMBL assay records, not measurements made here; all are micromolar, and Ki and IC50 records are not head-to-head comparable.

### 2.3 Benchmark re-dock with controls

Structure 1OHW is pig GABA aminotransferase inactivated by vigabatrin at 2.3 Å, a PLP- and [2Fe-2S]-containing enzyme [1]. It is a pig, not human, structure; that species substitution is stated wherever scores are interpreted. HETATM audit: four chains (A-D) each carry PLP and vigabatrin (VIG, 9 atoms), with [2Fe-2S] clusters (FES) in chains A and C; no glycan, lipid or modified residue competed for centre selection. The grid centre (11.04, -1.17, 17.99) is the chain-A vigabatrin centroid. Compounds: the four pipeline leads above; vigabatrin (PubChem CID 5665) as reference drug; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported, identical for every compound. The receptor preparation keeps protein atoms only, so PLP and the iron-sulfur cluster are stripped before docking; covalent inactivation chemistry is therefore not modelled. RDKit PAINS (A/B/C) screening found no alerts in any docked compound, including vigabatrin.

### 2.4 Honesty limits

Vina scores carry roughly ±1-2 kcal/mol noise, larger than the reference-versus-control gap in this table. The receptor is a pig enzyme in an inactivated conformation, without PLP, without the covalent adduct and without human sequence differences. Reversible binding, time-dependent inactivation, GABA elevation, seizure control and retinal toxicity are all unmodelled. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL4522930 | pipeline lead, similarity 0.069, recorded Ki 2622.51 nM | -7.15 | 432.5 | 2.49 | none |
| CHEMBL4746439 | pipeline lead, similarity 0.146, recorded IC50 9690.0 nM | -6.94 | 175.1 | 0.88 | none |
| CHEMBL378577 | pipeline lead, similarity 0.171, recorded IC50 5480.0 nM | -6.58 | 148.2 | 1.76 | none |
| Vigabatrin | reference drug (irreversible ABAT inactivator) | -5.50 | 129.2 | 0.36 | none |
| CHEMBL353363 | pipeline lead, similarity 0.242, recorded Ki 9000.0 nM | -5.41 | 133.1 | -0.07 | none |
| Metformin | negative control | -5.18 | 129.2 | -1.24 | none |

Three readings are honest and one is not. First, the benchmark fails its own control test: vigabatrin separates from metformin by only 0.32 kcal/mol, so this docking setup cannot distinguish the reference drug from a negative control. Second, no lead beats vigabatrin beyond noise: the best margin is 1.65 kcal/mol, inside Vina noise, and every lead's recorded potency is micromolar. Third, the failure is mechanistically explained, not mysterious: vigabatrin works by irreversible PLP-mediated inactivation [1], and the receptor used here had PLP stripped, so the drug was docked as a small reversible fragment of itself. The dishonest reading would be "CHEMBL4522930 beats vigabatrin and is an epilepsy candidate." The honest claim template is: "Four weak ABAT ligands docked around vigabatrin on a PLP-stripped pig structure where vigabatrin itself barely beats the negative control; the setup must be fixed before any ranking is believed."

## 4. Discussion

The reframe is that a benchmark whose reference drug cannot beat its negative control has measured its own invalidity, and that is useful information. For covalent, cofactor-dependent enzymes, noncovalent docking into a cofactor-stripped receptor is not a weaker version of the truth; it is a different question. Two correctable choices follow. First, ABAT screens should retain PLP in the receptor and model the covalent step, or should benchmark only reversible ligands against a reversible reference and say so. Second, species substitution should be headline, not footnote: a pig-enzyme score is not a human ABAT score. The thin ChEMBL base (7 bioactivities) is a further warning: similarity ranking on seven records is ranking noise. None of this says ABAT is a bad target; it says this pipeline, as configured, cannot rank ABAT ligands.

Testable hypotheses: (i) in a human ABAT activity assay, vigabatrin shows time-dependent inactivation that no lead reproduces at docked concentrations; (ii) the leads' measured potencies remain micromolar and do not separate by the docked margin; (iii) re-docking with PLP retained restores vigabatrin's separation from metformin. An 8-12-week validation path for a university pharmacology laboratory: weeks 1-3, establish a GABA transaminase activity assay with vigabatrin and metformin controls; weeks 4-7, dose-response and pre-incubation time-dependence for the leads; weeks 8-10, reversibility testing by dilution or dialysis; weeks 11-12, write up with the cofactor limit stated. Only a compound that inhibits human ABAT in vitro earns further work.

## 5. Limitations

1. Pig, not human, enzyme structure (1OHW, 2.3 Å) in a vigabatrin-inactivated conformation; human sequence differences were not modelled.
2. PLP cofactor and [2Fe-2S] cluster stripped by receptor preparation; vigabatrin's irreversible covalent inactivation cannot be inferred from these scores.
3. Vigabatrin separates from the negative control by only 0.32 kcal/mol; the benchmark setup fails its control test.
4. The best lead margin is 1.65 kcal/mol, inside Vina ±1-2 kcal/mol noise; no beat is proven, and all recorded lead potencies are micromolar.
5. Only 7 ChEMBL bioactivities underlie the lead list; recorded Ki and IC50 formats differ and were not re-audited here.
6. No laboratory data of any kind were generated; nothing here is evidence of ABAT inhibition, antiseizure efficacy or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses GABA transaminase; that gap is named, not filled.

## 6. Conclusion

At an audited ABAT centre on a pig-enzyme structure, four weak pipeline leads docked around vigabatrin with no proven beat, while vigabatrin itself barely separated from the negative control because its PLP-mediated covalent mechanism was stripped from the receptor. Docking is triage, not proof; here it is not even triage until the cofactor is restored and the human enzyme is assayed.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission. **Exact change:** require publicly funded computational epilepsy-drug reports to state species, cofactor handling and reference-versus-negative-control separation for every benchmark, and to withdraw candidate claims when the reference drug does not separate from the negative control. **Reversal condition:** if independent audits show control-validated reporting is routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients with epilepsy are harmed when scarce laboratory resources chase rankings that a negative control already refutes. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for epilepsy policy, and no classical authority addressed GABA transaminase). Honest control reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Storici P, De Biase D, Bossa F, Bruno S, Mozzarelli A, Peneff C, Silverman R, Schirmer T. Structures of gamma-aminobutyric acid (GABA) aminotransferase, a pyridoxal 5'-phosphate, and [2Fe-2S] cluster-containing enzyme, complexed with gamma-ethynyl-GABA and with the antiepilepsy drug vigabatrin. *J Biol Chem*. 2004. doi:10.1074/jbc.M305884200. PMID: 14534310.
2. RCSB Protein Data Bank. 1OHW: 4-aminobutyrate aminotransferase inactivated by gamma-vinyl GABA (2.3 Å). Accessed 1 January 2027.
3. UniProt P80404 (human 4-aminobutyrate aminotransferase, mitochondrial); ChEMBL target CHEMBL2044 (4-aminobutyrate aminotransferase, mitochondrial, Homo sapiens) — verified live 1 January 2027.
4. PubChem compound records: vigabatrin CID 5665; metformin CID 4091. Accessed 1 January 2027.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on chain-A vigabatrin in 1OHW, are retained in the project workspace (`hidden_files/dock-HP-309-2027-01-01.json`, `health-papers-agent/extra-HP-309.json`) and are available from the author on request. No new experimental data were generated.
