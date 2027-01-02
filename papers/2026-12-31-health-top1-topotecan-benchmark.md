# The Strongest Binder Was Ranked Tenth: A Topoisomerase I Benchmark Against Topotecan (1K4T)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent verification.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 31 December 2026
**Series:** Daily research paper — Health field (5-field rotation)

## Abstract

Human DNA topoisomerase I (TOP1) relieves DNA supercoiling by transiently cleaving one DNA strand; camptothecin-class drugs such as topotecan poison the enzyme by trapping the cleavage complex. We asked whether an automated pipeline — ChEMBL ligand retrieval, similarity-composite ranking, AutoDock Vina docking against the TOP1–DNA–topotecan crystal structure (PDB 1K4T, 2.1 Å) — can benchmark TOP1 ligands against topotecan well enough to prioritise compounds for laboratory testing. Identity audit: UniProt P11387 (human DNA topoisomerase 1, 765 residues); ChEMBL target CHEMBL1781; 52 ligands retrieved in the working slice. Topotecan was rediscovered in the slice (CHEMBL84, similarity 1.0, recorded IC50 21 nM) and re-docked twice as control at −9.48 and −9.48 kcal/mol. Five camptothecin-class leads docked at −9.87 to −10.35 kcal/mol; the best, CHEMBL338843 (−10.35, recorded IC50 11 nM), beats the control by 0.87 kcal/mol, inside Vina's ±1–2 kcal/mol noise, and carries a Brenk alkyl-halide alert. The sharper finding is a ranking failure: the strongest measured binder in the slice, CHEMBL1813808 (recorded Kd 0.296 nM, about 71-fold below topotecan's recorded IC50), was ranked 10th by the composite score and never docked. **Falsifier:** this claim is refuted if, in a single-format TOP1 cleavage-complex assay, CHEMBL1813808 does not separate from topotecan, or if re-ranking the same slice by recorded potency alone does not change which compounds reach docking. Docking is triage, not proof; the lab assay decides.

**Keywords:** topoisomerase I; TOP1; topotecan; camptothecin; molecular docking; AutoDock Vina; ChEMBL; benchmark; ranking audit

---

## 1. Introduction

Topoisomerase I releases the supercoiling and torsional tension introduced into DNA during replication and transcription by transiently cleaving and rejoining one strand of the duplex, forming a covalent DNA–(3′-phosphotyrosyl)–enzyme intermediate [1,2]. Camptothecin-class anticancer drugs exploit exactly that intermediate. In the 2.1 Å crystal structure of human topoisomerase I covalently joined to double-stranded DNA and bound to topotecan (PDB 1K4T), topotecan mimics a DNA base pair and intercalates between the upstream (−1) and downstream (+1) base pairs at the cleavage site, displacing the downstream DNA and preventing religation of the cleaved strand [1]. Because it binds specifically to the enzyme–substrate complex, topotecan acts as an uncompetitive inhibitor — a poison of the cleavage complex, not a simple competitive blocker [1].

That mechanism makes TOP1 an unusually honest test of an automated docking pipeline. The binding site is not a pocket in the protein alone; it is a protein–DNA interface created by the cleavage event. A pipeline that strips the DNA, centres on the wrong heteroatom group, or ranks ligands by similarity to the query drug will produce confident numbers about the wrong question. This paper therefore asks two questions, not one. First, the standard benchmark question: do pipeline leads dock ahead of the approved reference drug, topotecan, by more than docking noise? Second, the audit question the first one hides: did the ranking step even send the strongest measured binder to docking?

**Hypothesis (falsifiable).** A similarity-weighted composite ranking will systematically deprioritise potency outliers that are structurally less similar to the query drug, so the compound most worth testing may never reach docking. **Causal identification: association only.** Docking scores are computational associations with one trapped cleavage-complex conformation; recorded IC50/Kd values are database assay records from differing formats. Neither establishes binding affinity, cleavage-complex stabilisation, cytotoxicity, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 31 December 2026 plus the computation below. The 1K4T reference was verified against its RCSB and PubMed records on that date; no citation, PMID or DOI is invented.

The Islamic-canon sweep required by this series (per `islamic-thought-literature-map.md`) checked the medical canon relevant to Health papers: Ibn Sina's *Al-Qanun fi al-Tibb* (Canon of Medicine, c. 1025, esp. Book II materia medica and Book V compound drugs), Al-Razi's *Kitab al-Hawi fi al-Tibb* (c. 900) and *Kitab al-Judari wa al-Hasba* (c. 910), Al-Zahrawi's *Kitab al-Tasrif* (c. 1000), and Ibn al-Nafis's *Sharh Tashrih al-Qanun* (1242). None addresses DNA topoisomerases, camptothecins, or cancer chemotherapy — unsurprising, since the target was identified in the twentieth century. The canon therefore contributes the policy principle only (Section 7), not a pharmacological precedent, and that gap is named rather than filled. Canonical works not available in full digitised English form, and therefore not read for this paper, are named in Limitations.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 31 December 2026 for human TOP1 with topotecan as reference drug (daily run #91). Target identification resolved to UniProt P11387 (DNA topoisomerase 1, *Homo sapiens*, 765 residues) and ChEMBL target CHEMBL1781. The full activity pool behind the slice was 7,788 activities with 383 records at pChEMBL ≥ 5; 52 ligands were retrieved in the working slice and 26 leads ranked by a composite score (similarity × 40 + Lipinski × 20 + Veber × 10 + PAINS × 10 + toxicity × 20), with RDKit descriptors, PAINS screening and a ToxGuard panel. A first retrieval attempt returned 0 ligands; this was a transient fetch failure, and the retry succeeded — recorded here because a silent retry would overstate pipeline reliability.

Rediscovery check passed: topotecan itself (CHEMBL84, similarity 1.0, recorded IC50 21 nM, pChEMBL 7.68) was present in the slice. The top-ranked leads were all camptothecin-class: CHEMBL10741 (similarity 0.700, recorded IC50 38 nM), CHEMBL65/camptothecin (0.657, IC50 25 nM), CHEMBL307794 (0.616, IC50 27 nM), CHEMBL335455 (0.557, IC50 15 nM) and CHEMBL338843 (0.557, IC50 11 nM). Ranked 10th, and not selected for docking, was CHEMBL1813808 (similarity 0.518, recorded Kd 0.296 nM, pChEMBL 9.53) — the strongest measured binder in the slice. Recorded values are ChEMBL assay records, not measurements made here; IC50 and Kd values from different assay formats (including, for the leads, calf-thymus cleavable-complex assays) are not head-to-head comparable, which is itself part of the finding.

### 2.3 Benchmark docking with controls

Structure 1K4T is human topoisomerase I in covalent complex with a 22-base-pair DNA duplex and topotecan at 2.1 Å [1,2]. HETATM audit: the file contains topotecan (TTC, chain D), DNA-derived groups (TGP, TTG), a phosphotyrosine residue (PTR 723, the catalytic tyrosine in its covalent intermediate form), mercury (HG) and a buffer molecule (PG4). The docking centre (21.29, −3.19, 27.97) was taken from the ligand-centre routine, which excludes cofactors, glycans, lipids and modified residues; PTR 723 was dropped as a centre candidate, and — critically for this target — the DNA was retained, since the topotecan site is a protein–DNA interface. Topotecan contact residues within 4.5 Å in the crystal structure include Arg364, Asn352, Asn722, Asp533, Glu356, Lys532 and Thr718, plus DNA bases DT10, DG12, DA113 and DC112, confirming the interfacial site. Compounds docked: the five leads above and topotecan as control, docked twice to check repeatability. Protocol: AutoDock Vina, identical settings for every compound; best pose reported. RDKit descriptors and PAINS screening were computed for all ranked leads; no docked lead triggered a PAINS alert, but CHEMBL338843 carries a Brenk alkyl-halide structural alert.

### 2.4 Analysis plan (stated before results)

Three readings were pre-committed. (i) A lead "beats" topotecan only if its margin exceeds 2 kcal/mol, the upper end of Vina noise; margins inside ±1–2 kcal/mol are reported as no proven beat. (ii) The ranking audit compares the composite-score order against the recorded-potency order for the same slice; any compound with recorded pChEMBL ≥ 9 excluded from docking is reported by name. (iii) Recorded affinities are never compared across assay formats as if head-to-head. Any further reading is exploratory and labelled as such.

### 2.5 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid, trapped cleavage-complex conformation; lactone–carboxylate equilibrium of camptothecins, efflux (e.g. ABCG2), plasma protein binding, and the DNA-damage response that converts cleavage complexes into cell death are all unmodelled. No binding, cleavage, cell, animal or human data were generated. Verify stages for the best lead (CHEMBL338843): docking delta, ADMET and virtual-patient simulation done; Boltz-2/Chai-1 structure prediction, CellGemma and MedGemma blocked (no free access in this run) and reported as blocked, never invented.

## 3. Results

| Compound | Role | Similarity to topotecan | Recorded activity (ChEMBL) | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|---|---|
| CHEMBL338843 | lead | 0.557 | IC50 11 nM | −10.35 | 454.9 | 2.59 | none (Brenk alkyl-halide alert) |
| CHEMBL10741 | lead | 0.700 | IC50 38 nM | −10.21 | 362.4 | 2.39 | none |
| CHEMBL307794 | lead | 0.616 | IC50 27 nM | −10.17 | 392.4 | 1.81 | none |
| CHEMBL335455 | lead | 0.557 | IC50 15 nM | −10.15 | 440.8 | 2.55 | none |
| CHEMBL65 (camptothecin) | lead / parent scaffold | 0.657 | IC50 25 nM | −9.87 | 348.4 | 2.08 | none |
| Topotecan (CHEMBL84) | approved reference, control ×2 | 1.000 | IC50 21 nM | −9.48 / −9.48 | 421.5 | 1.85 | alert flagged by pipeline* |
| CHEMBL1813808 | strongest recorded binder, rank 10, **not docked** | 0.518 | Kd 0.296 nM | — | 465.5 | 4.14 | none |

\*The pipeline's PAINS screen flagged topotecan itself; an approved drug triggering the alert is a reminder that PAINS flags are triage warnings, not verdicts.

Three readings are honest and one is not. First, the control is stable: topotecan re-docked at −9.48 kcal/mol twice, so run-to-run repeatability is not the limiting factor — scoring noise is. Second, all five leads dock ahead of topotecan, but by 0.39–0.87 kcal/mol, every margin inside Vina noise; by the pre-committed rule, there is **no proven beat**. The best lead, CHEMBL338843, also has the best recorded IC50 among docked leads (11 nM vs topotecan's 21 nM, under two-fold), but those records come from differing assay formats (calf-thymus cleavable-complex assay, not a head-to-head human-enzyme comparison), and the compound carries a Brenk alkyl-halide alert that a potency-only reading would miss. Third — the clean number of this paper — the strongest measured binder in the slice never reached docking: **CHEMBL1813808, recorded Kd 0.296 nM, ranked 10th** by a composite score in which similarity to topotecan contributes up to 40 of 100 points. Its recorded affinity is about 71-fold below topotecan's recorded IC50 (21 / 0.296 ≈ 71), with the format caveat above. All five docked leads are camptothecin-class TOP1 poisons — the same scaffold as the reference drug — so the benchmark, as ranked, could only rediscover the known chemotype in slightly different dress.

The dishonest reading would be: "CHEMBL338843 is a better anticancer drug than topotecan because it docks 0.87 kcal/mol stronger and its recorded IC50 is half." The honest claim template is: "Five camptothecin-class ligands docked near topotecan at the 1K4T cleavage-complex site with margins inside noise, while the slice's strongest recorded binder was excluded by similarity-weighted ranking; relative potency is untested head-to-head."

## 4. Discussion

### 4.1 Mechanism

TOP1 poisons do not kill cells by occupying an enzyme pocket; they stabilise a covalent enzyme–DNA cleavage complex so that replication-fork collision converts single-strand breaks into lethal double-strand damage [1]. Docking into 1K4T therefore tests only the first link of a long causal chain: interfacial binding → cleavage-complex stabilisation → replication-dependent DNA damage → cell death, with lactone stability, efflux transport and tumour TOP1 expression modulating every later link. A Vina score addresses link one, in one trapped conformation, and says nothing about the rest. This is why the comparison that matters is against the strongest incumbent — topotecan, an approved drug whose value is its whole clinical profile — and why a sub-noise docking margin cannot displace it.

### 4.2 The ranking failure is the result

The composite score was designed to balance similarity, drug-likeness and safety. In this slice it did something else: it spent 40% of its weight rewarding resemblance to topotecan, so the docked set was five near-analogues, while a recorded sub-nanomolar binder at similarity 0.518 fell to rank 10. Similarity-weighted ranking is defensible when the goal is analogue optimisation. It is the wrong default when the stated goal is lead discovery, because it guarantees the output resembles the input. Two correctable choices follow. First, every pipeline report should include a potency-outlier audit: name any compound in the retrieved slice with recorded pChEMBL ≥ 9 (or the slice's strongest recorded binder, whichever is stronger) that was excluded from docking, with the reason. Second, docking slots should be split — for example, half by composite score, half by recorded potency regardless of similarity — so that a structurally distinct strong binder is tested rather than filtered out. Both changes are cheap; neither requires new data.

Testable hypotheses: (i) in a single-format human TOP1 cleavage-complex assay, CHEMBL1813808 stabilises cleavage complexes at lower concentration than topotecan, in the direction of its recorded Kd, while CHEMBL338843 does not separate from topotecan by more than assay noise; (ii) re-ranking this same 52-ligand slice by recorded potency alone changes at least half the docking set; (iii) across future pipeline targets, the potency-outlier audit fires (a pChEMBL ≥ 9 compound excluded) in a substantial fraction of runs — if it never fires, the audit is unnecessary and this paper's concern is falsified in practice. An 8–12-week validation path for a university pharmacology laboratory: weeks 1–3, establish a TOP1 DNA-relaxation/cleavage assay with topotecan and camptothecin controls; weeks 4–7, dose–response for CHEMBL1813808, CHEMBL338843 and topotecan in the same format; weeks 8–10, a cell-viability counter-screen to separate cleavage-complex poisoning from general cytotoxicity; weeks 11–12, write up with assay formats stated. Only a compound that separates from topotecan in the same format earns further work.

## 5. Limitations

1. One rigid trapped cleavage-complex conformation (1K4T, 2.1 Å); interfacial binding to a protein–DNA site is harder for Vina than pocket binding, and pose accuracy was not independently validated by re-docking RMSD against the crystal pose in this run.
2. Lead margins over topotecan (0.39–0.87 kcal/mol) are inside Vina ±1–2 kcal/mol noise; no proven beat is claimed.
3. Recorded IC50/Kd values come from differing assay formats and species (including calf-thymus cleavable-complex assays); the 71-fold figure compares a Kd with an IC50 across formats and is a flag for testing, not a potency ratio.
4. The working slice (52 ligands) is a small, similarity-biased sample of a 7,788-activity pool; conclusions about ranking apply to this pipeline configuration, not to ChEMBL as a whole.
5. All docked leads share the camptothecin scaffold; nothing here addresses non-camptothecin TOP1 inhibitors or TOP1–antibody-drug-conjugate payloads.
6. Lactone–carboxylate equilibrium, efflux, protein binding, TOP1 expression and DNA-damage response are unmodelled; cytotoxicity and safety cannot be inferred.
7. Verify stages Boltz-2/Chai-1, CellGemma and MedGemma were blocked (no free access); they are reported as blocked, not simulated.
8. No laboratory data of any kind were generated; nothing here is evidence of binding, efficacy or safety.
9. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled.
10. Islamic canon: no classical work addresses topoisomerases or camptothecins. Works not available in full digitised English form and therefore not read for this paper: most of Al-Razi's *Kitab al-Hawi fi al-Tibb* (full 23 volumes in Arabic/Latin only), Al-Zahrawi's *Kitab al-Tasrif* (no complete modern English translation), and Ibn al-Nafis's *Sharh Tashrih al-Qanun* (Arabic manuscript; partial English translation only). The classical text cited in Section 7 supplies the principle, not a precedent for oncology policy.

## 6. Conclusion

At an audited protein–DNA centre in 1K4T, five camptothecin-class leads docked near topotecan with margins inside noise, the control repeated exactly, and the slice's strongest recorded binder — CHEMBL1813808 at Kd 0.296 nM — was ranked tenth and never docked. The benchmark confirms pocket plausibility for known analogues; the audit exposes a ranking default that filters out exactly the compounds discovery is supposed to find. Docking is triage, not proof; the single-format cleavage-complex assay decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC), for publicly funded computational drug-discovery reporting. **Exact change:** require every pipeline report to (a) name the strongest recorded binder in its retrieved slice and state whether it was docked, with the reason if not; (b) split docking slots between composite-score ranking and recorded-potency ranking; and (c) state the assay format and species behind every recorded affinity quoted. **Reversal condition:** if independent audits across many targets show the potency-outlier audit never fires — i.e. similarity-weighted ranking never excludes a stronger recorded binder — the requirement can be retired. The principle is *hifz al-nafs* (protection of life), one of the five objectives of the law: Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for oncology policy, and no classical authority addressed topoisomerase inhibitors). Cancer patients are harmed, indirectly but really, when scarce laboratory budgets chase near-analogues of existing drugs because a ranking formula rewarded resemblance over measured potency. An honest outlier audit is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Staker BL, Hjerrild K, Feese MD, Behnke CA, Burgin AB Jr, Stewart L. The mechanism of topoisomerase I poisoning by a camptothecin analog. *Proc Natl Acad Sci U S A*. 2002;99(24):15387–15392. doi:10.1073/pnas.242259599. PMID: 12426403.
2. RCSB Protein Data Bank. 1K4T: Human DNA topoisomerase I (70 kDa) in complex with the poison topotecan and covalent complex with a 22 base pair DNA duplex (2.10 Å). Accessed 31 December 2026.
3. UniProt P11387 (human DNA topoisomerase 1); ChEMBL target CHEMBL1781 — verified live 31 December 2026.
4. ChEMBL compound records: topotecan CHEMBL84; camptothecin CHEMBL65; CHEMBL10741; CHEMBL307794; CHEMBL335455; CHEMBL338843; CHEMBL1813808. Accessed 31 December 2026.
5. Al-Ghazali. *Al-Mustasfa min 'ilm al-usul* (11th–12th c.). Maqasid passage read in translated excerpt; see Limitations for canon availability.

## Data availability

Pipeline and docking raw outputs are retained in the project workspace (`~/workspace/leadforge-daily/run_top1_2026-12-31.log`, `dock_top1_2026-12-31.log`, `verify_top1_2026-12-31.log`; pipeline JSON in the LeadForge goal `hidden_files/top1-2026-12-31-pipeline.json`) and are available from the author on request. No new experimental data were generated.
