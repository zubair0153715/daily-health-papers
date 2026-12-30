# When the Pipeline Is Right, Docking Still Cannot See Efficacy: Risperidone, Haloperidol and Aripiprazole Within Noise at the Dopamine D2 Receptor (6CM4)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 22 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

The dopamine D2 receptor (DRD2) is the principal target of antipsychotic drugs; risperidone is an approved D2 antagonist. We asked whether a standard automated docking pipeline can benchmark D2 ligands against risperidone. This time identity audit passed: UniProt P14416 (human DRD2), ChEMBL CHEMBL217 (D2 receptor, component P14416) and PDB 6CM4, the risperidone-bound D2 structure (2.87 Å), centre audited on the risperidone ligand with oleic-acid and PEG additives excluded. Docking gave risperidone −11.49/−11.47 kcal/mol in duplicate, haloperidol −11.01, the best pipeline lead (CHEMBL297302) −10.74, aripiprazole −10.20, further leads −9.10 to −10.19, dopamine −6.60 and the negative control metformin −5.01. The ranking separates D2 ligands from non-ligands, but it cannot separate pharmacology that matters: risperidone (antagonist), haloperidol (antagonist with high extrapyramidal liability) and aripiprazole (partial agonist) sit within Vina's ±1–2 kcal/mol noise of each other and of uncharacterised leads, and dopamine, the endogenous agonist, scores near the negative control in an antagonist-shaped pocket. Affinity triage is not efficacy, selectivity or safety. The next step is binding plus functional (cAMP) assay, not a larger screen. The claim would be refuted if a single-format D2 functional assay showed the top pipeline lead acting as a partial agonist while aripiprazole acted as a pure antagonist, reversing their docked order's implied pharmacology.

**Keywords:** dopamine D2 receptor; DRD2; risperidone; haloperidol; aripiprazole; schizophrenia; GPCR; molecular docking; AutoDock Vina; efficacy

## 1. Introduction

Every approved antipsychotic engages the dopamine D2 receptor, as antagonist or partial agonist, and D2 occupancy remains the best predictor of antipsychotic efficacy — and of extrapyramidal side effects and prolactin elevation when occupancy runs too high or too long. In Pakistan, where psychiatric care is scarce and early-intervention services for psychosis are only now being evaluated in low- and middle-income settings [1], the practical formulary question is rarely a novel molecule; it is which existing D2 drug, at what dose, with what metabolic and movement-disorder cost. Risperidone, haloperidol and aripiprazole span that decision: atypical antagonist, first-generation antagonist, and partial agonist respectively.

The D2–risperidone crystal structure (6CM4) [2] made this pocket dockable. The question this benchmark asks is narrower than drug discovery: given a correct target, a correct structure and a correct centre, what does a Vina ranking actually license a researcher to claim?

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark D2 ligands against risperidone well enough to prioritise compounds for functional testing. **Causal identification: association only.** Docking scores are computational associations with a crystal structure; they cannot establish binding, agonism, antagonism, antipsychotic activity, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 22 December 2026 plus the computation below. Every reference was verified against its Europe PMC or publisher record on that date; no citation, PMID or DOI is invented.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 22 December 2026 with target "Dopamine D2 receptor (DRD2)" and query compound risperidone (PubChem CID 5073). Unlike the three companion papers in today's run, identity audit passed at every step: UniProt P14416 (human dopamine receptor D2, 443 residues), ChEMBL CHEMBL217 verified live as human D(2) dopamine receptor with component P14416, 35 bioactivities retrieved, 26 leads ranked (similarities to risperidone 0.13–0.22), and docking into PDB 6CM4, the D2–risperidone complex (2.87 Å) [2], where risperidone scored −11.50 kcal/mol. The leads are genuine D2-ligand chemotypes (butyrophenone-like and related scaffolds), retained as labelled pipeline leads.

### 2.3 Benchmark re-dock with efficacy controls

The benchmark was re-run on 6CM4 with an audited centre. HETATM audit: risperidone (8NU, 30 atoms), three oleic-acid molecules (OLA) and three PEG fragments — crystallisation additives that a largest-ligand rule could mistake for the site. The grid centre (9.93, 5.85, −9.58) is the 8NU centroid recomputed from the HETATM records, additives excluded. Compounds: risperidone (query, docked twice); the pipeline's top four leads; haloperidol (CID 3559), approved D2 antagonist; aripiprazole (CID 60795), approved D2 partial agonist; dopamine (CID 681), the endogenous agonist; and metformin (CID 4091), an approved antidiabetic with no D2 activity, as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; dopamine triggered a catechol PAINS alert, as expected for a catecholamine, and no other compound did. (Two earlier benchmark attempts were interrupted by runtime restarts before saving; the reported run completed and saved normally.)

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid, antagonist-bound, fusion-protein D2 conformation with lipids, waters and additives removed; agonist-state geometry, G-protein coupling, membrane environment and D2/D3/D4 selectivity are unmodelled. Protonation of the conserved aminergic aspartate interaction is implicit in the preparation protocol, not sampled. No binding, functional, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| Risperidone | approved D2 antagonist (query, twice) | −11.49 / −11.47 | 410.5 | 3.59 | none |
| Haloperidol | approved D2 antagonist | −11.01 | 375.9 | 4.43 | none |
| CHEMBL297302 | pipeline lead (D2 chemotype) | −10.74 | 381.5 | 3.77 | none |
| Aripiprazole | approved D2 partial agonist | −10.20 | 448.4 | 4.86 | none |
| CHEMBL4451384 | pipeline lead (D2 chemotype) | −10.19 | 401.9 | 4.96 | none |
| CHEMBL398615 | pipeline lead (D2 chemotype) | −9.41 | 445.6 | 3.28 | none |
| CHEMBL267932 | pipeline lead (D2 chemotype) | −9.10 | 409.5 | 3.56 | none |
| Dopamine | endogenous agonist | −6.60 | 153.2 | 0.60 | catechol_A |
| Metformin | negative control (antidiabetic) | −5.01 | 129.2 | −1.24 | none |

The hypothesis half-survives, and the half that fails is the clinically important half. What docking does here: with provenance correct, it cleanly separates D2 ligands (−9.10 to −11.49) from a non-ligand control (metformin −5.01), and the co-crystallised drug tops the table in duplicate (−11.49/−11.47; pipeline run −11.50), so the protocol is repeatable and the pocket is being scored sensibly. What it cannot do: distinguish risperidone from haloperidol (0.48 kcal/mol apart) although their side-effect burdens differ; distinguish either antagonist from aripiprazole the partial agonist (within 1.3 kcal/mol) although their intrinsic efficacy is opposite in sign; or recognise dopamine, the receptor's own agonist, which scores −6.60 — closer to metformin than to any antipsychotic — because an antagonist-shaped pocket and a size-driven score punish a small polar agonist. The uncharacterised leads CHEMBL297302 (−10.74) and CHEMBL4451384 (−10.19) sit inside the approved-drug band, which licenses exactly one claim: they are worth a binding assay. It does not license "antipsychotic candidate", because agonist, partial agonist and antagonist would all look like this.

## 4. Discussion

The reframe is that D2 is the control case for this whole series: fix provenance, fix the centre, and docking becomes a competent affinity triage — and still says nothing about the properties that decide clinical value. Efficacy (antagonist vs partial agonist), selectivity (D2 vs D3, 5-HT2A, H1, muscarinic), kinetics (residence time), and safety (QT, metabolic, prolactin) are all invisible to a single-structure Vina score. Papers that dock into 6CM4 and announce "better than risperidone" leads are claiming the one thing the method cannot show, since haloperidol and aripiprazole — opposite efficacy, different liability — bracket the same score range. The honest claim template is: "scores within noise of risperidone at 6CM4; binding and functional assays required to determine affinity and efficacy."

Testable hypotheses: (i) CHEMBL297302 displaces a D2 radioligand with Ki below 100 nmol/L, consistent with its −10.74 score; (ii) in a D2 cAMP functional assay, aripiprazole shows partial agonism and risperidone/haloperidol pure antagonism at concentrations where their docking scores are indistinguishable, confirming efficacy is orthogonal to score; (iii) dopamine's functional potency (EC50) is orders of magnitude stronger than its −6.60 docking rank implies. An 8–12-week validation path for a university pharmacology laboratory: weeks 1–3, establish D2 binding (radioligand or fluorescent tracer) with risperidone/haloperidol/aripiprazole controls; weeks 4–7, binding dose–response for the four leads plus D3 and 5-HT2A counter-screens; weeks 8–10, cAMP functional assay classifying each lead as agonist/partial agonist/antagonist; weeks 11–12, write up with efficacy stated before affinity. A lead without a functional classification is not a candidate.

## 5. Limitations

1. One rigid antagonist-bound fusion-protein conformation (6CM4, 2.87 Å), one centre, one protocol; no membrane, G protein, dynamics, or agonist-state structure.
2. Vina noise (±1–2 kcal/mol) covers every gap among risperidone, haloperidol, aripiprazole and the top two leads; their order is not evidence.
3. Efficacy, selectivity, kinetics and safety are unmodelled; dopamine's poor score is a pocket-state artefact, not a potency statement.
4. Pipeline leads are ChEMBL D2 chemotypes of unverified purity, identity and prior art; similarity to risperidone is low (≤0.22) and novelty is unassessed.
5. Dopamine's catechol PAINS alert is a filter artefact for an endogenous catecholamine and is reported for completeness, not as a liability claim.
6. No laboratory data of any kind were generated; nothing here is evidence of binding, efficacy, antipsychotic activity or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled.

## 6. Conclusion

With the right target, structure and centre, docking ranks D2 ligands sensibly and buries the negative control — and still cannot tell an antagonist from a partial agonist, or risperidone from haloperidol. Docking is triage, not proof; at D2 it triages affinity only. The binding and cAMP assays decide.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational pharmacology reports to state, in the abstract, which properties the method cannot determine (for GPCRs: efficacy, selectivity, safety) and to include a known non-ligand control, so "better than risperidone" claims cannot be made from docking scores alone. **Reversal condition:** if independent audits show such overclaims have disappeared from funded reports, the requirement can be retired. The principle is *hifz al-'aql* (protection of intellect) alongside *hifz al-nafs* (protection of life): patients with psychosis in under-served settings [1] are harmed twice by inflated claims — once by diverted research money, once by false hope. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for psychiatric policy, and no classical authority addressed DRD2). Honest claim limits are how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Farooq S, Fonseka N, Wellappuli N, et al. Translating Evidence for Early Intervention in Psychosis (TRANSLATE): protocol for evaluating the implementation of early intervention in psychosis in low and lower-middle income countries. *Early Interv Psychiatry*. 2026. doi:10.1111/eip.70243. PMID: 42905631.
2. Wang S, Che T, Levit A, Shoichet BK, Wacker D, Roth BL. Structure of the D2 dopamine receptor bound to the atypical antipsychotic drug risperidone. *Nature*. 2018. doi:10.1038/nature25758. PMID: 29466326.
3. RCSB Protein Data Bank. 6CM4: Structure of the D2 dopamine receptor bound to the atypical antipsychotic drug risperidone (2.87 Å). Accessed 22 December 2026.
4. UniProt P14416 (human dopamine receptor D2); ChEMBL target CHEMBL217 (human D(2) dopamine receptor, component P14416) — verified live 22 December 2026.
5. PubChem compound records: risperidone CID 5073; haloperidol CID 3559; aripiprazole CID 60795; dopamine CID 681; metformin CID 4091. Accessed 22 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit excluding oleic-acid/PEG additives, are retained in the project workspace (`hidden_files/dock-HP-244-2026-12-22.json`, `dock-HP-244-2026-12-22-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
