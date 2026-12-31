# Topotecan Docked Twice, 0.42 kcal/mol Apart: A TOP1 Benchmark on 1K4T and the PAINS Alert on an Approved Drug

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 31 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

DNA topoisomerase I (TOP1) relieves DNA supercoiling by transiently cleaving one strand, and topotecan kills cancer cells by trapping that cleavage complex. We asked whether a standard automated docking pipeline can benchmark TOP1 ligands against topotecan. Identity audit passed: UniProt P11387 (human DNA topoisomerase 1, 765 residues), ChEMBL target CHEMBL1781 (DNA topoisomerase 1, Homo sapiens), 52 bioactivities retrieved. Benchmark docking used PDB 1K4T, the 2.1 Å TOP1-DNA-topotecan cleavage complex, centred on the co-crystallised topotecan with the DNA retained. Four pipeline leads docked at -9.53 to -10.36 kcal/mol; topotecan from PubChem scored -9.53 and metformin -5.10 as negative control. The best lead, CHEMBL10741 (-10.36, recorded IC50 38 nM), leads topotecan by 0.83 kcal/mol, inside Vina's ±1-2 kcal/mol noise. The calibration finding is that topotecan rediscovered in ChEMBL (CHEMBL84, similarity 1.0) scored -9.95, so the same drug disagreed with itself by 0.42 kcal/mol across database representations, and both representations triggered a PAINS mannich alert despite topotecan being an approved drug. The claim would be refuted if harmonised topotecan representations reproduced one score and a single-format cleavage-complex assay then separated a lead from topotecan.

**Keywords:** topoisomerase I; TOP1; topotecan; camptothecin; cleavage complex; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

Topoisomerase I releases DNA supercoiling by cleaving and rejoining one strand through a covalent phosphotyrosyl intermediate. Camptothecin-class drugs such as topotecan intercalate at the cleavage site, mimic a DNA base pair and prevent religation, converting a repair enzyme into a source of lethal DNA damage [1]. The binding site is therefore a protein-DNA interface, not a protein pocket alone, which makes TOP1 a strict test of automated docking: strip the DNA or centre on the wrong hetero group and the numbers describe the wrong question. This paper also overlaps a same-day rotation-series TOP1 paper from the same workspace; the overlap is stated openly, and this benchmark's distinct contribution is the cross-database self-control and the PAINS alert on the approved reference drug, neither of which that paper reported.

**Hypothesis (falsifiable).** A standard automated docking pipeline can benchmark TOP1 ligands against topotecan well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one trapped cleavage-complex conformation; they cannot establish cleavage-complex stabilisation, cytotoxicity or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 31 December 2026 plus the computation below. Every reference was verified against its PubMed or RCSB record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing topoisomerases or camptothecins; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The pipeline was run on 31 December 2026 with target "DNA topoisomerase 1 (TOP1)" and query compound topotecan. Identity audit passed. UniProt resolved to P11387, human DNA topoisomerase 1. ChEMBL target CHEMBL1781 was verified as DNA topoisomerase 1, Homo sapiens. Fifty-two bioactivities were retrieved, giving 26 ranked leads. The top four non-query leads were CHEMBL10741 (similarity to topotecan 0.700, recorded IC50 38 nM), CHEMBL84 (similarity 1.0, recorded IC50 21 nM), CHEMBL65/camptothecin (0.657, recorded IC50 25 nM) and CHEMBL307794 (0.616, recorded IC50 27 nM). A similarity of 1.0 identifies CHEMBL84 as topotecan itself; its molecular weight (421.5) and logP (1.85) match the PubChem control exactly. Recorded values are ChEMBL assay records, not measurements made here, and their formats were not re-audited.

### 2.3 Benchmark re-dock with controls

Structure 1K4T is human TOP1 covalently joined to a 22-base-pair DNA duplex and bound to topotecan at 2.1 Å [1]. HETATM audit: topotecan (TTC, chain D, 31 atoms) is the drug site; DNA-derived groups (TGP, TTG), the catalytic phosphotyrosine (PTR 723) and a buffer molecule (PG4) were excluded from centre selection, and the DNA was retained because the site is a protein-DNA interface. The grid centre (21.26, -3.52, 28.11) is the chain-D TTC centroid. Compounds: the four pipeline leads above; topotecan (PubChem CID 60700) as reference drug; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported, identical for every compound. RDKit PAINS (A/B/C) screening flagged a mannich alert on both topotecan representations and on no other compound.

### 2.4 Honesty limits

Vina scores carry roughly ±1-2 kcal/mol noise, larger than every margin here. The receptor is one rigid trapped cleavage complex; lactone-carboxylate equilibrium, efflux, plasma protein binding and the DNA-damage response are all unmodelled. No cleavage, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL10741 | pipeline lead, similarity 0.700, recorded IC50 38 nM | -10.36 | 362.4 | 2.39 | none |
| CHEMBL307794 | pipeline lead, similarity 0.616, recorded IC50 27 nM | -10.25 | 392.4 | 1.81 | none |
| CHEMBL84 (topotecan, ChEMBL) | pipeline lead, similarity 1.0, recorded IC50 21 nM | -9.95 | 421.5 | 1.85 | mannich |
| CHEMBL65 (camptothecin) | pipeline lead, similarity 0.657, recorded IC50 25 nM | -9.53 | 348.4 | 2.08 | none |
| Topotecan (PubChem) | reference drug (co-crystal ligand) | -9.53 | 421.5 | 1.85 | mannich |
| Metformin | negative control | -5.10 | 129.2 | -1.24 | none |

Three readings are honest and one is not. First, separation from the negative control works: every camptothecin-class ligand docks between -9.53 and -10.36, well clear of metformin at -5.10. Second, no lead beats topotecan beyond noise: the best margin is 0.83 kcal/mol, and the recorded potencies run the other way, with the best-docking lead the weakest recorded (38 nM) and topotecan recorded at 21 nM. Third, the calibration warnings: topotecan scored -9.95 from ChEMBL and -9.53 from PubChem, a 0.42 kcal/mol self-gap for one molecule, and both copies carry a PAINS mannich alert, showing that an alert on an approved drug is a design constraint for assays, not a verdict. The dishonest reading would be "CHEMBL10741 beats topotecan." The honest claim template is: "Camptothecin leads docked within noise of topotecan at 1K4T, topotecan disagreed with itself by 0.42 kcal/mol, and its PAINS alert did not stop it being a drug."

## 4. Discussion

The reframe is that at a mature, structure-defined site, docking has little left to rank and much to misreport. The camptothecin class was optimised against this interface for decades; recorded potency differences of 21-38 nM are far below what a rigid score can resolve, and the clinically decisive properties, lactone stability, efflux and tumour exposure, are not in the structure. The self-gap and the PAINS alert are the transferable lessons. A benchmark that docks its reference from one database and its leads from another can manufacture margins of the size seen here, and a PAINS filter applied as an automatic exclusion would have deleted the approved drug while keeping every lead. Two correctable choices follow: same-source controls with the self-gap printed beside claimed margins, and PAINS alerts reported as assay-design constraints rather than filters.

Testable hypotheses: (i) harmonising the two topotecan representations collapses the 0.42 kcal/mol self-gap; (ii) in a single-format TOP1 cleavage-complex assay, the leads separate by recorded potency, not docked order; (iii) the mannich alert does not produce assay interference for topotecan under standard controls. An 8-12-week validation path for a university biochemistry laboratory: weeks 1-3, establish a plasmid-relaxation or cleavage assay with topotecan control; weeks 4-7, dose-response for the leads; weeks 8-10, counter-screens for assay interference; weeks 11-12, write up with the self-gap stated. Only a compound separating from topotecan in the same assay earns further work.

## 5. Limitations

1. One trapped cleavage-complex conformation (1K4T, 2.1 Å); other TOP1 states and resistance mutations were not modelled.
2. Topotecan disagreed with itself by 0.42 kcal/mol across representations; the best lead margin is 0.83 kcal/mol, inside Vina noise.
3. Recorded IC50 values (21-38 nM) come from source assays whose formats were not re-audited here.
4. This benchmark overlaps a same-day rotation-series TOP1 paper from the same workspace; the distinct findings are the self-gap and the PAINS alert.
5. Lactone equilibrium, efflux, exposure and DNA-damage response cannot be inferred from docking.
6. No laboratory data of any kind were generated; nothing here is evidence of cleavage-complex stabilisation, anticancer efficacy or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses topoisomerases; that gap is named, not filled.

## 6. Conclusion

At an audited TOP1-DNA centre, camptothecin leads docked within noise of topotecan, clear of the negative control but unrankable among themselves, while topotecan scored 0.42 kcal/mol apart from two sources and carried a PAINS alert. Docking is triage, not proof; the cleavage assay, with a same-source control, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission. **Exact change:** require publicly funded computational oncology reports to print the reference drug's cross-database self-gap and PAINS alerts beside claimed margins, and to forbid automatic PAINS exclusion of approved-drug scaffolds. **Reversal condition:** if independent audits show such reporting is routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): cancer patients are harmed when a representation artefact is sold as a better drug and scarce laboratory resources follow it. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for oncology policy, and no classical authority addressed topoisomerases). Honest self-controls are how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Staker BL, Hjerrild K, Feese MD, Behnke CA, Burgin AB Jr, Stewart L. The mechanism of topoisomerase I poisoning by a camptothecin analog. *Proc Natl Acad Sci USA*. 2002;99:15387-15392. doi:10.1073/pnas.242259599. PMID: 12426403.
2. RCSB Protein Data Bank. 1K4T: Human DNA topoisomerase I in complex with topotecan and a 22-base-pair DNA duplex (2.1 Å). Accessed 31 December 2026.
3. UniProt P11387 (human DNA topoisomerase 1); ChEMBL target CHEMBL1781 (DNA topoisomerase 1, Homo sapiens) — verified live 31 December 2026.
4. PubChem compound records: topotecan CID 60700; metformin CID 4091. Accessed 31 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on chain-D TTC in 1K4T and both topotecan dockings, are retained in the project workspace (`hidden_files/dock-HP-285-2026-12-31.json`, `health-papers-agent/extra-HP-285.json`) and are available from the author on request. No new experimental data were generated.
