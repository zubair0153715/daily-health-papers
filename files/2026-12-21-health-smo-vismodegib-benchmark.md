# Cyclopamine Scores Worst by 4.5 kcal/mol at Human Smoothened (4JKV): A Centre-Audited Vina Benchmark of Three Approved SMO Inhibitors That Rigid Docking Cannot Rank

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-21 · **Health Papers Agent — Paper #239** (daily 5-paper run)

**Keywords:** Smoothened; SMO; vismodegib; sonidegib; glasdegib; cyclopamine; Hedgehog; basal cell carcinoma; molecular docking; Pakistan

---

## Abstract

Smoothened (SMO), the Hedgehog-pathway G-protein-coupled receptor, is one of the few targets with three approved small-molecule inhibitors — vismodegib and sonidegib for advanced basal cell carcinoma and glasdegib, with low-dose cytarabine, for acute myeloid leukaemia — yet resistance and class toxicities (muscle spasms, dysgeusia, alopecia, embryo-foetal toxicity) limit their use. We asked whether a standard automated docking pipeline can benchmark SMO ligands against vismodegib. The pipeline was correct on identity: human SMO (UniProt Q99835), ChEMBL target CHEMBL5971 verified live as human protein smoothened, and PDB 4JKV, the human SMO seven-transmembrane domain (residues 190–555, 2.45 Å) with the antagonist LY2940680 bound, grid centre exactly on the chain-A ligand centroid. A benchmark at the identical centre and protocol docked vismodegib (−11.36 kcal/mol; duplicate record −11.65), sonidegib (−13.31), glasdegib (−11.54), three pipeline leads (−10.86 to −13.31) and cyclopamine (−6.80), the steroidal alkaloid antagonist that founded the field. The three approved drugs spread over 1.95 kcal/mol — at the edge of Vina noise of ±1–2 kcal/mol — while cyclopamine, a genuine SMO antagonist, scored worst by more than 4.5 kcal/mol. Rigid docking at one antagonist-bound structure therefore cannot rank SMO chemotypes. The next step is a Hedgehog reporter assay with a resistance-mutant panel, not a larger screen. The claim would be refuted if a single-format SMO binding or reporter assay showed cyclopamine at least 100-fold weaker than vismodegib, or CHEMBL1824915 inhibiting Hedgehog signalling below 1 nmol/L, or sonidegib proving at least 30-fold more potent than vismodegib in the same assay.

---

## 1. Introduction

Cancer is a large and growing burden in Pakistan. The International Agency for Research on Cancer's GLOBOCAN 2024 fact sheet estimates 190,308 new cancer cases and 119,742 cancer deaths in Pakistan in 2024 [1]. These are modelled estimates, not a complete count from a unified national registry, and they are stated here as such. No Pakistan-specific data on SMO-inhibitor access, pricing or trial availability were found in this sweep; that gap is named, not filled.

Smoothened (SMO) is the Frizzled-class G-protein-coupled receptor that transduces Hedgehog signalling: in the absence of Hedgehog ligand, Patched (PTCH1/PTCH2) keeps SMO inactive; Hedgehog binding to Patched relieves that inhibition, SMO translocates to the primary cilium and is activated by cholesterol [2]. Hedgehog signalling is implicated in more than 90% of basal cell carcinomas, which is why SMO became a drug target. Unlike most targets in this series, SMO has approved drugs, and their record is the benchmark any computation must respect. **Vismodegib** was approved by the FDA on 30 January 2012 for locally advanced or metastatic basal cell carcinoma, on the single-arm ERIVANCE phase 2 trial: independently assessed response rates of 43% in locally advanced disease (21% complete responses) and 30% in metastatic disease, median duration of response 7.6 months at the primary analysis [3]. **Sonidegib** was approved for locally advanced basal cell carcinoma on the randomised, double-blind BOLT phase 2 trial (230 patients): objective response 36% at 200 mg and 34% at 800 mg in the primary efficacy population, with more toxicity at the higher dose [4]. **Glasdegib**, a third SMO inhibitor, was approved on 21 November 2018 in combination with low-dose cytarabine for newly diagnosed acute myeloid leukaemia in patients aged 75 or older or with comorbidities precluding intensive chemotherapy, on the randomised BRIGHT AML 1003 trial: median overall survival 8.3 versus 4.3 months, hazard ratio 0.46 [5]. All three carry the class burdens of Hedgehog inhibition — muscle spasms, dysgeusia, weight loss, alopecia and fatigue in a large minority of patients, and embryo-foetal toxicity — and SMO mutations conferring resistance to vismodegib are a recognised clinical problem. The live questions are resistance coverage and tolerability, not whether a molecule can fit the seven-transmembrane pocket.

Cyclopamine is the control that makes this benchmark honest. The steroidal alkaloid from *Veratrum* is a direct SMO antagonist — the compound through which the pathway's druggability was recognised — and a teratogen that is not, and never will be, a medicine. If a docking protocol is measuring SMO antagonism, cyclopamine should score respectably. If it scores last by a wide margin, the protocol is measuring something else: fit to one antagonist-shaped pocket, for one chemotype family.

**Falsifiable hypothesis:** at the human SMO seven-transmembrane pocket, Vina will score the three approved inhibitors within 1 kcal/mol of each other and cyclopamine, a genuine antagonist of a different chemotype, within 2 kcal/mol of vismodegib. **Causal identification: association only** — docking scores are a computational association with one static, fusion-protein SMO structure without a membrane, not a causal claim about Hedgehog inhibition in cells, antitumour efficacy or toxicity, and the comparison is confounded by ligand lipophilicity, by the stripped lipids and waters, and by the clinical record above.

## 2. Methods

### 2.1 Literature basis

Sources were checked on 2026-12-21 against PubMed, PMC, RCSB, ChEMBL, PubChem and FDA records: the GLOBOCAN 2024 Pakistan fact sheet [1], the SMO structural-regulation paper behind PDB 5L7I [2], the ERIVANCE trial [3], the BOLT trial [4], and the FDA glasdegib approval record [5]. The workspace daily digest ends at 2026-11-14, so no current digest was available; stated, not filled. The Islamic canon sweep found no classical work on Hedgehog signalling or GPCR pharmacology; §7 uses the *maqasid* framework only, source and limit named in §5. Every reference was verified by PMID, DOI, PDB entry or registry record on the day of writing.

### 2.2 Molecular docking — the pipeline run and its audit

The pipeline was run as `run_docking.py --target "Smoothened homolog (SMO)" --ref "vismodegib"`. It identified human SMO (UniProt Q99835, gene SMO, *Homo sapiens*, 787 residues), retrieved 47 bioactivities, ranked 26 compounds, and docked the top five into auto-picked PDB 4JKV. Docking used AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand, best reported — the series protocol. (The pipeline's step-7 label said "skipped" while the docking object was populated; a logging quirk only.)

Audit found the target chain correct. The queried ChEMBL target CHEMBL5971 was verified live on 2026-12-21 as protein smoothened, *Homo sapiens*, single component with accession Q99835 — matching the identified protein exactly. PDB 4JKV is genuinely human SMO: the seven-transmembrane domain, residues 190–555 (DBREF Q99835, SMO_HUMAN), as a BRIL/cytochrome b562 fusion, X-ray at 2.45 Å, in complex with the antagonist LY2940680 (ligand code 1KS, 37 atoms). The grid centre (−25.64, 23.42, 21.48) is exactly the chain-A 1KS centroid, recomputed from the PDB file for this paper; the chain-B copy sits at (−15.56, 6.00, −7.39). Caveats: 4JKV lacks the extracellular cysteine-rich domain where cholesterol and oxysterols act [2], carries a fusion partner and engineered mutations, and receptor preparation keeps ATOM records only, stripping the ligand, lipids (oleate/oleic acid), glycols and waters — there is no membrane in this calculation, for a receptor that lives in one. A vismodegib co-crystal structure does exist — 5L7I, human SMO in complex with vismodegib at 3.30 Å [2] — and was not used, so scores stay comparable with the pipeline run; the alternative is named, not silently substituted. A cyclopamine-bound SMO structure also exists in the literature record (4O9R, ΔCRD–SMO with cyclopamine); it was likewise not used, which is precisely the point tested in §3.2.

Ranking showed the familiar duplicate problem in mild form: vismodegib itself ranked 1st as the query and its duplicate ChEMBL record CHEMBL473417 (similarity 1.0) ranked 2nd, ahead of three diverse leads (similarity 0.19–0.35). The duplicate is retained in the table as a reproducibility control rather than hidden.

### 2.3 Molecular docking — benchmark run

The benchmark run (`dock_benchmark_2026-12-21.py`) docked nine rows at the identical 4JKV centre under the identical protocol, the set fixed before scores were seen: the pipeline top five (vismodegib query, CHEMBL473417 duplicate, CHEMBL1824915, CHEMBL3186656, CHEMBL2059866); vismodegib again as the named reference (PubChem CID 24776445); and three comparators with PubChem-verified SMILES — sonidegib (CID 24775005), glasdegib (CID 25166913) and cyclopamine (CID 442972).

### 2.4 PAINS screen

RDKit PAINS filters (A, B and C) returned no alerts for any compound. Lipinski violations: CHEMBL1824915 one (logP 6.93), sonidegib one (logP 5.82), cyclopamine one (logP 5.00, at the boundary); the rest none.

### 2.5 Honesty limits

Docking is not binding, binding SMO is not Hedgehog inhibition in a ciliated cell, and Hedgehog inhibition is already an approved but toxic and resistance-prone therapy [3, 4, 5]. Vina noise is ±1–2 kcal/mol. One fusion-protein, membrane-free, cysteine-rich-domain-free structure was used; cholesterol activation, Patched regulation, ciliary trafficking, resistance mutations and the lipid bilayer are absent. Recorded ChEMBL lead activities were not re-verified for assay format and no claim rests on them. No binding, reporter or animal experiment was run.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Role | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| CHEMBL1824915 | pipeline lead rank 3 (similarity 0.35, logP 6.93) | −13.31 | −13.31, −13.09, −12.79 | none |
| Sonidegib | approved SMO inhibitor, basal cell carcinoma [4] | −13.31 | −13.31, −11.65, −11.15 | none |
| CHEMBL2059866 | pipeline lead rank 5 (similarity 0.23) | −11.90 | −11.90, −10.85, −10.51 | none |
| CHEMBL473417 | vismodegib duplicate record (similarity 1.0) | −11.65 | −11.65, −11.04, −10.25 | none |
| Glasdegib | approved SMO inhibitor, AML with LDAC [5] | −11.54 | −11.54, −11.41, −11.31 | none |
| Vismodegib | approved SMO inhibitor, basal cell carcinoma [3]; query | −11.36 | −11.36, −11.20, −10.10 | none |
| CHEMBL3186656 | pipeline lead rank 4 (similarity 0.19) | −10.86 | −10.86, −10.71, −9.05 | none |
| Cyclopamine | steroidal SMO antagonist, teratogen, not approved | −6.80 | −6.80, −6.27, −4.77 | none |

All values: PDB 4JKV (human SMO 7TM residues 190–555 + LY2940680, 2.45 Å), centre (−25.64, 23.42, 21.48) on chain-A 1KS, Vina 1.2.7, box 22.5 Å, exhaustiveness 8. The vismodegib reference row docked a second time in the same run scored −11.42 (poses −11.42, −11.24, −10.09), so the same molecule spans −11.36 to −11.65 across its three rows — a 0.29 kcal/mol self-wobble that calibrates every other gap in the table. Raw data: `hidden_files/dock-HP-239-2026-12-21-CORRECTED.json`; pipeline run `hidden_files/dock-HP-239-2026-12-21.json` (lead −13.36, vismodegib −11.37 with a third pose at +5.54 kcal/mol, reported as returned).

### 3.2 A failed hypothesis, and what the table actually shows

Both halves of the hypothesis fail. The three approved inhibitors do not cluster within 1 kcal/mol: sonidegib (−13.31) sits 1.95 kcal/mol ahead of vismodegib (−11.36), with glasdegib (−11.54) between them but far closer to vismodegib. That spread is at the outer edge of Vina noise, and it does not track the clinical record — sonidegib is not a categorically more effective drug than vismodegib in basal cell carcinoma (BOLT response 36% at 200 mg [4] against ERIVANCE 43% in locally advanced disease [3], in different trial populations that cannot be compared head-to-head). The score is rewarding sonidegib's lipophilicity (logP 5.82, the second-highest in the table) in a dry, membrane-free pocket. The lead that ties sonidegib, CHEMBL1824915 at −13.31, has logP 6.93, the highest in the table: the two "winners" are the two greasiest molecules, which is a statement about the pocket preparation, not about SMO.

Cyclopamine is the decisive row. A genuine, direct SMO antagonist scores −6.80, worst in the table by 4.06 kcal/mol behind the next compound and 4.56 behind vismodegib — far outside noise, in the wrong direction. Rigid docking into a pocket moulded by LY2940680, a synthetic antagonist, cannot accommodate the steroidal chemotype that founded the field, even though a cyclopamine-bound SMO structure exists. A screen run this way would discard cyclopamine-like matter entirely and enrich for lipophilic benzamides. That is chemotype blindness, and it is exactly how a pipeline misses the next scaffold class while reporting excellent scores for the current one.

What did work: target, ChEMBL matching, structure and centre were all correct, and the duplicate-record wobble (0.29 kcal/mol) was small. The failure is not identity; it is that one rigid, dry, fusion-protein pocket is being asked to rank chemotypes and clinical drugs, two jobs it cannot do.

### 3.3 Comparison with published work

No published Vina table for this exact set at 4JKV was found in the sweep, so no numerical cross-check is claimed. The published structural record frames the result: vismodegib binds the seven-transmembrane pocket in 5L7I [2], LY2940680 binds the same pocket in 4JKV, and cyclopamine binds SMO in its own structure — three antagonist chemotypes, one pocket, different induced fits. What the clinical record adds, and docking cannot, is everything that decides SMO therapy: response rates of 30–43% [3, 4], a survival benefit in a different disease for glasdegib [5], class toxicities that stop treatment, and resistance mutations. None of those variables is in the score.

## 4. Discussion

### 4.1 The reframe: the founding antagonist is the control

Read as drug discovery, this benchmark says little: sonidegib and a lipophilic lead fit the LY2940680 pocket best, inside or near noise, for a target with three approved drugs. Read as methods, it says something usable. Every SMO benchmark should carry a chemotype control — cyclopamine, or another steroidal antagonist — and report it when it fails, because its failure diagnoses the protocol's blind spot before a screen is trusted. The same applies to any GPCR programme docking into one antagonist-bound structure: the pocket remembers the ligand it was crystallised with.

### 4.2 Why the "win" must not be over-read

CHEMBL1824915 at −13.31 kcal/mol is not a lead. It ties an approved drug, carries logP 6.93, has no verified activity in this sweep, and wins in a calculation with no membrane for the lipophilicity to partition into — the same property that would make it a formulation and toxicity problem in a patient. Docking is triage, not proof — and for SMO, the triage questions that matter (activity against resistance mutants, Hedgehog reporter inhibition in ciliated cells, tolerability against the class toxicities, embryo-foetal risk management) are ones this protocol cannot pose.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

No PAINS alerts were returned, but a Hedgehog reporter assay still needs cytotoxicity and luciferase-interference controls, and — decisively — a resistance-mutant panel, because a new SMO inhibitor that fails against vismodegib-resistant SMO adds nothing to a field with three approved drugs [3, 4, 5]. Cyclopamine's row is the warning in the other direction: a compound can be a real antagonist and a docking failure, so assay triage must not be gated on score alone for novel chemotypes.

### 4.4 Testable hypotheses

1. In a single-format Hedgehog reporter assay (for example GLI-luciferase in ciliated cells), cyclopamine will inhibit signalling within 100-fold of vismodegib, confirming that its −6.80 docking score was chemotype blindness, not weak antagonism. Measurement: IC50, one format, three replicates, cytotoxicity counter-screen.
2. CHEMBL1824915 will not reproduce as a sub-nanomolar Hedgehog inhibitor; its reporter IC50 will be at least 10-fold weaker than sonidegib's, and its apparent potency will fall with detergent/aggregation controls. Measurement: reporter IC50 with and without controls.
3. Sonidegib and vismodegib reporter IC50 values will sit within 30-fold of each other, confirming that the 1.95 kcal/mol docking gap overstates any real potency difference. Measurement: same assay, same format.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Weeks 1–2: add a mandatory chemotype-control slot to the pipeline; re-dock this set into 5L7I (vismodegib-bound) and the cyclopamine-bound structure as a cross-docking matrix, and publish the matrix including failures. Weeks 3–6: establish a GLI-reporter assay with vismodegib, sonidegib and cyclopamine controls. Weeks 7–10: dose–response for the eight compounds in §3.1, plus a vismodegib-resistant SMO mutant line if available through collaboration. Weeks 11–12: analysis against hypotheses 1–3 including nulls, with docking-versus-IC50 correlation per structure. Expected in advance: cyclopamine active in cells despite its score, no sub-nanomolar lead, approved drugs within an order of magnitude. No clinical claim follows; SMO therapy decisions belong to the trial record [3, 4, 5].

## 5. Limitations

1. Docking only. No binding, reporter or animal data were generated.
2. Noise and self-wobble: vismodegib spans −11.36 to −11.65 across duplicate rows (0.29 kcal/mol); the sonidegib–vismodegib gap (1.95) sits at the edge of Vina error (±1–2). Cyclopamine's deficit (4.56 behind vismodegib) is outside noise and is the paper's claim.
3. One structure: 4JKV is a BRIL-fusion, cysteine-rich-domain-free, membrane-free SMO construct at 2.45 Å with LY2940680 bound; cholesterol activation, Patched regulation and ciliary trafficking are absent. The vismodegib structure 5L7I [2] and a cyclopamine-bound structure exist and were not docked.
4. Recorded ChEMBL lead activities were not verified for assay format; they are flagged, not used. Lead selection (pipeline ranks 3–5, after query and duplicate) is a convenience sample, not a systematic screen.
5. Cross-trial response comparisons (ERIVANCE versus BOLT) are made only to show the docking order does not track any obvious clinical order; the trials enrolled different populations and no head-to-head claim is made.
6. Literature limits: workspace digest ends 2026-11-14; later coverage is targeted checks only. Pakistan cancer figures are GLOBOCAN modelled estimates [1], not registry counts. The Islamic canon sweep found no classical work relevant to SMO pharmacology; the *maqasid* passage in §7 was read in translated excerpt in an earlier paper in this series, not a full critical edition, named here.
7. No Pakistan-specific data on SMO-inhibitor pricing, formulary status or pregnancy-prevention programme capacity were collected; §7 recommends decision procedures, not purchases.

## 6. Conclusion

At the human SMO seven-transmembrane pocket (4JKV), sonidegib and an unverified lipophilic lead tied at −13.31 kcal/mol, glasdegib scored −11.54, vismodegib −11.36 (duplicate −11.65), and cyclopamine — the steroidal antagonist that founded the field — scored −6.80, worst by more than 4.5 kcal/mol. The pipeline's target chain was correct (Q99835, CHEMBL5971, 4JKV, centre on chain-A LY2940680); its rigid, dry, single-structure score cannot rank SMO chemotypes or the three approved drugs. The next experiment is a Hedgehog reporter assay with a chemotype control and a resistance-mutant panel, not a larger screen.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and provincial health departments.** Decision: formulary and risk-management conditions for SMO inhibitors. **Exact change: any registration or formulary listing of vismodegib, sonidegib or glasdegib must be tied to their trial-proven indications only — advanced basal cell carcinoma for vismodegib/sonidegib [3, 4], glasdegib only with low-dose cytarabine in older or comorbid AML [5] — with a documented pregnancy-prevention programme for embryo-foetal toxicity and counselling on muscle spasms, dysgeusia and alopecia, against an estimated 190,308 new cancer cases and 119,742 deaths in Pakistan in 2024 [1]; no new SMO compound should be procured or trialled locally on docking scores without reporter-assay and resistance-mutant data.** Reversal condition: if a next-generation SMO inhibitor shows randomised patient-level benefit after vismodegib resistance at a deliverable price, reconsider. **Decision-maker: university pharmacy departments (including SMBBMU) and anyone running automated docking pipelines.** Decision: reporting standards for GPCR docking. **Exact change: require every docking manuscript to state the ChEMBL target ID, UniProt accession, PDB entry and grid-centre ligand, to deduplicate records before ranking, and to include one chemotype control from a different scaffold family whose score is reported even when it fails.** The Islamic principles behind both recommendations are *hifz al-nafs* (preservation of life) and *hifz al-mal* (preservation of property) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). Hedgehog biology has no classical precedent and none is claimed; the principle governs the spending and reporting decisions, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No human contributors, no funding, and no laboratory work are claimed.

## References

1. International Agency for Research on Cancer. Pakistan — Global Cancer Observatory (GLOBOCAN 2024) fact sheet. gco.iarc.who.int/media/globocan/factsheets/populations/586-pakistan-fact-sheet.pdf.
2. Byrne EFB, Sircar R, Miller PS, Hedger G, Luchetti G, Nachtergaele S, Tully MD, Mydock-McGrane L, Covey DF, Rambo RP, Sansom MSP, Newstead S, Rohatgi R, Siebold C. Structural basis of Smoothened regulation by its extracellular domains. Nature. 2016;535:517–522. doi:10.1038/nature18934. PMID: 27437577.
3. Sekulic A, Migden MR, Oro AE, Dirix L, Lewis KD, Hainsworth JD, Solomon JA, Yoo S, Arron ST, Friedlander PA, Marmur E, Rudin CM, Chang ALS, Low JA, Mackey HM, Yauch RL, Graham RA, Reddy JC, Hauschild A. Efficacy and safety of vismodegib in advanced basal-cell carcinoma. N Engl J Med. 2012;366(23):2171–2179. doi:10.1056/NEJMoa1113713. PMID: 22670903.
4. Migden MR, Guminski A, Gutzmer R, Dirix L, Lewis KD, Combemale P, et al. Treatment with two different doses of sonidegib in patients with locally advanced or metastatic basal cell carcinoma (BOLT): a multicentre, randomised, double-blind phase 2 trial. Lancet Oncol. 2015;16(6):716–728. doi:10.1016/S1470-2045(15)70100-2. PMID: 25981810.
5. US Food and Drug Administration. FDA approves glasdegib for AML in adults age 75 or older or who have comorbidities. Approval 21 November 2018, BRIGHT AML 1003 (NCT01546038): median overall survival 8.3 versus 4.3 months, HR 0.46. fda.gov/drugs/fda-approves-glasdegib-aml-adults-age-75-or-older-or-who-have-comorbidities.
6. UniProt Consortium. Q99835 · Protein smoothened, Homo sapiens. Accessed 2026-12-21 via the pipeline run.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-239-2026-12-21-CORRECTED.json` (benchmark run, script `health-papers-agent/dock_benchmark_2026-12-21.py`, log `hidden_files/dock-HP-239-2026-12-21-corrected.log`) and `hidden_files/dock-HP-239-2026-12-21.json` (pipeline run, log `hidden_files/dock-HP-239-2026-12-21.log`), preserved as audit evidence; no additional data were generated. Target: human SMO, UniProt Q99835, ChEMBL CHEMBL5971 (verified live 2026-12-21, component accession Q99835). Structure: PDB 4JKV (2.45 Å, human SMO 7TM residues 190–555, LY2940680 1KS chain A, centre −25.64, 23.42, 21.48). Compounds: vismodegib PubChem CID 24776445; sonidegib CID 24775005; glasdegib CID 25166913; cyclopamine CID 442972; ChEMBL leads CHEMBL473417 (vismodegib duplicate), CHEMBL1824915, CHEMBL3186656, CHEMBL2059866. Docking protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand.
