# The Pipeline Docked a Human Protein, and a Wrong-Subunit Drug Ties the Real Binder: Pimodivir and Baloxavir at Influenza PB2 (7AS0)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 24 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

The influenza A polymerase PB2 cap-binding domain steals capped primers from host mRNA; pimodivir (VX-787) is an investigational PB2 cap-binding inhibitor, while baloxavir is an approved inhibitor of the polymerase PA endonuclease, a different subunit. We asked whether a standard automated docking pipeline can benchmark PB2 ligands against pimodivir. Identity audit failed completely: the pipeline resolved the target to UniProt P39687, human ANP32A, retrieved one bioactivity from ChEMBL CHEMBL4295758 (ANP32A), and ranked a single unrelated lead, which was discarded. The benchmark was therefore rebuilt on PDB 7AS0 (1.55 Å), influenza A PB2 in complex with VX-787, centre audited on the co-crystallised pimodivir (21G). Docking gave pimodivir −9.19 and −9.97 kcal/mol in duplicate — a 0.78 kcal/mol self-spread — baloxavir acid −9.66, oseltamivir −6.02 and metformin −4.65. Baloxavir, whose target is PA and not PB2, sits inside pimodivir's own duplicate range, so this protocol cannot distinguish a genuine PB2 binder from a wrong-subunit drug of similar size. Within Vina's ±1–2 kcal/mol noise, no compound is prioritised and no pipeline lead survives audit. The next step is a PB2 cap-binding assay with PA counter-screening, not a larger screen. The claim would be refuted if a single-format PB2 cap-binding assay showed baloxavir acid binding PB2 as potently as pimodivir, making the docked tie pharmacologically real.

**Keywords:** influenza A; PB2; pimodivir; VX-787; baloxavir; cap-binding; polymerase; molecular docking; AutoDock Vina

---

## 1. Introduction

Influenza A polymerase is a three-subunit machine — PB1, PB2 and PA — that initiates viral mRNA synthesis by cap-snatching: PB2 binds the 5-prime cap of host mRNA, PA cleaves it, and PB1 extends the stolen primer. Each subunit is a drug target, but they are different targets. Baloxavir, an approved influenza drug, inhibits the PA cap-dependent endonuclease [1,2]. Pimodivir (VX-787) inhibits the PB2 cap-binding domain and remains investigational; polymerase inhibitors including PB2 binders have been reviewed as a clinical-development class distinct from neuraminidase inhibitors such as oseltamivir [3]. A docking pipeline that reports a PB2 lead therefore owes two checks: that it docked PB2 at all, and that its scores separate a PB2 binder from drugs aimed at other subunits.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark PB2 ligands against pimodivir well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, cap-snatching inhibition, antiviral activity, or clinical benefit.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 24 December 2026 plus the computation below. Every reference was verified against its Europe PMC or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing influenza polymerase; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 24 December 2026 with target "Influenza A virus polymerase subunit PB2" and query compound pimodivir (PubChem CID 67286591). Target resolution failed: UniProt returned P39687, acidic leucine-rich nuclear phosphoprotein 32 family member A (ANP32A), a human host factor that interacts with influenza polymerase but is not PB2. ChEMBL retrieval followed the error, returning one bioactivity for CHEMBL4295758, verified live as human ANP32A with component P39687. The single ranked lead (similarity 0.155 to pimodivir) is therefore an ANP32A-associated compound, not a PB2 lead, and was discarded. Pipeline docking found PDB 4XOS with no ligand site and produced no scores. No pipeline lead is reported in this paper.

### 2.3 Benchmark re-dock with subunit controls

Structure 7AS0 is influenza A PB2 (A/California/07/2009 H1N1) in complex with VX-787, X-ray diffraction at 1.55 Å. HETATM audit: VX-787 (21G, 29 atoms, chain A) is the only drug-like ligand; two bromide ions are the only other heteroatoms. The grid centre (−2.82, 11.40, −1.47) is the 21G centroid. Compounds: pimodivir (CID 67286591), docked twice as an internal replicate; baloxavir acid (CID 124081876), the approved PA endonuclease inhibitor, as wrong-subunit control; oseltamivir (CID 65028), the approved neuraminidase inhibitor, as wrong-target control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise, measured here directly: pimodivir docked twice from the same SMILES scored −9.19 and −9.97, a 0.78 kcal/mol self-spread from the stochastic search. The receptor is one rigid cap-binding-domain conformation from one H1N1 strain, without PA, PB1, RNA cap substrate, or the full polymerase complex; cap competition and strain variation are unmodelled. Pimodivir is investigational, not approved, and no score here bears on its clinical fate. No binding, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| Pimodivir | PB2 cap-binding inhibitor, investigational (twice) | −9.97 / −9.19 | 399.4 | 3.60 | none |
| Baloxavir acid | approved PA endonuclease inhibitor, wrong subunit | −9.66 | 483.5 | 2.98 | none |
| Oseltamivir | approved neuraminidase inhibitor, wrong target | −6.02 | 312.4 | 1.29 | none |
| Metformin | negative control | −4.65 | 129.2 | −1.24 | none |

The hypothesis fails at both levels it was required to pass. At the identity level, the pipeline never reached PB2: it resolved a human host factor, ANP32A, and its only lead came from that protein's single ChEMBL bioactivity. Had the audit not been performed, an ANP32A compound would have been presented as an influenza PB2 lead. At the scoring level, the rebuilt benchmark cannot separate the genuine binder from the wrong-subunit control: baloxavir acid (−9.66) sits between pimodivir's two duplicate scores (−9.97 and −9.19), inside a self-spread of 0.78 kcal/mol that the protocol itself generated from identical input. Baloxavir is larger (MW 483.5 versus 399.4) and the cap-binding pocket is aromatic and hydrophobic; size and lipophilicity buy score here without buying PB2 pharmacology, since baloxavir's established target is the PA endonuclease [1,2]. What docking does show is coarse separation from smaller, more polar non-binders: oseltamivir (−6.02) and metformin (−4.65) score well behind. That is a size filter, not a subunit-selectivity test. The honest claim template is: "pipeline PB2 leads were retrieved from human ANP32A and discarded; at 7AS0, baloxavir tied pimodivir within duplicate noise; no compound is prioritised."

## 4. Discussion

The reframe is that viral targets punish name-based resolution twice. First, polymerase subunit names collide with host-factor biology: ANP32A is genuinely part of influenza polymerase literature, so a text-matching resolver can land on a real, relevant, wrong protein, and only accession-level audit — viral PB2 is not P39687 — catches it. Second, even with the right structure, a single-pocket score cannot assign subunit selectivity, because the three polymerase pockets reward similar physicochemistry. The control that exposes this is not metformin, which any size filter rejects, but baloxavir: an approved drug, against the same viral complex, at the neighbouring subunit. Benchmarks for multi-subunit targets should include the neighbouring-subunit drug as a mandatory control, exactly as kinase benchmarks include family members. The duplicate pimodivir dock also matters: a 0.78 kcal/mol self-spread from identical SMILES means single-dock rankings at this exhaustiveness cannot support claims smaller than about 1 kcal/mol, and duplicate reference docks should be routine.

Testable hypotheses: (i) in a PB2 cap-binding assay, pimodivir binds and baloxavir acid does not at matched concentrations, reversing the docked tie; (ii) in a PA endonuclease assay, baloxavir acid is potent and pimodivir is not, confirming subunit assignment that docking missed; (iii) raising exhaustiveness and docking the reference in duplicate shrinks the self-spread below 0.3 kcal/mol. An 8–12-week validation path for a university virology or biochemistry laboratory, using recombinant protein rather than live virus where possible: weeks 1–3, establish a PB2 cap-binding fluorescence assay with pimodivir control; weeks 4–7, dose–response for pimodivir, baloxavir acid and oseltamivir; weeks 8–10, PA endonuclease counter-screen; weeks 11–12, write up with the ANP32A audit failure in the abstract. Live-virus work belongs only in appropriately contained facilities and is not proposed here.

## 5. Limitations

1. The pipeline resolved the wrong protein (human ANP32A, P39687); its lead was discarded, so no pipeline-lead docking is reported.
2. Pimodivir docked twice from identical input spread 0.78 kcal/mol; gaps of that size are demonstrated protocol noise.
3. One rigid PB2 cap-binding-domain conformation (7AS0, 1.55 Å, H1N1) without PA, PB1 or cap substrate; strain and complex effects are absent.
4. Baloxavir acid is the active form of an approved PA inhibitor; its PB2 score is a control result, not evidence of PB2 activity.
5. Pimodivir is investigational; nothing here bears on clinical efficacy or resistance.
6. No laboratory data of any kind were generated; nothing here is evidence of binding, antiviral activity or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses PB2; that gap is named, not filled.

## 6. Conclusion

The pipeline docked a human host factor instead of influenza PB2, and on the correct structure a wrong-subunit approved drug tied the genuine PB2 binder inside the binder's own duplicate noise. Both failures were caught by audit and controls, not by the pipeline. Docking is triage, not proof; for PB2 it triages only after accession checks and neighbouring-subunit controls. The cap-binding assay decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational antiviral reports to deposit accession-level target verification (viral protein accession, not name match) and to include neighbouring-target drug controls — for polymerase targets, the approved drug against the adjacent subunit — docked in duplicate under the same protocol, before any lead is presented as a candidate. **Reversal condition:** if independent audits show accession errors and missing subunit controls have disappeared from funded reports, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): influenza preparedness money spent following a human host factor mislabelled as PB2 is money diverted from surveillance and treatment. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for antiviral policy, and no classical authority addressed influenza polymerase). Accession checks and subunit controls are how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Omoto S, Speranzini V, Hashimoto T, et al. Characterization of influenza virus variants induced by treatment with the endonuclease inhibitor baloxavir marboxil. *Sci Rep*. 2018. doi:10.1038/s41598-018-27890-4. PMID: 29941893.
2. Krammer F, Smith GJD, Fouchier RAM, et al. Influenza. *Nat Rev Dis Primers*. 2018. doi:10.1038/s41572-018-0002-y. PMID: 29955068.
3. Hayden FG, Shindo N. Influenza virus polymerase inhibitors in clinical development. *Curr Opin Infect Dis*. 2019. doi:10.1097/QCO.0000000000000532. PMID: 30724789.
4. RCSB Protein Data Bank. 7AS0: Influenza A PB2 in complex with VX-787 (1.55 Å). Accessed 24 December 2026.
5. UniProt P39687 (human ANP32A, the pipeline's incorrect resolution); ChEMBL target CHEMBL4295758 (ANP32A, component P39687) — verified live 24 December 2026.
6. PubChem compound records: pimodivir CID 67286591; baloxavir acid CID 124081876; oseltamivir CID 65028; metformin CID 4091. Accessed 24 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the ANP32A audit and the centre audit on VX-787 (21G), are retained in the project workspace (`hidden_files/dock-HP-248-2026-12-24.json`, `dock-HP-248-2026-12-24-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
