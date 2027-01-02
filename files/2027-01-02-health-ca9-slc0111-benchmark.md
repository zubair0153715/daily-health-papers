# Docked at a Sugar, Not the Zinc: A Carbonic Anhydrase IX Benchmark Where the Automated Centre Was a Glycan 21 Angstroms From the Active Site

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2 January 2027
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Carbonic anhydrase IX (CA9) is a hypoxia-induced, zinc-dependent enzyme that helps solid tumours regulate pH, and SLC-0111 is an investigational CA9 inhibitor, not an approved drug. We asked whether a standard automated docking pipeline can benchmark CA9 ligands against SLC-0111. Identity audit passed: UniProt Q16790 (human carbonic anhydrase 9), ChEMBL target CHEMBL3594 (carbonic anhydrase 9, Homo sapiens, single protein), 60 bioactivities retrieved, 26 ranked leads. The pipeline docked into PDB 6Y74, the 1.53 Å human CA9 catalytic domain, but its auto-picked grid centre (-2.55, -4.65, 13.93) is the centroid of an NAG glycan sugar, about 21 Å from the catalytic zinc at (1.44, 5.34, 31.62). At that wrong centre SLC-0111 scored -5.69 kcal/mol. Re-docking at the zinc, same protocol, four pipeline leads scored -6.60 to -7.91, SLC-0111 -7.38, acetazolamide -6.25 and metformin -5.25 as negative control. The best lead margin over SLC-0111 is 0.53 kcal/mol, inside Vina's ±1-2 kcal/mol noise, so no beat is proven. The claim would be refuted if a CA9 enzyme assay showed the best lead separating from SLC-0111 by more than the docked margin while glycan-centred docking predicted the same ranking as zinc-centred docking.

**Keywords:** carbonic anhydrase IX; CA9; SLC-0111; hypoxic tumours; molecular docking; AutoDock Vina; glycan centre; benchmark

---

## 1. Introduction

Carbonic anhydrase IX, encoded by CA9, is a membrane enzyme induced under hypoxia that catalyses carbon dioxide hydration at the tumour cell surface and supports pH regulation in solid tumours. Its catalytic site contains a zinc ion, and sulfonamide inhibitors such as SLC-0111 bind at that zinc. SLC-0111 is investigational; it is a reference compound here, not an approved standard of care, and that status is stated honestly. Structure 6Y74 is the human CA9 catalytic domain at 1.53 Å [1], so on paper this is an easy docking case: high resolution, known metal site, known inhibitor class. This paper tests whether the pipeline's centre selection, not just its docking, survives audit.

**Hypothesis (falsifiable).** A standard automated docking pipeline can benchmark CA9 ligands against SLC-0111 well enough to prioritise candidates for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one catalytic-domain conformation; they cannot establish enzyme inhibition, isoform selectivity, anticancer activity or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 2 January 2027 plus the computation below. Every reference was verified against its RCSB or database record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing carbonic anhydrase IX or SLC-0111; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The pipeline was run on 2 January 2027 with target "Carbonic anhydrase 9 (CA9)" and query compound SLC-0111. Identity audit passed. UniProt resolved to Q16790, human carbonic anhydrase 9. ChEMBL target CHEMBL3594 was verified as "Carbonic anhydrase 9", Homo sapiens, single protein, component accession Q16790. Sixty bioactivities were retrieved, giving 26 ranked leads. The top four non-query leads were CHEMBL4516072 (similarity to SLC-0111 0.392, recorded Kd 0.012 nM), CHEMBL4462447 (0.351, Kd 0.012 nM), CHEMBL4567746 (0.314, Kd 0.03 nM) and CHEMBL4446249 (0.312, Kd 0.059 nM). Recorded Kd values are ChEMBL assay records, not measurements made here, and their picomolar scale is itself a reason to treat them as source-assay values requiring re-audit.

### 2.3 Centre audit and corrected re-dock

Structure 6Y74 is the human carbonic anhydrase IX catalytic domain at 1.53 Å [1]. It has no co-crystallised drug-like inhibitor. Non-water hetero groups are acetate (ACT), chloride, glycans (NAG, BMA) and two zinc ions. The pipeline's auto-picked centre (-2.55, -4.65, 13.93) matches exactly the centroid of NAG chain C residue 1, a glycan sugar. The catalytic zinc in chain A sits at (1.44, 5.34, 31.62), about 21 Å away. Pipeline docking at the glycan centre gave SLC-0111 -5.71 kcal/mol and leads -5.21 to -6.05; those numbers describe a sugar surface, not the active site, and are reported only as the failure record. The corrected benchmark re-docked the same compounds centred on the chain-A zinc: the four pipeline leads, SLC-0111 (PubChem CID 310360) as reference compound, acetazolamide (CID 1986) as a known carbonic anhydrase inhibitor control, and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported, identical for every compound. RDKit PAINS (A/B/C) screening found no alerts in any docked compound.

### 2.4 Honesty limits

Vina scores carry roughly ±1-2 kcal/mol noise, larger than the lead margins here. Vina does not model zinc coordination chemistry properly, so sulfonamide-zinc binding is approximated, not computed. The receptor is one rigid catalytic-domain conformation; hypoxia context, membrane context, isoform selectivity over CA1/CA2, metabolism and exposure are unmodelled. SLC-0111 is investigational; nothing here compares against an approved therapy. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina at zinc (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL4462447 | pipeline lead, similarity 0.351, recorded Kd 0.012 nM | -7.91 | 438.3 | 2.09 | none |
| CHEMBL4516072 | pipeline lead, similarity 0.392, recorded Kd 0.012 nM | -7.68 | 359.4 | 1.33 | none |
| SLC-0111 | reference compound (investigational) | -7.38 | 309.3 | 2.12 | none |
| CHEMBL4446249 | pipeline lead, similarity 0.312, recorded Kd 0.059 nM | -6.81 | 284.3 | -0.23 | none |
| CHEMBL4567746 | pipeline lead, similarity 0.314, recorded Kd 0.03 nM | -6.60 | 298.3 | -0.14 | none |
| Acetazolamide | known CA inhibitor control | -6.25 | 222.3 | -0.86 | none |
| Metformin | negative control | -5.25 | 129.2 | -1.24 | none |

Three readings are honest and one is not. First, centre choice changes the answer by more than the claimed margins: SLC-0111 moves from -5.69 at the glycan to -7.38 at the zinc, a 1.69 kcal/mol shift from centre selection alone. Second, at the correct centre, separation from the negative control works, and the known inhibitor acetazolamide sits between the leads and metformin, as expected for a smaller, non-selective inhibitor. Third, no lead beats SLC-0111 beyond noise: the best margin is 0.53 kcal/mol, inside Vina noise. The dishonest reading would be "CHEMBL4462447 beats SLC-0111 and is a hypoxic-tumour candidate," especially if quoted from the glycan-centred run. The honest claim template is: "Four CA9 leads docked around SLC-0111 at the catalytic zinc with no proven beat, after the automated centre was caught on a glycan; an enzyme assay must decide."

## 4. Discussion

The reframe is that glycoprotein structures need a glycan exclusion in centre selection before they need a docking engine. CA9 is glycosylated, and any largest-hetero-group heuristic will pick sugar over zinc because the zinc is a single atom and the sugar is fourteen. The fix is mechanical: exclude glycan residues (NAG, BMA, MAN and related sugars), waters, buffers and ions from centre candidates, and when the known site is a catalytic metal, centre on the metal and say so. Two further rules follow. First, report the centre residue identity in every docking table; a centre without a name is unauditable. Second, when a structure has no drug-like co-crystallised ligand, that absence must be stated, because apo and glycan-only structures are exactly where auto-centring fails silently.

Testable hypotheses: (i) in a single-format CA9 enzyme assay, CHEMBL4462447 does not separate from SLC-0111 by more than the docked margin; (ii) glycan-excluded centre selection changes pipeline rankings on glycosylated targets but not on non-glycosylated ones; (iii) none of the leads shows CA9-over-CA2 selectivity predictable from this table. An 8-12-week validation path for a university pharmacology laboratory: weeks 1-3, establish a CA9 enzyme assay with SLC-0111, acetazolamide and metformin controls; weeks 4-7, dose-response for the four leads; weeks 8-10, CA2 counter-screen for selectivity; weeks 11-12, write up with the centre-audit limit stated. Only a compound that inhibits CA9 in vitro earns further work.

## 5. Limitations

1. One CA9 catalytic-domain conformation (6Y74, 1.53 Å) with no co-crystallised inhibitor; the corrected centre is the catalytic zinc, not a ligand centroid.
2. The pipeline's original glycan-centred scores are invalid as active-site evidence and are reported only as a failure record.
3. The best lead margin over SLC-0111 is 0.53 kcal/mol, inside Vina ±1-2 kcal/mol noise; no beat is proven. Zinc coordination is approximated by Vina, not modelled.
4. Recorded picomolar Kd values come from source assays that were not re-audited here.
5. SLC-0111 is investigational, not an approved therapy; no clinical comparison is made.
6. No laboratory data of any kind were generated; nothing here is evidence of enzyme inhibition, anticancer efficacy or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses carbonic anhydrase IX; that gap is named, not filled.

## 6. Conclusion

At an audited zinc centre, four CA9 leads docked around SLC-0111 with no proven beat, clear of the negative control, after the automated pipeline had centred its grid on a glycan sugar 21 Å from the active site. Docking is triage, not proof; the enzyme assay decides, and the centre audit decides whether the table means anything at all.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission. **Exact change:** require publicly funded computational drug-discovery reports to name the grid-centre residue and its distance to the known active site, and to withdraw candidate claims when the centre is a glycan, buffer or water. **Reversal condition:** if independent audits show named-centre reporting is routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients are harmed when scarce laboratory resources chase rankings computed at a sugar. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for oncology policy, and no classical authority addressed carbonic anhydrase IX). Named-centre reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Koruza K, Murray AB, Mahon BP, et al. Biophysical Characterization of Cancer-Related Carbonic Anhydrase IX. *Int J Mol Sci*. 2020;21:5277. doi:10.3390/ijms21155277. RCSB PDB 6Y74, 1.53 Å.
2. RCSB Protein Data Bank. 6Y74: X-ray crystal structure of human carbonic anhydrase IX catalytic domain (1.53 Å). Accessed 2 January 2027.
3. UniProt Q16790 (human carbonic anhydrase 9); ChEMBL target CHEMBL3594 (carbonic anhydrase 9, Homo sapiens) — verified live 2 January 2027.
4. PubChem compound records: SLC-0111 CID 310360; acetazolamide CID 1986; metformin CID 4091. Accessed 2 January 2027.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the glycan-centre failure record and the zinc-centred re-dock, are retained in the project workspace (`hidden_files/dock-HP-298-2027-01-02.json`, `health-papers-agent/extra-HP-298.json`) and are available from the author on request. No new experimental data were generated.
