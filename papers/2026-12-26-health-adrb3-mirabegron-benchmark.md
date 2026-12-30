# Agonism Is Invisible to the Score: Mirabegron, Vibegron, Solabegron and an Antagonist Control at the Beta-3 Adrenergic Receptor (9IJE)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 26 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

The beta-3 adrenergic receptor (ADRB3) relaxes detrusor smooth muscle, and its agonists mirabegron and vibegron are approved for overactive bladder. We asked whether a standard automated docking pipeline can benchmark ADRB3 ligands against mirabegron. Identity audit passed: UniProt P13945 (human ADRB3), ChEMBL CHEMBL246 (single-protein component P13945). The pipeline found no structure because its picker only accepts X-ray entries; the corrected benchmark used PDB 9IJE, the 2.34 Å cryo-EM structure of epinephrine-activated human ADRB3, centred on the epinephrine ligand (ALE). Docking gave vibegron −9.02 kcal/mol, solabegron −8.59, pipeline lead CHEMBL3128189 −8.56, mirabegron −8.34, −8.21 and −8.17 in triplicate, lead CHEMBL488223 −8.23, propranolol −7.46, epinephrine −6.36, and metformin −4.81 as negative control. Propranolol is a beta-1/beta-2 antagonist, the wrong subtype and the wrong pharmacology, yet it docks within about 0.8 kcal/mol of mirabegron, while the endogenous agonist epinephrine, whose pose defines the grid, scores near the bottom. All agonist and lead scores sit within Vina's ±1–2 kcal/mol noise, and a docking score contains no information about agonist efficacy, subtype selectivity, or bladder relaxation. The claim would be refuted if a cAMP functional assay at ADRB3, with beta-1/beta-2 counter-screens, reproduced the docked order with propranolol inactive and epinephrine clearly more potent than the synthetic agonists.

**Keywords:** ADRB3; beta-3 adrenergic receptor; mirabegron; vibegron; solabegron; propranolol; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

Overactive bladder — urgency, frequency and nocturia, with or without urge incontinence — is commonly treated first with antimuscarinic drugs, whose dry mouth, constipation and cognitive effects limit persistence. Beta-3 adrenergic receptor agonists offer a different mechanism: ADRB3 activation relaxes detrusor smooth muscle during bladder filling. Mirabegron was the first drug in the class; a prespecified pooled analysis of three randomised, double-blind, placebo-controlled phase III studies showed significant improvements in incontinence episodes and micturitions versus placebo, with a safety profile distinct from antimuscarinics [1]. Vibegron, a later and more selective beta-3 agonist, is also approved, and its efficacy, safety and patient-reported outcomes have been comprehensively reviewed [2]. Solabegron (GW427353) is an investigational beta-3 agonist studied in other indications; it decreased excitability of human enteric neurons via somatostatin release in human tissue experiments [3]. The endogenous agonist is epinephrine, and the pharmacological opposite is represented by propranolol, a non-selective beta-1/beta-2 antagonist with no intended beta-3 agonist activity. A docking pipeline that reports a new ADRB3 lead owes a comparison against these compounds under one protocol — including a wrong-subtype antagonist control and the endogenous agonist itself.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-structure ligand site — can benchmark ADRB3 ligands against mirabegron well enough to prioritise compounds for functional testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, agonist efficacy, selectivity, or clinical benefit.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 26 December 2026 plus the computation below. Every reference was verified against its Europe PMC, RCSB or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing adrenergic receptors or overactive bladder pharmacology; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 26 December 2026 with target "Beta-3 adrenergic receptor (ADRB3)" and query compound mirabegron (PubChem CID 9865528). Identity audit passed. UniProt resolved to P13945, human beta-3 adrenergic receptor (gene ADRB3, 408 residues). ChEMBL target CHEMBL246 was verified live as the single-protein target "Beta-3 adrenergic receptor", *Homo sapiens*, with sole component P13945. Fifty-four bioactivities were retrieved and 26 leads ranked; the top distinct leads were CHEMBL3128189 (similarity 0.388) and CHEMBL488223 (0.346), ChEMBL-recorded ADRB3 actives whose recorded assay values were not relied upon here. Pipeline docking reported no PDB structure: its structure picker accepts only X-ray entries, and the experimental ADRB3 structures are cryo-EM. That is a picker limitation, not an absence of structure, and it is corrected below rather than reported as "no structure exists".

### 2.3 Benchmark re-dock with class, endogenous and antagonist controls

Structure 9IJE is the epinephrine-activated human beta-3 adrenergic receptor at 2.34 Å by cryo-EM, deposited with the companion carazolol structure 9IJD in a study of beta-3 agonist activity of a beta-blocker [4]. HETATM audit: the only non-water hetero group in the PDB file is ALE (chain R, residue 401), the epinephrine ligand, whose centroid (126.27, 114.97, 160.87) defines the grid centre; no cofactor, glycan, lipid or buffer group competes for centre selection. Compounds: mirabegron (query, docked three times across pipeline and duplicate entries); the two pipeline leads above; vibegron (CID 44472635), an approved beta-3 agonist [2]; solabegron (CID 9887812), an investigational beta-3 agonist [3]; epinephrine (CID 5816), the endogenous agonist; propranolol (CID 4946), a beta-1/beta-2 antagonist included deliberately as wrong-subtype, wrong-pharmacology control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; only epinephrine triggered a PAINS alert (catechol_A), which is expected chemistry for a catecholamine, not a discovery.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise; mirabegron's triplicate scores (−8.34, −8.21, −8.17) show run-to-run reproducibility within 0.17 kcal/mol, which is not the same as accuracy. The receptor is one rigid, agonist-activated cryo-EM conformation in a G-protein complex; membrane lipids, waters, sodium pocket dynamics, receptor activation transitions, G-protein coupling, beta-arrestin bias, and beta-1/beta-2 selectivity are all unmodelled. Most importantly, a docking score is an affinity-like quantity: it contains no term for intrinsic efficacy, so agonist, partial agonist and antagonist are indistinguishable in principle, not merely in noise. No binding, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| Vibegron | approved beta-3 agonist | −9.02 | 444.5 | 2.77 | none |
| Solabegron | investigational beta-3 agonist | −8.59 | 410.9 | 4.44 | none |
| CHEMBL3128189 | pipeline lead, similarity 0.388 | −8.56 | 436.6 | 3.86 | none |
| Mirabegron | approved beta-3 agonist (query, three docks) | −8.34 / −8.21 / −8.17 | 396.5 | 2.77 | none |
| CHEMBL488223 | pipeline lead, similarity 0.346 | −8.23 | 435.5 | 3.68 | none |
| Propranolol | beta-1/beta-2 antagonist (wrong subtype) | −7.46 | 259.4 | 2.58 | none |
| Epinephrine | endogenous agonist | −6.36 | 183.2 | 0.35 | catechol_A |
| Metformin | negative control | −4.81 | 129.2 | −1.24 | none |

The headline is the pair of controls. Propranolol, an antagonist aimed at the wrong beta subtypes, docks at −7.46 kcal/mol — within about 0.8 kcal/mol of mirabegron's mean and well inside the noise band that separates it from every agonist in the table. Epinephrine, the endogenous agonist whose experimental pose defines the grid centre, scores −6.36, second from bottom, because it is small (MW 183.2) and polar, and Vina rewards buried hydrophobic surface. Size explains much of the order: the five best scores belong to the five largest molecules (MW 396–445), and the two smallest pharmacologically real ligands sit at the bottom. On the ±1–2 kcal/mol yardstick, vibegron, solabegron, both leads and mirabegron are indistinguishable from each other; vibegron's apparent lead over mirabegron (about 0.7–0.9 kcal/mol) is a size-consistent difference, not a potency ranking, and it says nothing about the selectivity advantage for which vibegron was actually developed [2]. The honest claim template is: "CHEMBL3128189 docked within noise of mirabegron, vibegron and solabegron at 9IJE; ADRB3 agonism, efficacy and subtype selectivity are untested."

## 4. Discussion

The reframe is that for a GPCR agonist target, the benchmark's most useful rows are its controls, because they expose two distinct failures at once. The first is the familiar size bias of raw Vina scores, visible here in the endogenous ligand finishing near the bottom of its own pocket. The second is deeper: even a perfect affinity predictor could not rank these compounds for the therapeutic question, because overactive-bladder benefit depends on agonist efficacy at ADRB3 and on sparing beta-1/beta-2 receptors in heart and airways — quantities a docking score does not contain. Propranolol's respectable score is therefore not an anomaly to explain away; it is the expected output of a method that scores pocket fit, applied to a question about signalling. The companion structure in the same deposition makes the point from the other direction: carazolol, classed as a beta-blocker, shows beta-3 agonist activity, which is why its ADRB3 complex was solved at all [4]. Pharmacological labels do not map onto docking scores in either direction. The pipeline leads are genuine mirabegron-like chemotypes and ChEMBL-recorded actives, which is a reason to test them in a functional assay, not a reason to call them candidates, and certainly not agonists.

Testable hypotheses: (i) in a cAMP accumulation assay in ADRB3-expressing cells, mirabegron, vibegron, solabegron and epinephrine raise cAMP while propranolol does not at matched concentrations, reversing the docked position of epinephrine; (ii) CHEMBL3128189 and CHEMBL488223 show no greater ADRB3 efficacy or potency than mirabegron once size is accounted for; (iii) beta-1/beta-2 counter-screens separate vibegron from mirabegron and propranolol in a way the single-structure scores cannot. An 8–12-week validation path for a university pharmacology laboratory: weeks 1–3, establish an ADRB3 cAMP assay with mirabegron and epinephrine controls; weeks 4–7, dose–response for the two leads and solabegron; weeks 8–10, beta-1/beta-2 counter-screens including propranolol; weeks 11–12, write up with the antagonist and endogenous controls stated in the abstract. Only a selective functional agonist earns further work.

## 5. Limitations

1. One rigid agonist-activated cryo-EM conformation (9IJE, 2.34 Å); activation dynamics, membrane, waters and G-protein coupling are unmodelled.
2. A beta-1/beta-2 antagonist scored within noise of the approved agonists; the protocol demonstrates no pharmacological specificity in this table.
3. Docking scores contain no efficacy term; agonist, partial agonist and antagonist cannot be distinguished by this method in principle.
4. Raw Vina scores favour large molecules; the endogenous agonist (MW 183.2) scored near the bottom of its own pocket.
5. Epinephrine triggered a catechol PAINS alert; for an endogenous catecholamine this is expected chemistry and is reported, not hidden.
6. Pipeline leads are ChEMBL-recorded actives of unverified purity and prior art; their recorded assay values were not relied upon.
7. No laboratory data of any kind were generated; nothing here is evidence of binding, agonism, selectivity, efficacy or safety.
8. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses adrenergic pharmacology; that gap is named, not filled.

## 6. Conclusion

At an audited ADRB3 centre, approved and investigational agonists, pipeline leads and a wrong-subtype antagonist all dock within or near noise of each other, while the endogenous agonist scores near the bottom. That control pattern is the yardstick every claim from this protocol must clear. Docking is triage, not proof; the functional cAMP assay, with its subtype counter-screens, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports on GPCR targets to dock the endogenous ligand and a wrong-subtype or opposite-pharmacology control under the same protocol, to report molecular weight beside every score, and to ban the words "agonist" and "antagonist" from conclusions drawn from docking alone. **Reversal condition:** if independent audits show endogenous-ligand controls and efficacy language discipline are routine, the requirement can be retired. The principle is *hifz al-'aql* (protection of intellect) alongside *hifz al-nafs* (protection of life): patients with overactive bladder, for whom mirabegron's phase III benefit was real but modest [1], are harmed by inflated agonist claims that divert scarce laboratory resources toward compounds never shown to signal. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for urology policy, and no classical authority addressed adrenergic receptors). Honest control reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Nitti VW, Khullar V, van Kerrebroeck P, Herschorn S, Cambronero J, Angulo JC, et al. Mirabegron for the treatment of overactive bladder: a prespecified pooled efficacy analysis and pooled safety analysis of three randomised, double-blind, placebo-controlled, phase III studies. *International Journal of Clinical Practice*. 2013. doi:10.1111/ijcp.12194. PMID: 23692526.
2. Peyronnet B, Brucker BM, De Nunzio C, Gratzke C, Heesakkers J, Michel MC, et al. Vibegron in overactive bladder: a comprehensive review of efficacy, safety and patient-reported outcomes. *World Journal of Urology*. 2025. doi:10.1007/s00345-025-05799-8. PMID: 40856729.
3. Schemann M, Hafsi N, Michel K, Kober OI, Wollmann J, Li Q, et al. The beta3-adrenoceptor agonist GW427353 (solabegron) decreases excitability of human enteric neurons via release of somatostatin. *Gastroenterology*. 2010. doi:10.1053/j.gastro.2009.09.046. PMID: 19786030.
4. Zheng S, Zhang S, Dai S, Chen K, Gao K, Sun X, Lin B, Liu X. Molecular mechanism of the beta3 AR agonist activity of a beta-blocker. *ChemPlusChem*. 2024. doi:10.1002/cplu.202400288. PMID: 39046191. Structures 9IJD (carazolol) and 9IJE (epinephrine).
5. RCSB Protein Data Bank. 9IJE: Epinephrine-activated human beta3 adrenergic receptor (2.34 Å, cryo-EM). Accessed 26 December 2026.
6. UniProt P13945 (human beta-3 adrenergic receptor, ADRB3); ChEMBL target CHEMBL246 (single-protein component P13945) — verified live 26 December 2026.
7. PubChem compound records: mirabegron CID 9865528; vibegron CID 44472635; solabegron CID 9887812; epinephrine CID 5816; propranolol CID 4946; metformin CID 4091. Accessed 26 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on the ALE epinephrine ligand in 9IJE, are retained in the project workspace (`hidden_files/dock-HP-273-2026-12-26.json`, `dock-HP-273-2026-12-26-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
