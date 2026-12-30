# The Pipeline Docked Into a Lipid, and the Top Lead Is a Failed Drug: Anacetrapib, Obicetrapib and Torcetrapib at CETP (4EWS), With Safety Invisible

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 23 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Cholesteryl ester transfer protein (CETP) moves cholesteryl esters from HDL to apoB lipoproteins; obicetrapib is an investigational CETP inhibitor in a class where torcetrapib, dalcetrapib, evacetrapib and anacetrapib all failed to become drugs. We asked whether a standard automated docking pipeline can benchmark CETP ligands against obicetrapib. Identity audit caught the pipeline docking into a lipid: its auto-picked structure 2OBD had a grid centre exactly at the cholesteryl oleate centroid. Audited by accession — UniProt P11597, ChEMBL CHEMBL3572 (component P11597) — the corrected benchmark used 4EWS (2.59 Å), centre on the co-crystallised inhibitor 0RP, lipids excluded. Docking gave anacetrapib −11.52 kcal/mol, obicetrapib −10.46/−10.61 in duplicate, torcetrapib −9.51, the pipeline's top lead CHEMBL479527 −9.53 — torcetrapib itself by formula and descriptors — and metformin −4.27. The ranking rewards size and lipophilicity (logP 8–10) inside a lipid tunnel and cannot see the off-target safety failure that killed torcetrapib or the outcome failures that followed. The next step is a CETP activity and off-target panel, not a larger screen. The claim would be refuted if a single-format CETP transfer assay ranked anacetrapib, obicetrapib and torcetrapib in their docked order with matching potency gaps and no off-target signal separated them.

**Keywords:** cholesteryl ester transfer protein; CETP; obicetrapib; anacetrapib; torcetrapib; HDL; lipid tunnel; molecular docking; AutoDock Vina; off-target safety

---

## 1. Introduction

CETP inhibition raises HDL cholesterol and lowers LDL cholesterol, which made it one of the most pursued and most disappointing mechanisms in cardiovascular medicine. Torcetrapib was stopped for excess mortality with off-target blood-pressure and aldosterone effects; dalcetrapib and evacetrapib failed on outcomes despite lipid changes; anacetrapib reduced events modestly but was not developed further. Obicetrapib, a later, more potent and selective CETP inhibitor, is in late-stage development, with pooled phase-3 safety analyses reported [1]. The crystal structure explains the chemistry: CETP contains a long hydrophobic tunnel holding bound lipids [2], and its inhibitors are large, extremely lipophilic molecules that plug that tunnel. For a docking pipeline, CETP is therefore a trap twice over — the structure is full of lipids that look like ligands to a centre-picking rule, and the score rewards exactly the size and greasiness that make these compounds hard drugs.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark CETP ligands against obicetrapib well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, CETP inhibition, lipid changes, cardiovascular benefit, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 23 December 2026 plus the computation below. Every reference was verified against its Europe PMC or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing CETP or lipoprotein transfer; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 23 December 2026 with target "Cholesteryl ester transfer protein (CETP)" and query compound obicetrapib (PubChem CID 11498596). Target identity audit passed: UniProt P11597 (human CETP, 493 residues), ChEMBL CHEMBL3572 verified live with component P11597, 57 bioactivities retrieved, 26 leads ranked. The top lead, CHEMBL479527 (similarity 0.64), matches torcetrapib's molecular formula and descriptors exactly (C26H25F9N2O4) — a failed drug returned as a lead, reported as such. The pipeline's own docking step failed audit and was stopped: it auto-picked PDB 2OBD and a grid centre (10.70, −0.87, 41.06) that is exactly the centroid of cholesteryl oleate (2OB, chain A residue 502), a bound lipid — the largest-HETATM trap in a lipid tunnel. One lead docked for over ten minutes at that centre before the run was stopped, following the precedent of earlier papers in this series where the auto-picked centre failed audit.

### 2.3 Benchmark re-dock with class controls

Auditing by UniProt accession P11597 gives only three experimental CETP entries (2OBD, 4EWS, 4F2A). The benchmark used 4EWS, CETP in complex with inhibitors (2.59 Å). HETATM audit: the inhibitor 0RP (41 atoms), two cholesteryl oleate molecules (2OB), a phospholipid (DLP, 54 atoms — larger than the inhibitor), glycans and buffer. The grid centre (9.43, 1.49, 37.90) is the 0RP centroid recomputed from the HETATM records; all lipids were excluded. Compounds, in a reduced set because CETP ligands dock slowly (each large lipophilic ligand took roughly 5–13 minutes under load): obicetrapib (query, docked twice); the pipeline's top lead; anacetrapib (CID 11556427) and torcetrapib (CID 159325), discontinued CETP inhibitors; and metformin (CID 4091), an approved antidiabetic with no CETP activity, as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert, while every CETP ligand carries two Lipinski violations (molecular weight and logP).

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise, and in a hydrophobic tunnel the score is dominated by size and lipophilic contact area. The receptor is one rigid conformation with its bound lipids removed; the tunnel's lipid occupancy, HDL/LDL particle context, and CETP's transfer mechanism are unmodelled. Off-target pharmacology — the aldosterone/blood-pressure signal that killed torcetrapib — and clinical outcome benefit are invisible to docking. No CETP activity, lipid, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| Anacetrapib | discontinued CETP inhibitor | −11.52 | 637.5 | 9.76 | none |
| Obicetrapib | investigational CETP inhibitor (query, twice) | −10.46 / −10.61 | 722.6 | 8.67 | none |
| CHEMBL479527 | pipeline lead (= torcetrapib formula) | −9.53 | 600.5 | 8.20 | none |
| Torcetrapib | discontinued CETP inhibitor (safety) | −9.51 | 600.5 | 8.20 | none |
| Metformin | negative control (antidiabetic) | −4.27 | 129.2 | −1.24 | none |

Three findings. First, the centre audit is the result: an unaudited pipeline docks CETP ligands into a cholesteryl oleate molecule and would report scores for a lipid's address, not an inhibitor's. In a tunnel built to hold lipids, "largest HETATM" is a lipid-selection rule. Second, the top pipeline lead is torcetrapib itself (−9.53 vs −9.51 named; identical formula and descriptors) — the screen's best new idea is the class's most famous failure, returned without its history. Third, the corrected ranking is a lipophilicity table: anacetrapib (logP 9.76) −11.52, obicetrapib (logP 8.67) −10.46, torcetrapib (logP 8.20) −9.51, all far from the non-ligand control (metformin −4.27), with gaps at the edge of Vina's ±1–2 kcal/mol noise and every compound carrying two Lipinski violations. Nothing in the order speaks to why torcetrapib harmed patients, why dalcetrapib and evacetrapib failed outcomes, or whether obicetrapib will succeed where they did not; those are off-target, pharmacokinetic and outcome-trial questions. The honest claim template is: "scores in a lipid tunnel at 4EWS, ordered by size and logP; CETP activity and off-target panels required."

## 4. Discussion

The reframe is that CETP punishes both naive structure handling and naive score reading. Structure handling: with three experimental entries and a tunnel full of bound lipids, centre selection is the whole benchmark; accession audit plus HETATM inspection — inhibitor 0RP chosen over the larger phospholipid DLP — is what makes the numbers about CETP inhibition at all. Score reading: a hydrophobic tunnel will always reward bigger, greasier molecules, so a docking "win" in this class is close to a logP measurement, and the properties that decided the class's history — torcetrapib's off-target aldosterone effect, the outcome failures despite HDL raising, anacetrapib's long tissue half-life — sit entirely outside the table. The rediscovery of torcetrapib as the top lead completes the lesson: similarity screens return known compounds, and in a class defined by failures, deduplication against named drugs is also a safety-history check. Obicetrapib's case will be made by its outcome trial and safety data [1], not by −10.46 kcal/mol.

Testable hypotheses: (i) in a single-format CETP transfer assay, anacetrapib, obicetrapib and torcetrapib inhibit at concentrations whose order does not match their docked/logP order; (ii) torcetrapib shows off-target signals (e.g. aldosterone-related readouts in adrenal cells) at concentrations where obicetrapib does not, separating them in a way docking cannot; (iii) a centre-audit step rejecting lipid HETATM groups changes CETP docking conclusions versus largest-HETATM centres. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish a CETP transfer/activity assay with obicetrapib and torcetrapib controls; weeks 4–7, dose–response for anacetrapib and any genuinely novel lead, with solubility limits stated given logP 8–10; weeks 8–10, off-target counter-screening as reagents allow; weeks 11–12, write up with activity and off-target data stated before docking scores. A CETP lead without an off-target panel repeats the class's history.

## 5. Limitations

1. One rigid conformation (4EWS, 2.59 Å) with bound lipids removed; tunnel lipid occupancy, lipoprotein particles and transfer mechanism are unmodelled.
2. Scores in a hydrophobic tunnel track size/logP; gaps among anacetrapib, obicetrapib and torcetrapib are at the edge of Vina noise (±1–2 kcal/mol).
3. Reduced compound set (five dockings plus duplicate) because CETP ligands dock slowly; dalcetrapib and evacetrapib were not docked in the corrected benchmark.
4. Off-target safety, pharmacokinetics (including tissue accumulation) and cardiovascular outcomes are unmodelled and cannot be inferred.
5. The top pipeline lead matches torcetrapib by formula/descriptors; the identification rests on that identity, stated openly.
6. No laboratory data of any kind were generated; nothing here is evidence of binding, CETP inhibition, lipid change, benefit or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses CETP; that gap is named, not filled.

## 6. Conclusion

Audit the centre or the pipeline docks into a lipid; audit the leads or it returns torcetrapib as a discovery; read the scores and they rank greasiness, not safety or outcomes. Docking is triage, not proof; at CETP it triages tunnel fit only. The activity, off-target and outcome data decide.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to (a) document grid-centre selection with HETATM audit explicitly excluding lipids, glycans and buffer, and (b) deduplicate ranked leads against named drugs including discontinued ones, so a failed drug cannot re-enter as a novel lead without its history. **Reversal condition:** if independent audits show lipid-centre docking and failed-drug rediscovery have disappeared from funded reports, the requirement can be retired. The principle is *hifz al-'aql* (protection of intellect) alongside *hifz al-nafs* (protection of life): cardiovascular patients are harmed twice by inflated claims — once by diverted research money, once by false hope. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for cardiology policy, and no classical authority addressed CETP). Honest claim limits are how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Nelson AJ, Kastelein JJ, Ditmarsch M, et al. Obicetrapib safety analysis: pooled phase 3 clinical trial experience. 2026. doi:10.1016/j.ajpc.2026.101547. PMID: 42395092.
2. Qiu X, Mistry A, Ammirati MJ, et al. Crystal structure of cholesteryl ester transfer protein reveals a long tunnel and four bound lipid molecules. *Nat Struct Mol Biol*. 2007. doi:10.1038/nsmb1197. PMID: 17237796.
3. RCSB Protein Data Bank. 4EWS: Crystal structure of cholesteryl ester transfer protein in complex with inhibitors (2.59 Å); 2OBD: crystal structure of cholesteryl ester transfer protein (lipid-bound, pipeline auto-pick, not used for corrected docking). Accessed 23 December 2026.
4. UniProt P11597 (human cholesteryl ester transfer protein); ChEMBL target CHEMBL3572 (component P11597) — verified live 23 December 2026.
5. PubChem compound records: obicetrapib CID 11498596; anacetrapib CID 11556427; torcetrapib CID 159325; metformin CID 4091. Accessed 23 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the lipid-centre audit on 2OBD and the corrected centre audit on 0RP in 4EWS, are retained in the project workspace (`hidden_files/dock-HP-246-2026-12-23.json`, `dock-HP-246-2026-12-23-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
