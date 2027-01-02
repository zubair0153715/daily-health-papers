# A Two-kcal Lead Over a Weak Reference Is Not a Win: An MMP13 Benchmark Where a Known Inhibitor Docked Worst

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2 January 2027
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Matrix metalloproteinase 13 (MMP13, collagenase 3) degrades type II collagen in osteoarthritis cartilage, and CL-82198 is an investigational MMP13 inhibitor tool compound, not an approved drug. We asked whether a standard automated docking pipeline can benchmark MMP13 ligands against CL-82198. Identity audit passed: UniProt P45452 (human collagenase 3), ChEMBL target CHEMBL280 (collagenase 3, Homo sapiens, single protein), 54 bioactivities retrieved, 26 ranked leads. Benchmark docking used PDB 5B5O, the 1.20 Å MMP13 catalytic domain in complex with an inhibitor, centred on the co-crystallised ligand WMM. Four pipeline leads docked at -10.08 to -10.96 kcal/mol; CL-82198 scored -8.93, marimastat -7.24 and metformin -5.66 as negative control. The best lead margin over CL-82198 is 2.03 kcal/mol, nominally outside Vina's ±1-2 kcal/mol noise, but it is not a proven win: the leads are much larger molecules than CL-82198, their recorded IC50 values are sub-nanomolar source-assay records, and marimastat, a known broad-spectrum MMP inhibitor, docked worst of the inhibitors because Vina does not model hydroxamate-zinc chelation properly. The claim would be refuted if a single-format MMP13 enzyme assay, with marimastat correctly ranking as a potent inhibitor, showed the best lead separating from CL-82198 by the docked margin.

**Keywords:** matrix metalloproteinase 13; MMP13; collagenase 3; CL-82198; osteoarthritis; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

Matrix metalloproteinase 13, encoded by MMP13 and also called collagenase 3, is a zinc-dependent protease that cleaves type II collagen and is implicated in cartilage destruction in osteoarthritis. CL-82198 is an investigational, relatively selective MMP13 inhibitor used as a tool compound; it is a reference here, not an approved standard of care, and that status is stated honestly. Structure 5B5O is the MMP13 catalytic domain in complex with a triazolyl zinc-binding inhibitor at 1.20 Å [1], an excellent-resolution structure. This paper tests whether a large docked margin over a weak reference survives audit, or whether it is an artefact of molecule size and metal chemistry.

**Hypothesis (falsifiable).** A standard automated docking pipeline can benchmark MMP13 ligands against CL-82198 well enough to prioritise candidates for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one catalytic-domain conformation; they cannot establish enzyme inhibition, selectivity over other MMPs, cartilage protection or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 2 January 2027 plus the computation below. Every reference was verified against its PubMed or RCSB record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing matrix metalloproteinase 13 or CL-82198; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The pipeline was run on 2 January 2027 with target "Matrix metalloproteinase 13 (MMP13)" and query compound CL-82198. Identity audit passed. UniProt resolved to P45452, human collagenase 3. ChEMBL target CHEMBL280 was verified as "Collagenase 3", Homo sapiens, single protein, component accession P45452. Fifty-four bioactivities were retrieved, giving 26 ranked leads. The top four non-query leads were CHEMBL1801044 (similarity to CL-82198 0.200, recorded IC50 0.1 nM), CHEMBL440498 (0.173, IC50 0.01 nM), CHEMBL3359088 (0.167, IC50 0.04 nM) and CHEMBL3965628 (0.163, IC50 0.078 nM). Similarities are low: these leads are not close analogues of CL-82198, and their recorded sub-nanomolar IC50 values are ChEMBL source-assay records, not measurements made here.

### 2.3 Benchmark re-dock with controls

Structure 5B5O is the MMP13 catalytic domain complexed with a triazolyl-thiazolamine inhibitor at 1.20 Å [1]. HETATM audit: non-water hetero groups are the inhibitor WMM (chains A and B, 19 atoms), two zinc ions per chain, calcium, sodium and ethylene glycol. The grid centre (10.53, 13.68, 19.30) is the chain-A WMM centroid, next to the catalytic zinc at (6.63, 12.04, 19.10). Compounds: the four pipeline leads; CL-82198 (PubChem CID 2777) as reference compound; marimastat (CID 119031), a known broad-spectrum MMP inhibitor, as positive control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported, identical for every compound. RDKit PAINS (A/B/C) screening found no alerts in any docked compound.

### 2.4 Honesty limits

Vina scores carry roughly ±1-2 kcal/mol noise. Vina does not model zinc chelation properly, which matters for every MMP inhibitor class here, especially hydroxamates such as marimastat. Larger molecules systematically score better in Vina, and the leads (MW 377-537) are much larger than CL-82198 (MW 302). The receptor is one rigid catalytic-domain conformation; selectivity over other MMPs, cartilage context, metabolism and exposure are unmodelled. CL-82198 is investigational; nothing here compares against an approved therapy. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL3965628 | pipeline lead, similarity 0.163, recorded IC50 0.078 nM | -10.96 | 537.0 | 4.20 | none |
| CHEMBL3359088 | pipeline lead, similarity 0.167, recorded IC50 0.04 nM | -10.45 | 447.5 | 3.62 | none |
| CHEMBL1801044 | pipeline lead, similarity 0.200, recorded IC50 0.1 nM | -10.43 | 377.4 | 2.31 | none |
| CHEMBL440498 | pipeline lead, similarity 0.173, recorded IC50 0.01 nM | -10.08 | 425.9 | 3.21 | none |
| CL-82198 | reference compound (investigational tool) | -8.93 | 302.4 | 2.27 | none |
| Marimastat | known broad-spectrum MMP inhibitor control | -7.24 | 331.4 | -0.21 | none |
| Metformin | negative control | -5.66 | 129.2 | -1.24 | none |

Three readings are honest and one is not. First, separation from the negative control works for every inhibitor. Second, the positive control fails its ranking test: marimastat, a real MMP inhibitor whose hydroxamate chelates the catalytic zinc, docked at -7.24, worse than CL-82198 and far worse than the leads, because Vina approximates metal chelation poorly. A scoring function that ranks a known inhibitor last among inhibitors cannot certify a 2.03 kcal/mol lead margin. Third, size confounds the margin: the best lead is 235 Da heavier than CL-82198, and Vina rewards buried surface area. The dishonest reading would be "CHEMBL3965628 beats CL-82198 by 2 kcal/mol and is an osteoarthritis candidate." The honest claim template is: "Four large MMP13 leads docked about 2 kcal/mol better than a small weak reference at 5B5O, while a known inhibitor docked worst; an enzyme assay with correct control ranking must decide."

## 4. Discussion

The reframe is that reference choice decides whether a margin means anything. Against a small, weak, selective tool compound, almost any large potent-series lead will show a two-kcal margin, and the margin will mostly encode size and series history, not discovery. Two correctable choices follow. First, benchmark against the strongest known inhibitor of the same class, not only the named reference, and report ligand efficiency (score per heavy atom) alongside raw score when sizes differ by more than about 100 Da. Second, for metalloenzymes, treat a failed positive-control ranking as a stop signal for margin claims: if marimastat cannot rank correctly, no lead margin from the same table is evidence.

Testable hypotheses: (i) in a single-format MMP13 enzyme assay, marimastat ranks as a potent inhibitor and the lead-versus-CL-82198 separation is smaller than the docked margin implies; (ii) ligand-efficiency ranking reorders this table and removes most of the apparent margin; (iii) none of the leads shows MMP13 selectivity over MMP1/MMP9 predictable from this table. An 8-12-week validation path for a university pharmacology laboratory: weeks 1-3, establish an MMP13 enzyme assay with CL-82198, marimastat and metformin controls and confirm marimastat potency first; weeks 4-7, dose-response for the four leads; weeks 8-10, MMP1/MMP9 counter-screens; weeks 11-12, write up with the size and metal limits stated. Only a compound that inhibits MMP13 in vitro, in an assay where the controls rank correctly, earns further work.

## 5. Limitations

1. One MMP13 catalytic-domain conformation (5B5O, 1.20 Å); selectivity over other MMPs was not modelled.
2. Marimastat, a known MMP inhibitor, docked worst among inhibitors (-7.24); Vina zinc-chelation handling invalidates margin claims from this table.
3. The best lead margin over CL-82198 is 2.03 kcal/mol but the lead is 235 Da heavier; size bias is not corrected in the raw score.
4. Lead similarities to CL-82198 are low (0.163-0.200); these are different series, not analogues.
5. Recorded sub-nanomolar IC50 values come from source assays that were not re-audited here.
6. CL-82198 is an investigational tool compound, not an approved therapy; no clinical comparison is made.
7. No laboratory data of any kind were generated; nothing here is evidence of enzyme inhibition, cartilage protection or safety.
8. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses matrix metalloproteinase 13; that gap is named, not filled.

## 6. Conclusion

At an audited MMP13 centre, four large leads docked about 2 kcal/mol better than the small reference CL-82198, but a known inhibitor docked worst among inhibitors, so the margin is not evidence of a win. Docking is triage, not proof; the enzyme assay decides, and correct control ranking decides whether the table can be trusted at all.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission. **Exact change:** require publicly funded computational reports to include a known-inhibitor positive control with its rank, and ligand-efficiency scores whenever compared molecules differ greatly in size; margin claims are withdrawn when the positive control ranks last. **Reversal condition:** if independent audits show such control reporting is routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): patients with osteoarthritis are harmed when scarce laboratory resources chase size artefacts dressed as potency. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for osteoarthritis policy, and no classical authority addressed matrix metalloproteinase 13). Control-rank reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Nara H, Kaieda A, Sato K, et al. Discovery of Novel, Highly Potent, and Selective Matrix Metalloproteinase (MMP)-13 Inhibitors with a 1,2,4-Triazol-3-yl Moiety as a Zinc Binding Group Using a Structure-Based Design Approach. *J Med Chem*. 2017;60:608-626. doi:10.1021/acs.jmedchem.6b01007. PMID: 27966948. RCSB PDB 5B5O, 1.20 Å.
2. RCSB Protein Data Bank. 5B5O: Crystal structure of the catalytic domain of MMP-13 complexed with an inhibitor (1.20 Å). Accessed 2 January 2027.
3. UniProt P45452 (human collagenase 3); ChEMBL target CHEMBL280 (collagenase 3, Homo sapiens) — verified live 2 January 2027.
4. PubChem compound records: CL-82198 CID 2777; marimastat CID 119031; metformin CID 4091. Accessed 2 January 2027.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on WMM in 5B5O and the marimastat control docking, are retained in the project workspace (`hidden_files/dock-HP-329-2027-01-02.json`, `health-papers-agent/extra-HP-329.json`) and are available from the author on request. No new experimental data were generated.
