# The Positive Control Was a Salt and Would Not Dock: An LTA4H Benchmark Against Ubenimex

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2 January 2027
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Leukotriene A-4 hydrolase (LTA4H) produces leukotriene B4, a pro-inflammatory mediator, and also has aminopeptidase activity. Ubenimex (bestatin) is an aminopeptidase inhibitor used here as reference compound; it is not an approved LTA4H therapy for inflammation. We asked whether a standard automated docking pipeline can benchmark LTA4H ligands against ubenimex. Identity audit passed: UniProt P09960 (human leukotriene A-4 hydrolase), ChEMBL target CHEMBL4618 (leukotriene A-4 hydrolase, Homo sapiens, single protein), 60 bioactivities retrieved, 26 ranked leads. Benchmark docking used PDB 3U9W, the 1.25 Å human LTA4H structure in complex with inhibitor SC-57461A, centred on the co-crystallised ligand. Four pipeline leads docked at -9.81 to -12.15 kcal/mol; ubenimex scored -8.96 and metformin -6.49 as negative control. The intended positive control DG-051, a known LTA4H inhibitor, could not be docked at all: its PubChem entry has two fragments, a salt form, and ligand preparation requires one fragment. The best lead margin over ubenimex is 3.19 kcal/mol, but ubenimex is a weak, non-selective reference and the positive control is missing, so no win is proven. The claim would be refuted if a single-format LTA4H enzyme assay, with DG-051 correctly ranking as a potent inhibitor, showed the best lead separating from ubenimex by the docked margin.

**Keywords:** leukotriene A-4 hydrolase; LTA4H; ubenimex; bestatin; inflammation; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

Leukotriene A-4 hydrolase, encoded by LTA4H, is a zinc-dependent bifunctional enzyme: it converts leukotriene A4 to leukotriene B4, a potent neutrophil chemoattractant, and it also cleaves peptides as an aminopeptidase. Inhibiting its hydrolase activity is a long-standing anti-inflammatory strategy. Ubenimex, also called bestatin, is an aminopeptidase inhibitor; it is a reference compound here, not an approved LTA4H therapy for inflammation, and that status is stated honestly. Structure 3U9W is human LTA4H in complex with inhibitor SC-57461A at 1.25 Å [1], an excellent-resolution structure. This paper tests whether a large docked margin over a weak reference survives audit when the positive control cannot even be prepared.

**Hypothesis (falsifiable).** A standard automated docking pipeline can benchmark LTA4H ligands against ubenimex well enough to prioritise candidates for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one enzyme conformation; they cannot establish hydrolase inhibition, aminopeptidase selectivity, anti-inflammatory activity or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 2 January 2027 plus the computation below. Every reference was verified against its RCSB or database record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing leukotriene A-4 hydrolase or ubenimex; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The pipeline was run on 2 January 2027 with target "Leukotriene A-4 hydrolase (LTA4H)" and query compound ubenimex. Identity audit passed. UniProt resolved to P09960, human leukotriene A-4 hydrolase. ChEMBL target CHEMBL4618 was verified as "Leukotriene A-4 hydrolase", Homo sapiens, single protein, component accession P09960. Sixty bioactivities were retrieved, giving 26 ranked leads. The top four non-query leads were CHEMBL5806002 (similarity to ubenimex 0.167, recorded IC50 0.17 nM), CHEMBL6045833 (0.178, IC50 0.16 nM), CHEMBL5791547 (0.162, IC50 0.15 nM) and CHEMBL5973813 (0.167, IC50 0.17 nM). Similarities are low: these leads are not analogues of ubenimex. Two leads, CHEMBL5806002 and CHEMBL5973813, share molecular weight (409.5) and logP (1.77) and the same recorded IC50, consistent with close analogues or stereoisomers in the source series. Recorded IC50 values are ChEMBL source-assay records, not measurements made here.

### 2.3 Benchmark re-dock with controls

Structure 3U9W is human LTA4H in complex with inhibitor SC-57461A at 1.25 Å [1]. HETATM audit: the drug-like hetero group is that inhibitor (28P, chain A, 24 atoms); other non-water groups are the catalytic zinc, ytterbium ions from crystallisation, imidazole, glycerol, acetate and chloride. The grid centre (28.64, 1.61, 1.56) is the 28P centroid. Compounds: the four pipeline leads; ubenimex (PubChem CID 72172) as reference compound; DG-051 (CID 44818987), a known LTA4H inhibitor, as intended positive control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported, identical for every compound. RDKit PAINS (A/B/C) screening found no alerts in any compound. DG-051 failed ligand preparation: its PubChem structure has two fragments, a salt form, and the preparation step requires exactly one fragment. No score exists for it and none is invented; stripping the counterion would be a different, undocumented preparation choice and was not done silently.

### 2.4 Honesty limits

Vina scores carry roughly ±1-2 kcal/mol noise. Vina does not model zinc coordination properly, and LTA4H is a zinc enzyme. The receptor is one rigid conformation; the enzyme's two activities, hydrolase and aminopeptidase, are not distinguished by one docking table. Ubenimex is a weak, non-selective reference for this target; a margin over it is a low bar. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL6045833 | pipeline lead, similarity 0.178, recorded IC50 0.16 nM | -12.15 | 366.5 | 3.16 | none |
| CHEMBL5791547 | pipeline lead, similarity 0.162, recorded IC50 0.15 nM | -10.55 | 444.5 | 4.22 | none |
| CHEMBL5973813 | pipeline lead, similarity 0.167, recorded IC50 0.17 nM | -10.30 | 409.5 | 1.77 | none |
| CHEMBL5806002 | pipeline lead, similarity 0.167, recorded IC50 0.17 nM | -9.81 | 409.5 | 1.77 | none |
| Ubenimex | reference compound | -8.96 | 308.4 | 0.53 | none |
| Metformin | negative control | -6.49 | 129.2 | -1.24 | none |
| DG-051 | intended positive control | not docked — two-fragment salt entry | 426.3 | 5.26 | none |

Three readings are honest and one is not. First, separation from the negative control works for every lead and for ubenimex. Second, the positive control is absent: DG-051 could not be prepared because its database entry is a salt, so this table has no known potent LTA4H inhibitor to calibrate against. Third, the 3.19 kcal/mol best margin is over ubenimex, a weak aminopeptidase reference, not over a potent LTA4H inhibitor; beating a low bar by a lot is still beating a low bar. The dishonest reading would be "CHEMBL6045833 beats ubenimex by 3.19 kcal/mol and is an anti-inflammatory candidate." The honest claim template is: "Four LTA4H leads docked well beyond a weak reference at 3U9W, with the positive control undockable as a salt; an enzyme assay with DG-051 correctly ranked must decide."

## 4. Discussion

The reframe is that database salt forms are a preparation step, not a detail. PubChem entries for many known inhibitors are salts; a pipeline that requires one fragment will silently lose exactly the well-known controls it most needs, while keeping novel leads that happen to be neutral. Two correctable choices follow. First, salt stripping must be an explicit, logged preparation step: keep the largest organic fragment, record the removed counterion, and apply the same rule to leads and controls. Second, a benchmark table without a working positive control must say so in its abstract, because margins without calibration are uninterpretable. Reference choice matters for the same reason: ubenimex tests aminopeptidase chemistry, while the therapeutic claim is about hydrolase inhibition, and one table cannot serve both without saying which activity is meant.

Testable hypotheses: (i) in a single-format LTA4H hydrolase assay, DG-051 ranks as a potent inhibitor and the lead-versus-ubenimex separation is smaller than the docked margin implies; (ii) logged salt stripping restores DG-051 docking without changing lead scores; (iii) the leads inhibit hydrolase and aminopeptidase activities differently, which this table cannot predict. An 8-12-week validation path for a university pharmacology laboratory: weeks 1-3, establish LTA4H hydrolase and aminopeptidase assays with ubenimex, DG-051 and metformin controls; weeks 4-7, dose-response for the four leads in both assays; weeks 8-10, leukotriene B4 production in a cell system; weeks 11-12, write up with the missing-control limit stated. Only a compound that inhibits LTA4H in vitro, in an assay where DG-051 ranks correctly, earns further work.

## 5. Limitations

1. One LTA4H conformation (3U9W, 1.25 Å); hydrolase versus aminopeptidase activity was not distinguished.
2. The intended positive control DG-051 could not be docked because its PubChem entry is a two-fragment salt; no score is claimed for it.
3. The best lead margin over ubenimex is 3.19 kcal/mol, but ubenimex is a weak, non-selective reference; the margin is not evidence of potency.
4. Lead similarities to ubenimex are low (0.162-0.178); these are different series, not analogues. Two leads share MW, logP and recorded IC50.
5. Recorded sub-nanomolar IC50 values come from source assays that were not re-audited here.
6. Ubenimex is not an approved LTA4H therapy for inflammation; no clinical comparison is made.
7. No laboratory data of any kind were generated; nothing here is evidence of enzyme inhibition, anti-inflammatory efficacy or safety.
8. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses leukotriene A-4 hydrolase; that gap is named, not filled.

## 6. Conclusion

At an audited LTA4H centre, four leads docked well beyond the weak reference ubenimex, clear of the negative control, while the known inhibitor DG-051 could not be docked because its database entry is a salt. Docking is triage, not proof; the enzyme assay decides, and a working positive control decides whether margins can be read at all.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission. **Exact change:** require publicly funded computational reports to log salt-stripping and every preparation failure by compound name, and to state in the abstract when a positive control is missing. **Reversal condition:** if independent audits show such logging is routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients are harmed when scarce laboratory resources chase margins computed without calibration. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for inflammation policy, and no classical authority addressed leukotriene A-4 hydrolase). Preparation logging is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Olsson U, Niegowski D, Stsiapanava A, et al. Structure of human Leukotriene A4 hydrolase in complex with inhibitor SC-57461A. RCSB PDB 3U9W, 1.25 Å. Accessed 2 January 2027.
2. RCSB Protein Data Bank. 3U9W: Structure of human Leukotriene A4 hydrolase in complex with inhibitor SC-57461A (1.25 Å). Accessed 2 January 2027.
3. UniProt P09960 (human leukotriene A-4 hydrolase); ChEMBL target CHEMBL4618 (leukotriene A-4 hydrolase, Homo sapiens) — verified live 2 January 2027.
4. PubChem compound records: ubenimex CID 72172; DG-051 CID 44818987; metformin CID 4091. Accessed 2 January 2027.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on 28P in 3U9W and the DG-051 salt preparation failure, are retained in the project workspace (`hidden_files/dock-HP-304-2027-01-02.json`, `health-papers-agent/extra-HP-304.json`) and are available from the author on request. No new experimental data were generated.
