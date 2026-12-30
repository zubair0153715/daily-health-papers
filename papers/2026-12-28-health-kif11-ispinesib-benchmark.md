# One Lead Ahead, One Lead Undockable, One Control Unfinished: Ispinesib and Pipeline Leads at KIF11/Eg5 (4AP0)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 28 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Kinesin-like protein KIF11 (Eg5) is the mitotic kinesin required for bipolar spindle formation; its inhibition produces monoastral spindles and mitotic arrest, and ispinesib is an investigational allosteric Eg5 inhibitor, not an approved cancer therapy. We asked whether a standard automated docking pipeline can benchmark Eg5 ligands against ispinesib. Identity audit passed: UniProt P52732 (human KIF11), ChEMBL CHEMBL4581 (single-protein component P52732). Docking at PDB 4AP0, the 2.59 Å Eg5 motor domain complex with Mg-ADP and ispinesib, centred on co-crystallised ispinesib (G7X, chain A) with ADP excluded from centre selection, gave pipeline lead CHEMBL1829430 −10.03, ispinesib −8.99, CHEMBL5614288 −8.91, CHEMBL247044 −8.48 and metformin −4.95 kcal/mol. CHEMBL2347651, the lead most similar to ispinesib (0.928), could not be docked because its structure has two fragments, and paclitaxel, the wrong-target microtubule control, did not finish docking in over 15 minutes of Vina time and was terminated without a score. The leads carry ChEMBL-recorded IC50 values of 0.2–1.2 nM, yet every margin over ispinesib except the top lead sits inside Vina's ±1–2 kcal/mol noise, and the specificity control is missing, so the table cannot rank antimitotic potency. The claim would be refuted if a single-format Eg5 ATPase assay reproduced the docked order with paclitaxel inactive.

**Keywords:** KIF11; Eg5; ispinesib; mitotic kinesin; paclitaxel; cancer; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

Eg5 (KIF11) is a plus-end-directed kinesin that slides antiparallel microtubules apart to build the bipolar mitotic spindle. Inhibiting Eg5 collapses the spindle into a monoaster, arrests cells in mitosis and can drive apoptosis, which made Eg5 an attractive alternative to microtubule-targeting drugs such as paclitaxel, whose target is tubulin itself. Ispinesib is the best-known Eg5 inhibitor: it binds an allosteric induced-fit pocket formed by loop 5, away from the ATP site, and reached clinical trials in cancer without becoming an approved therapy. The ternary Eg5–ADP–ispinesib crystal structure shows ispinesib occupying that allosteric pocket with extensive hydrophobic contacts [1]. Paclitaxel therefore makes a clean wrong-target control in principle — an antimitotic drug that does not bind Eg5 — although, as reported below, its size defeated the docking protocol in practice. A docking pipeline that reports new Eg5 leads owes a benchmark against ispinesib, against a wrong-target antimitotic, and against a negative control.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark Eg5 ligands against ispinesib well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one motor-domain structure; they cannot establish binding, ATPase inhibition, monoaster formation, cancer-cell killing, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 28 December 2026 plus the computation below. Every reference was verified against its RCSB or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing mitotic kinesins; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 28 December 2026 with target "Kinesin-like protein KIF11 (KIF11)" and query compound ispinesib (PubChem CID 6851740). Identity audit passed. UniProt resolved to P52732, human KIF11. ChEMBL target CHEMBL4581 was verified live as the single-protein target "Kinesin-like protein KIF11", *Homo sapiens*, with sole component P52732. Fifty-three bioactivities were retrieved and 26 leads ranked. The top distinct leads were CHEMBL1829430 (similarity to ispinesib 0.542, ChEMBL-recorded IC50 1.0 nM), CHEMBL2347651 (0.928, IC50 1.2 nM), CHEMBL5614288 (0.323, IC50 1.07 nM) and CHEMBL247044 (0.255, IC50 0.2 nM). Those recorded values are ChEMBL assay records, not measurements made here, and their assay formats were not re-audited. The pipeline's own docking at PDB 3ZCW (1.69 Å) gave CHEMBL5614288 −7.73, CHEMBL247044 −7.37, ispinesib −6.69 and CHEMBL1829430 −6.42 kcal/mol, with CHEMBL2347651 failing because its structure has two fragments — a different order from the benchmark below, at scores about 2 kcal/mol weaker overall.

### 2.3 Benchmark re-dock with controls

Structure 4AP0 is the human Eg5 motor domain in ternary complex with Mg-ADP and ispinesib at 2.59 Å [1]. HETATM audit: the file contains four chains, each with ispinesib (G7X) and ADP, plus magnesium and chloride ions. The grid centre (8.86, 1.01, 29.43) is the chain-A G7X centroid; ADP was excluded from centre selection — centring on ADP would have benchmarked the ATP site, not the allosteric ispinesib pocket. Compounds: the four pipeline leads above; ispinesib (CID 6851740), the investigational query drug and co-crystallised ligand; paclitaxel, a microtubule-stabilising antimitotic included deliberately as wrong-target control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for the docked compounds; none triggered a PAINS alert. Paclitaxel did not finish docking after more than 15 minutes of Vina CPU time under this protocol and was terminated without a score; that failure is reported in the table, not replaced with an invented number. The receptor preparation keeps protein atoms only, so ADP and Mg2+ present in 4AP0 are absent from the docked receptor.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid motor-domain conformation crystallised with ispinesib itself, in an ADP state, so pocket shape may favour ispinesib-like poses and the allosteric mechanism — loop-5 rearrangement coupling to the neck linker — is unmodelled. Selectivity over other kinesins, cellular monoaster formation, efflux, and the neutropenia that limited Eg5 inhibitors clinically are all unmodelled. No binding, ATPase, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL1829430 | pipeline lead, similarity 0.542, recorded IC50 1.0 nM | −10.03 | 489.6 | 4.46 | none |
| Ispinesib | investigational Eg5 inhibitor (query, co-crystallised) | −8.99 | 517.1 | 5.59 | none |
| CHEMBL5614288 | pipeline lead, similarity 0.323, recorded IC50 1.07 nM | −8.91 | 469.6 | 4.74 | none |
| CHEMBL247044 | pipeline lead, similarity 0.255, recorded IC50 0.2 nM | −8.48 | 381.5 | 4.18 | none |
| Metformin | negative control | −4.95 | 129.2 | −1.24 | none |
| CHEMBL2347651 | pipeline lead, similarity 0.928, recorded IC50 1.2 nM | not docked (two fragments) | 613.2 | 5.10 | none |
| Paclitaxel | microtubule antimitotic (wrong target) | not completed (>15 min, terminated) | — | — | — |

Three readings are honest and one is not. First, the coarse separation works: every Eg5 inhibitor docked scores between −8.48 and −10.03, while metformin scores −4.95. Second, the fine order does not work. CHEMBL1829430 leads ispinesib by 1.04 kcal/mol, inside Vina noise; CHEMBL5614288 ties ispinesib; and CHEMBL247044, the lead with the strongest recorded IC50 (0.2 nM), docks last among inhibitors. The pipeline's own docking at a second structure (3ZCW) reversed the lead order and put ispinesib ahead of CHEMBL1829430, at uniformly weaker scores — structure choice moves this ranking more than chemistry does. Third, two rows are missing for mechanical reasons that bias the table: the most ispinesib-like lead (CHEMBL2347651, similarity 0.928) is undockable as recorded because its structure has two fragments, and the wrong-target control paclitaxel never finished, so this benchmark has no specificity test at all. The dishonest reading would be "CHEMBL1829430 beats ispinesib by 1.04 kcal/mol and is therefore the better Eg5 drug." The recorded 1.0 nM IC50 is a reason to test that compound in an Eg5 ATPase assay; a sub-noise margin, without a completed wrong-target control, is not evidence of superiority. The honest claim template is: "CHEMBL1829430 docked within noise ahead of ispinesib at 4AP0 and behind it at 3ZCW; Eg5 inhibition and antimitotic activity are untested here."

## 4. Discussion

The reframe is that this benchmark's missing rows carry as much information as its scores. Salt-form and multi-fragment structures silently remove exactly the compounds most similar to the query drug — CHEMBL2347651 at similarity 0.928 is presumably an ispinesib salt or close analogue, and the protocol cannot dock it as recorded. A pipeline that cannot dock its most similar lead, and cannot finish docking a large wrong-target control in 15 minutes, has practical limits that a ranked score table hides. Paclitaxel's failure is itself a protocol finding: exhaustiveness 8 in a 22.5 Å box is not a fixed-cost operation, and control selection must respect ligand size or the specificity test quietly disappears — as it did here, and the paper must say so rather than claim a specificity it never measured. The structure dependence is the third lesson: 4AP0 and 3ZCW give different orders and different absolute scores for the same compounds, because the allosteric pocket is an induced-fit feature whose shape depends on the ligand and nucleotide state crystallised. Eg5 drug development did not fail for lack of nanomolar inhibitors — every recorded value in this table is nanomolar — it struggled with clinical benefit and toxicity in unselected patients. No row here speaks to that.

Testable hypotheses: (i) in a single-format Eg5 ATPase assay, CHEMBL1829430, CHEMBL5614288 and CHEMBL247044 inhibit at low nanomolar concentrations while paclitaxel is inactive, supplying the specificity test docking could not; (ii) the leads produce monoastral spindles in cells at concentrations matching ATPase potency; (iii) salt-corrected CHEMBL2347651 docks and assays as an ispinesib-like inhibitor, confirming the fragment artefact. An 8–12-week validation path for a university cell-biology laboratory: weeks 1–3, establish an Eg5 ATPase assay with ispinesib and paclitaxel controls; weeks 4–7, dose–response for the dockable leads plus salt-corrected CHEMBL2347651; weeks 8–10, cellular monoaster imaging; weeks 11–12, write up with the undockable lead and unfinished control stated in the abstract. Only a selective Eg5 inhibitor with cellular phenotype earns further work.

## 5. Limitations

1. The wrong-target control, paclitaxel, did not finish docking in over 15 minutes and was terminated; this benchmark has no completed specificity test.
2. The most ispinesib-like lead (CHEMBL2347651, similarity 0.928) could not be docked because its structure has two fragments; it is reported, not silently dropped.
3. One rigid Eg5 motor-domain conformation (4AP0, 2.59 Å) crystallised with ispinesib; a second structure (3ZCW) reversed the lead order at uniformly weaker scores.
4. The docked receptor lacks ADP and Mg2+ present in 4AP0; nucleotide-state coupling of the allosteric pocket is unmodelled.
5. Recorded ChEMBL IC50 values (0.2–1.2 nM) come from source assays whose formats were not re-audited here.
6. Raw Vina scores favour large lipophilic molecules; ispinesib itself carries logP 5.59 and the smallest lead docks last.
7. Kinesin-family selectivity, cellular phenotype and clinical toxicity cannot be inferred from docking; ispinesib is investigational, not approved.
8. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, antimitotic activity, efficacy or safety.
9. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses mitotic kinesins; that gap is named, not filled.

## 6. Conclusion

At an audited Eg5 centre, one lead docked within noise ahead of ispinesib, the most similar lead could not be docked at all, and the wrong-target control never finished. Those missing rows are the yardstick every claim from this protocol must clear. Docking is triage, not proof; the Eg5 ATPase assay, with its controls, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to list every compound that could not be docked — multi-fragment structures, timeouts, terminated controls — in the results table itself with the reason, and to forbid specificity claims when the wrong-target control did not complete. **Reversal condition:** if independent audits show failure-row reporting is routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): cancer patients are harmed when silently missing controls and undockable leads make a docking table look more specific than the computation ever was. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for cancer policy, and no classical authority addressed mitotic kinesins). Honest failure reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Talapatra SK, Schuettelkopf AW, Kozielski F. The structure of the ternary Eg5-ADP-ispinesib complex. *Acta Crystallographica Section D*. 2012;68:1311-1319. doi:10.1107/S0907444912027965. PMID: 22993085. (Structure 4AP0, 2.59 Å.)
2. RCSB Protein Data Bank. 4AP0: The mitotic kinesin Eg5 in complex with Mg-ADP and ispinesib (2.59 Å). Accessed 28 December 2026.
3. UniProt P52732 (human KIF11); ChEMBL target CHEMBL4581 (single-protein component P52732) — verified live 28 December 2026.
4. PubChem compound records: ispinesib CID 6851740; metformin CID 4091. Accessed 28 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON and logs), including the centre audit on chain-A G7X with ADP exclusion in 4AP0, the undockable lead and the terminated paclitaxel control, are retained in the project workspace (`hidden_files/dock-HP-284-2026-12-28.json`, `health-papers-agent/extra-HP-284.json`, `health-papers-agent/bench_hp284.log`) and are available from the author on request. No new experimental data were generated.
