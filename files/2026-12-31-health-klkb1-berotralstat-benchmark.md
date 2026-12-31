# The Most Potent Recorded Lead Docks Near-Worst: A Plasma Kallikrein Benchmark Against Berotralstat on 5TJX

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 31 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Plasma kallikrein releases bradykinin from high-molecular-weight kininogen, and its uncontrolled activity causes the swelling attacks of hereditary angioedema; berotralstat is an approved oral plasma kallikrein inhibitor for attack prophylaxis. We asked whether a standard automated docking pipeline can benchmark plasma kallikrein ligands against berotralstat. Identity audit passed: UniProt P03952 (human plasma kallikrein, 638 residues), ChEMBL target CHEMBL2000 (plasma kallikrein, Homo sapiens), 58 bioactivities retrieved. Benchmark docking used PDB 5TJX, the 1.41 Å human plasma kallikrein protease domain in complex with a macrocyclic inhibitor, centred on the co-crystallised ligand. Four pipeline leads docked at -8.52 to -10.39 kcal/mol; berotralstat scored -9.16 and metformin -5.43 as negative control. The best lead, CHEMBL4875151 (-10.39, recorded IC50 0.3 nM), leads berotralstat by 1.23 kcal/mol, inside Vina's ±1-2 kcal/mol noise, so no beat is proven. The ranking also inverts recorded potency: the most potent recorded lead, CHEMBL5283976 (Ki 0.1 nM, similarity 0.679), docked at -8.97, worse than berotralstat. The claim would be refuted if a single-format plasma kallikrein assay reproduced the docked order, including CHEMBL4875151 separating from berotralstat.

**Keywords:** plasma kallikrein; KLKB1; berotralstat; hereditary angioedema; bradykinin; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

Plasma kallikrein is a serine protease of the contact system; it cleaves high-molecular-weight kininogen to release bradykinin, a potent vasodilator and permeability factor. In hereditary angioedema, deficient C1-inhibitor control lets kallikrein activity run unchecked and bradykinin drives recurrent swelling attacks, including potentially fatal laryngeal attacks. Berotralstat (BCX7353) is a potent, selective, orally bioavailable plasma kallikrein inhibitor developed by structure-guided design for attack prophylaxis [1]. Selectivity is the hard part of this target class: plasma kallikrein resembles other serine proteases, and a docking score against one protease says nothing about the rest of the panel. Macrocyclic inhibitors, the chemotype in the structure used here, were themselves designed from a co-crystal structure of a small-molecule kallikrein inhibitor [2]. This paper asks whether an automated pipeline can rank kallikrein ligands against berotralstat, or whether it merely reorders noise.

**Hypothesis (falsifiable).** A standard automated docking pipeline can benchmark plasma kallikrein ligands against berotralstat well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one inhibitor-bound protease conformation; they cannot establish protease inhibition, bradykinin suppression, attack prevention or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 31 December 2026 plus the computation below. Every reference was verified against its PubMed or RCSB record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing kallikrein or hereditary angioedema; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The pipeline was run on 31 December 2026 with target "Plasma kallikrein (KLKB1)" and query compound berotralstat. Identity audit passed. UniProt resolved to P03952, human plasma kallikrein. ChEMBL target CHEMBL2000 was verified as plasma kallikrein, Homo sapiens. Fifty-eight bioactivities were retrieved, giving 26 ranked leads. The top four non-query leads were CHEMBL5283976 (similarity to berotralstat 0.679, recorded Ki 0.1 nM), CHEMBL5803879 (0.155, recorded IC50 0.3 nM), CHEMBL4875151 (0.164, recorded IC50 0.3 nM) and CHEMBL6083089 (0.167, recorded IC50 0.2 nM). Recorded values are ChEMBL assay records, not measurements made here, and Ki and IC50 records are not head-to-head comparable.

### 2.3 Benchmark re-dock with controls

Structure 5TJX is the human plasma kallikrein protease domain in complex with a macrocyclic inhibitor (ligand GBT) at 1.41 Å [2]. HETATM audit: GBT (chain A) is the only drug-like hetero group; two phosphate ions were excluded from centre selection. The grid centre (-11.27, -2.37, -15.77) is the chain-A GBT centroid. A berotralstat co-crystal structure (7N7X) exists but was not available in PDB format to this pipeline, so 5TJX was used and that substitution is stated, not hidden. Compounds: the four pipeline leads above; berotralstat (PubChem CID 137528262) as reference drug; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported, identical for every compound. RDKit PAINS (A/B/C) screening found no alerts in any docked compound.

### 2.4 Honesty limits

Vina scores carry roughly ±1-2 kcal/mol noise, larger than the headline margin. The receptor is one rigid macrocycle-bound protease conformation with engineered mutations; the S1 pocket flexibility, selectivity against related proteases, oral exposure and bradykinin-pathway effects are all unmodelled. No protease, plasma, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL4875151 | pipeline lead, similarity 0.164, recorded IC50 0.3 nM | -10.39 | 441.5 | 2.72 | none |
| CHEMBL5803879 | pipeline lead, similarity 0.155, recorded IC50 0.3 nM | -9.95 | 545.5 | 3.00 | none |
| Berotralstat | reference drug | -9.16 | 562.6 | 5.70 | none |
| CHEMBL5283976 | pipeline lead, similarity 0.679, recorded Ki 0.1 nM | -8.97 | 512.6 | 3.91 | none |
| CHEMBL6083089 | pipeline lead, similarity 0.167, recorded IC50 0.2 nM | -8.52 | 575.1 | 3.35 | none |
| Metformin | negative control | -5.43 | 129.2 | -1.24 | none |

Three readings are honest and one is not. First, separation from the negative control works: every kallikrein ligand docks between -8.52 and -10.39, well clear of metformin at -5.43. Second, no lead beats berotralstat beyond noise: the best margin is 1.23 kcal/mol, inside the ±1-2 kcal/mol band, and berotralstat's high logP (5.70) did not buy it the best score, so size and lipophilicity do not explain the order. Third, the ranking inverts recorded potency at the top: the lead most similar to berotralstat and most potent on record (CHEMBL5283976, Ki 0.1 nM) docks worse than berotralstat itself, while two 0.3 nM leads dock best. The dishonest reading would be "CHEMBL4875151 beats berotralstat and is an angioedema candidate." The honest claim template is: "Four sub-nanomolar kallikrein ligands docked around berotralstat at 5TJX with no proven beat and an inverted potency order; selectivity and exposure remain untested."

## 4. Discussion

The reframe is that for a solved-potency protease, the score has nothing left to rank. Every compound here is already sub-nanomolar on record; their differences in the clinic would come from selectivity, oral exposure, half-life and safety, exactly the properties berotralstat was optimised for by structure-guided design [1] and exactly the properties absent from this table. The inverted order is the warning: if docking cannot place a 0.1 nM Ki lead ahead of the approved drug on a 1.41 Å structure, its 1.23 kcal/mol margin for another lead is not evidence. Two correctable choices follow. First, benchmark reports should compare docked order against recorded potency order and print the inversion when it occurs. Second, structure substitutions, like 5TJX for the berotralstat complex 7N7X here, should be stated in Methods, because the pocket conformation belongs to a different chemotype.

Testable hypotheses: (i) in a single-format plasma kallikrein assay, the compounds separate by recorded potency, not docked order; (ii) CHEMBL4875151 does not separate from berotralstat at equal concentration; (iii) against a serine-protease selectivity panel, the leads are less selective than berotralstat. An 8-12-week validation path for a university biochemistry laboratory: weeks 1-3, establish a kallikrein activity assay with berotralstat control; weeks 4-7, dose-response for the leads; weeks 8-10, selectivity counter-screens; weeks 11-12, write up with the inversion stated. Only a compound separating from berotralstat in the same assay, with acceptable selectivity, earns further work.

## 5. Limitations

1. One macrocycle-bound protease conformation (5TJX, 1.41 Å, engineered construct); the berotralstat complex 7N7X was not available in PDB format to this pipeline.
2. The best margin over berotralstat is 1.23 kcal/mol, inside Vina ±1-2 kcal/mol noise; no beat is proven.
3. Docked order inverts recorded potency at the top; Ki and IC50 records come from source assays not re-audited here.
4. Selectivity, oral exposure, bradykinin suppression and safety cannot be inferred from docking.
5. No laboratory data of any kind were generated; nothing here is evidence of kallikrein inhibition, attack prevention or safety.
6. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses kallikrein; that gap is named, not filled.

## 6. Conclusion

At an audited plasma kallikrein centre, four sub-nanomolar leads docked around berotralstat with no proven beat, clear of the negative control, while the most potent recorded lead docked near-worst. Potency is solved; selectivity and exposure are the question. Docking is triage, not proof; the protease assay, with a selectivity panel, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission. **Exact change:** require publicly funded computational protease reports to print docked order against recorded potency order, state structure substitutions, and forbid candidate claims when the order inverts. **Reversal condition:** if independent audits show such reporting is routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): hereditary angioedema patients, for whom an untreated laryngeal attack can be fatal, are harmed when a noise margin is sold as a better drug and scarce laboratory resources follow it. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for angioedema policy, and no classical authority addressed kallikrein). Honest order reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Krishnan R, et al. Berotralstat (BCX7353): Structure-Guided Design of a Potent, Selective, and Oral Plasma Kallikrein Inhibitor to Prevent Attacks of Hereditary Angioedema (HAE). *J Med Chem*. 2021;64:12453-12468. doi:10.1021/acs.jmedchem.1c00511. PMID: 34436898.
2. Li Z, et al. Structure-Guided Design of Novel, Potent, and Selective Macrocyclic Plasma Kallikrein Inhibitors. *ACS Med Chem Lett*. 2017;8:185-190. doi:10.1021/acsmedchemlett.6b00384. PMID: 28197309.
3. RCSB Protein Data Bank. 5TJX: Structure of human plasma kallikrein (1.41 Å). Accessed 31 December 2026.
4. UniProt P03952 (human plasma kallikrein); ChEMBL target CHEMBL2000 (plasma kallikrein, Homo sapiens) — verified live 31 December 2026.
5. PubChem compound records: berotralstat CID 137528262; metformin CID 4091. Accessed 31 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on chain-A GBT in 5TJX, are retained in the project workspace (`hidden_files/dock-HP-277-2026-12-31.json`, `health-papers-agent/extra-HP-277.json`) and are available from the author on request. No new experimental data were generated.
