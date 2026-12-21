# The Pipeline Docked Thrombin's Glycan: Vorapaxar (−11.52) Trails Four ChEMBL PAR1 Actives (−12.20 to −14.17) and Beats Atopaxar (−9.57) at Human PAR1 (3VW7), After Invalid Scores at 3LU9

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-20 · **Health Papers Agent — Paper #258** (daily 5-paper run)

**Keywords:** PAR1; F2R; vorapaxar; atopaxar; thrombin receptor; antiplatelet; molecular docking; bleeding; Pakistan

---

## Abstract

Vorapaxar is an approved protease-activated receptor 1 (PAR1) antagonist whose benefit is limited by bleeding, so any computational benchmark against it must first prove it is docking the right pocket. We asked whether a standard automated pipeline can do that. It correctly identified human PAR1 (UniProt P25116, gene F2R) and the correct ChEMBL target (CHEMBL3974, component P25116), then auto-picked PDB 3LU9 — human thrombin S195A bound to a short extracellular PAR1 fragment, with no transmembrane pocket — and centred the grid on a thrombin NAG glycan, producing plausible-looking scores of −7.23 to −7.98 kcal/mol that are invalid as PAR1 antagonist docking. A corrected run at PDB 3VW7, the 2.2 Å human PAR1–vorapaxar crystal structure, centred on the co-crystallised vorapaxar, re-docked vorapaxar at −11.52 kcal/mol, atopaxar (investigational, discontinued) at −9.57, and four diverse CHEMBL3974 actives at −12.20 to −14.17 kcal/mol, with no PAINS alerts. The approved drug therefore does not top its own pocket in Vina, and the very negative scores exceed any plausible affinity scale, consistent with a hydrophobic, membrane-free pocket and Vina noise of ±1–2 kcal/mol. Docking here can rank pocket fit only; it cannot rank bleeding risk, which is what limited vorapaxar clinically. The next step is a structure-identity audit plus platelet-function assays, not a larger screen. The claim would be refuted if a single-format human PAR1 binding or platelet-aggregation assay showed vorapaxar more potent than all four ChEMBL actives docked here, or atopaxar equipotent to vorapaxar, reversing the docking order.

---

## 1. Introduction

Cardiovascular disease is a large and growing burden in Pakistan. In Global Burden of Disease 2019 estimates, yearly cardiovascular deaths in Pakistan almost doubled from 172,526 in 1990 to 341,108 in 2019, the age-standardised mortality rate stayed roughly unchanged (329.39 to 357.88 per 100,000) while the global rate fell, and ischaemic heart disease was the primary contributor, followed by ischaemic stroke [1].

PAR1, encoded by F2R, is the principal thrombin receptor on human platelets. It is not activated by a free ligand in the usual GPCR sense: thrombin cleaves its amino-terminal exodomain between Arg41 and Ser42, unmasking a new amino terminus beginning SFLLRN that acts as a tethered peptide ligand, binding intramolecularly to the receptor body [2]. Activation is therefore proteolytic and effectively irreversible for that receptor molecule, which is why antagonist residence time and receptor turnover, not only equilibrium affinity, shape the pharmacology. Human platelets also express PAR4, a second thrombin receptor; BMS-986120 is a selective PAR4 antagonist, not a PAR1 drug, and must not be confused with the compounds here [9].

Vorapaxar (formerly SCH 530348; the synonym was verified in this run) is an oral PAR1 antagonist, first approved in the United States in 2014. The current label indication is reduction of thrombotic cardiovascular events in patients with a history of myocardial infarction or with peripheral arterial disease, with a boxed warning for bleeding risk and contraindications including history of stroke, transient ischaemic attack or intracranial haemorrhage and active pathological bleeding [6]. It is a reversible antagonist whose long half-life makes it effectively irreversible: the label gives an effective half-life of 3–4 days, an apparent terminal half-life of about 8 days, and about 50% inhibition of thrombin-receptor-agonist-peptide-induced platelet aggregation still expected 4 weeks after stopping daily dosing [6].

The trial record explains that narrow label. In TRA 2P-TIMI 50, 26,449 patients with prior myocardial infarction, ischaemic stroke or peripheral arterial disease were randomised to vorapaxar 2.5 mg daily or placebo; at 3 years the primary endpoint (cardiovascular death, myocardial infarction or stroke) occurred in 9.3% versus 10.5% (hazard ratio 0.87, 95% CI 0.80–0.94), but moderate or severe bleeding occurred in 4.2% versus 2.5% (hazard ratio 1.66, 95% CI 1.43–1.93) and intracranial haemorrhage in 1.0% versus 0.5%, and treatment in patients with prior stroke was stopped early on safety advice [4]. In TRACER, 12,944 patients with non-ST-elevation acute coronary syndromes received vorapaxar or placebo on standard therapy; the primary composite endpoint was not significantly reduced (18.5% versus 19.9% at 2 years, hazard ratio 0.92, 95% CI 0.85–1.01, p = 0.07), while moderate and severe bleeding rose (7.2% versus 5.2%, hazard ratio 1.35) and intracranial haemorrhage rose sharply (1.1% versus 0.2%, hazard ratio 3.39), and follow-up was terminated early after a safety review [5]. Atopaxar (E5555), the other clinical PAR1 antagonist, never reached approval: in the phase 2 LANCELOT-ACS trial (603 patients), CURE major or minor bleeding did not differ significantly (3.08% versus 2.17%), but major bleeding was numerically higher (1.8% versus 0%), with transient dose-dependent transaminase elevation and relative QTc prolongation at higher doses [7]; development was subsequently discontinued.

**Falsifiable hypothesis:** at the human PAR1 vorapaxar pocket, Vina will score the approved antagonist vorapaxar best in the set, ahead of atopaxar and of recorded ChEMBL actives, because the pocket was crystallised around it. **Causal identification: association only** — docking scores are a computational association with one static, antagonist-bound, membrane-free receptor construct, not a causal claim about platelet inhibition, ischaemic benefit or bleeding in patients, and they are confounded by ligand size, lipophilicity and the absence of the tethered ligand.

## 2. Methods

### 2.1 Literature basis

Sources were checked on 2026-12-20 against PubMed, PMC, RCSB, ChEMBL, PubChem and the DailyMed label: Pakistan cardiovascular burden [1], PAR1 tethered-ligand mechanism [2], the PAR1–vorapaxar structure [3], TRA 2P-TIMI 50 [4], TRACER [5], the vorapaxar label [6], LANCELOT-ACS [7], the thrombin–PAR1-fragment structure [8], PAR4/BMS-986120 identity [9], and UniProt P25116 [10]. The workspace daily digest ends at 2026-11-14, so no current digest was available; stated, not filled. The Islamic canon sweep found no classical work on protease-activated receptors or platelet signalling; §7 uses the *maqasid* framework only, source and limit named in §5. Every reference was verified by PMID, DOI, PDB entry or label on the day of writing.

### 2.2 Molecular docking — the pipeline run and its audit

The pipeline was run as `run_docking.py --target "Proteinase-activated receptor 1 (F2R)" --ref "vorapaxar"`. It identified human PAR1 (UniProt P25116, gene F2R, *Homo sapiens*, 425 aa), retrieved 52 bioactivities from ChEMBL target CHEMBL3974, verified vorapaxar in PubChem, ranked 26 leads, and docked five compounds into auto-picked PDB 3LU9 (1.8 Å) at centre (−12.13, −19.17, −9.98), AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand, best reported — the series protocol. Scores were CHEMBL442649 −7.98, CHEMBL493982 −7.57, QUERY −7.31, CHEMBL3985900 −7.25 and CHEMBL371069 −7.23 kcal/mol.

Audit found the target right and the structure wrong. Right: a live ChEMBL check confirms CHEMBL3974 is proteinase-activated receptor 1, *Homo sapiens*, single protein, component accession P25116 — the identified protein. Wrong: 3LU9 is not a PAR1 antagonist complex. It is human thrombin (prothrombin, P00734) carrying the S195A mutation, crystallised with a short uncleaved extracellular fragment of PAR1 (25-residue chain in the deposited entry; 30-residue fragment in the paper) bridging thrombin's active site and exosite I [8]. There is no seven-transmembrane bundle and no vorapaxar pocket in 3LU9. The grid centre is exactly the centroid of the NAG glycan on thrombin chain B residue 400 (14 atoms), recomputed from the PDB file for this paper; it was reached by the centre picker's fallback when no usable drug-like HETATM survived its glycan/cofactor/lipid exclusions. The pipeline therefore docked PAR1 antagonists at a thrombin glycan site and returned ordinary-looking scores. Two smaller faults compound it: the QUERY SMILES was connectivity-only, and lead CHEMBL493982 is vorapaxar itself (verified live), so query and rank-2 lead were the same drug twice (−7.31 and −7.57).

### 2.3 Molecular docking — corrected run

The corrected run (`dock_hp258_correction.py`) docked six compounds at PDB 3VW7 under the identical protocol, the set fixed before scores were seen: vorapaxar with full stereochemistry (PubChem CID 10077130) as query and co-crystal re-dock control; atopaxar (CID 10459564; ChEMBL CHEMBL2103856, max_phase 2) as the named investigational comparator; and four diverse actives from the correct ChEMBL target CHEMBL3974 (CHEMBL4111522, CHEMBL3091980, CHEMBL442649, CHEMBL371069; SMILES and recorded activities from the ChEMBL activity records). 3VW7 is the 2.2 Å crystal structure of human PAR1 (P25116 residues 86–395) bound to vorapaxar (ligand VPX) [3]. It is an engineered construct: T4 lysozyme inserted in intracellular loop 3, N-terminal exodomain removed, and ECL2 glycosylation-site mutations N250G and N259S. The centre (−6.33, −8.90, 58.98) is the VPX centroid (36 atoms), obtained with `dock._ligand_center` and verified by recomputation; the nine OLC lipid copies, waters and ions in the entry were excluded by the picker. Zhang and colleagues describe the vorapaxar pocket as superficial with little surface exposed to aqueous solvent, explaining near-irreversible binding against the tethered ligand [3] — a pocket shape Vina, without a membrane, will tend to over-reward for lipophilic ligands. Receptor preparation keeps ATOM records only, so lipids, waters and ions are stripped and no lipid bilayer is present.

### 2.4 PAINS screen

RDKit PAINS filters (A, B and C) returned no alerts for vorapaxar, atopaxar or the four ChEMBL actives. Developability flags are noted separately: computed logP is high across the set (vorapaxar 5.63, atopaxar 4.79, actives 4.99–6.78), and every compound except CHEMBL3091980 carries at least one Lipinski violation on molecular weight or logP. That lipophilicity is part of the result, not a footnote: it is what a superficial hydrophobic pocket scores.

### 2.5 Honesty limits

Docking is not binding, binding PAR1 is not inhibiting platelets in flowing blood, and inhibiting platelets is not net clinical benefit — TRA 2P-TIMI 50 and TRACER are the proof of that chain of gaps [4, 5]. Vina noise is ±1–2 kcal/mol. One inactive, antagonist-bound, engineered construct was used; the membrane, the tethered ligand, G proteins, receptor turnover and platelet PAR4 are absent. Recorded ChEMBL activities for the four actives (IC50/Ki 0.9–2.7 nM) were taken from the activity records and not re-verified for assay format; no claim rests on their exact values. No binding, platelet, cellular or animal experiment was run.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Role | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| CHEMBL442649 | CHEMBL3974 active (recorded Ki 1.8 nM, unverified) | −14.17 | −14.17, −13.85, −11.01 | none |
| CHEMBL371069 | CHEMBL3974 active (recorded Ki 2.7 nM, unverified) | −14.15 | −14.15, −13.18, −12.77 | none |
| CHEMBL4111522 | CHEMBL3974 active (recorded IC50 0.9 nM, unverified) | −13.42 | −13.42, −13.15, −10.27 | none |
| CHEMBL3091980 | CHEMBL3974 active (recorded IC50 1.3 nM, unverified) | −12.20 | −12.20, −11.10, −10.59 | none |
| Vorapaxar (SCH 530348) | approved PAR1 antagonist; co-crystal ligand re-docked | −11.52 | −11.52, −9.68, −1.59 | none |
| Atopaxar (E5555) | investigational PAR1 antagonist; phase 2, discontinued | −9.57 | −9.57, −8.84, −8.45 | none |

All values: PDB 3VW7 (human PAR1–vorapaxar, 2.2 Å), centre (−6.33, −8.90, 58.98) on co-crystallised vorapaxar (VPX A2001), Vina 1.2.7, box 22.5 Å, exhaustiveness 8. Raw data: `hidden_files/dock-HP-258-2026-12-20-CORRECTED.json`. The invalid pipeline run is preserved in `hidden_files/dock-HP-258-2026-12-20.json`: five compounds at −7.23 to −7.98 kcal/mol at the thrombin NAG site in 3LU9.

### 3.2 A failed hypothesis, an implausible scale, and a silent wrong structure

The hypothesis fails. Vorapaxar does not top its own pocket: all four ChEMBL actives outscore its re-dock, by 0.68 to 2.65 kcal/mol, and only the smallest gap is inside Vina noise. Atopaxar trails vorapaxar by 1.95 kcal/mol, directionally consistent with a reversible, shorter-lived antagonist, but again inside the noise band, so no rank claim is made from it. Two features warn against reading the table as affinity. First, the absolute scale: −14.17 kcal/mol would imply sub-picomolar affinity, which no recorded activity here supports (the actives' recorded values are 0.9–2.7 nM, and vorapaxar's recorded Ki in ChEMBL is 1.1 nM). Vina is over-scoring a superficial, hydrophobic, membrane-free pocket, exactly the pocket geometry Zhang and colleagues describe [3], and the most lipophilic compound (CHEMBL371069, computed logP 6.78) is effectively tied for first. Second, pose consistency: vorapaxar's third pose collapses to −1.59 kcal/mol, a reminder that best-of-three reporting hides sampling failure even for the co-crystal ligand.

The most important numbers here are again the invalid ones. At 3LU9, five PAR1 antagonists docked at a thrombin glycan scored −7.23 to −7.98 kcal/mol — a tighter, more believable-looking range than the corrected run produced. Nothing in the output flagged the error; only the structure-identity audit caught it. A pipeline that matches structures by accession alone will accept any entry containing a fragment of the target, including a complex where the target is a 25-residue peptide and the actual protein is thrombin. Score plausibility is not evidence of correctness; identity checks are.

### 3.3 Comparison with published work

No published Vina table for this exact set at 3VW7 was found, so no numerical cross-check is claimed. The published record supports tight, near-irreversible vorapaxar binding [3, 6] and reversible atopaxar antagonism [7], and adds what docking cannot: ischaemic benefit bought with bleeding [4], a missed primary endpoint in acute coronary syndromes [5], and a boxed bleeding warning [6]. No score in §3.1 speaks to any of that.

## 4. Discussion

### 4.1 The reframe: the audit is the result

Read as drug discovery, this benchmark says little: recorded nanomolar actives fit a hydrophobic pocket, inside an implausible score scale, for a mechanism whose clinical value is already narrowly bounded by bleeding. Read as methods, it says something usable. Protein identification and ChEMBL target were correct this time; structure selection silently substituted a thrombin complex containing a PAR1 fragment, and the centre picker fell back to a glycan. The fix is mechanical: require the picked structure to contain the target's transmembrane/ligand-binding domain (sequence coverage of the pocket residues, not any fragment), require the centre ligand to be a drug-like HETATM rather than a fallback glycan, and fail loudly otherwise. The duplicate query (connectivity-only vorapaxar plus CHEMBL493982 vorapaxar) needs the same treatment: deduplicate leads against the query by InChIKey before ranking.

### 4.2 Why the "win" must not be over-read

CHEMBL442649 at −14.17 kcal/mol is not a lead for anything. It is 0.02 kcal/mol ahead of CHEMBL371069, its recorded Ki is unverified here, its computed logP is 5.36, and a better PAR1 binder is not obviously a better drug: vorapaxar's problem was never insufficient platelet inhibition, it was bleeding, including intracranial haemorrhage, with an effect still at about 50% four weeks after stopping [4, 5, 6]. Docking is triage, not proof — and for PAR1, the triage question that matters is therapeutic window, which no score in this paper measures.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

No PAINS alerts were returned, but a PAR1 assay still needs aggregation and fluorescence-interference controls, and — specific to this target — agonist controls that distinguish tethered-ligand activation from peptide-agonist activation: thrombin, SFLLRN/TRAP and a PAR4 agonist in parallel, so PAR1 selectivity is shown rather than assumed, with BMS-986120-type PAR4 blockade as a comparator arm, not confused with a PAR1 compound [9]. Washout arms are mandatory: a vorapaxar-like compound that cannot be washed out is a bleeding liability, whatever its IC50.

### 4.4 Testable hypotheses

1. In a single-format human PAR1 binding assay, vorapaxar will measure more potent than at least two of the four ChEMBL actives, reversing the docking order and confirming score-scale inflation. Measurement: Ki or IC50, one format, three replicates, with PAR4 counter-screen.
2. The five pipeline compounds will show no meaningful binding attributable to the 3LU9 NAG site; their PAR1 activity, where present, will track the 3VW7 pocket, not the thrombin glycan scores (−7.23 to −7.98). Measurement: PAR1 IC50 versus both score sets, Spearman correlation with confidence interval.
3. Atopaxar will wash out of human platelet aggregation substantially faster than vorapaxar at equipotent concentrations, matching its reversible profile and vorapaxar's label pharmacodynamics [6, 7]. Measurement: TRAP-induced aggregation recovery after washout, time to 50% recovery.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Weeks 1–2: implement structure-coverage and centre-ligand assertions and re-run this case plus one prior wrong-structure case as regression tests. Weeks 3–6: establish a PAR1 platelet-aggregation assay through a documented collaboration (healthy-donor platelet-rich plasma, ethics approval first), validated with vorapaxar and atopaxar controls and thrombin/SFLLRN/PAR4-agonist arms. Weeks 7–10: dose–response and washout for the six compounds in §3.1, three replicates, aggregation/interference controls. Weeks 11–12: analysis against hypotheses 1–3 including nulls. No clinical claim follows; that question has been answered narrowly and at a bleeding cost [4, 5, 6].

## 5. Limitations

1. Docking only. No binding, platelet, cellular or animal data were generated.
2. Noise and scale: gaps to vorapaxar (0.68–2.65 kcal/mol) sit inside or near Vina error (±1–2 kcal/mol), and absolute scores (−9.57 to −14.17) exceed any plausible affinity scale for these compounds. No rank order among the four actives is claimed.
3. One structure, and it is an engineered inactive construct: T4-lysozyme ICL3 chimera, exodomain removed, N250G/N259S, no membrane, no tethered ligand, no G protein, lipids/waters/ions stripped; no molecular dynamics or free-energy refinement. Vorapaxar's third pose (−1.59) shows sampling failure under best-of-three reporting.
4. Recorded ChEMBL activities (0.9–2.7 nM) are unverified for assay format and flagged, not used. Lead selection is four diverse actives plus atopaxar, not a systematic screen; the most potent recorded CHEMBL3974 compounds are peptidomimetic and were not docked.
5. The pipeline faults (3LU9 fragment structure, NAG fallback centre, duplicate connectivity-only query) are reported from this run; root cause inside the structure-matching code was not diagnosed here, only its effect and the assertion fixes.
6. Literature limits: workspace digest ends 2026-11-14; later coverage is targeted checks only. Pakistan burden figures are modelled GBD 2019 estimates with uncertainty intervals, not counted events [1]. The Islamic canon sweep found no classical work relevant to protease-activated receptors; the *maqasid* passage in §7 was read in translated excerpt in an earlier paper in this series, not a full critical edition, named here.
7. No Pakistan-specific data on vorapaxar registration, pricing or formulary status were collected; §7 recommends decision procedures, not purchases.

## 6. Conclusion

At the human PAR1 vorapaxar pocket (3VW7), vorapaxar re-docked at −11.52 kcal/mol, trailing four ChEMBL actives (−12.20 to −14.17) and ahead of atopaxar (−9.57) — a ranking inside an implausible score scale and Vina noise, for a drug whose clinical limit is bleeding, not pocket fit. The run's real finding is methodological: the pipeline docked five antagonists at a thrombin glycan in 3LU9 and returned believable scores (−7.23 to −7.98) until a structure-identity audit caught that the entry contains thrombin plus a PAR1 fragment, not the receptor pocket. The next experiment is a structure-coverage assertion plus PAR1 platelet assays with washout arms, not a larger screen and not a clinical claim.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and provincial health departments.** Decision: whether PAR1 antagonists belong in Pakistani secondary-prevention formularies or procurement. **Exact change: do not procure vorapaxar for general secondary prevention on the basis of ischaemic-endpoint reduction alone — any registration or formulary decision must require the label restrictions to be enforceable in practice (no prior stroke/TIA/intracranial haemorrhage, boxed bleeding warning, effect persisting weeks after stopping [6]), because TRA 2P-TIMI 50 bought a 9.3% versus 10.5% primary-endpoint rate at 4.2% versus 2.5% moderate/severe bleeding and 1.0% versus 0.5% intracranial haemorrhage [4], TRACER missed its primary endpoint while increasing bleeding [5], and Pakistan already carries about 341,108 cardiovascular deaths a year (2019 estimate) [1]; direct funds first to uninterrupted generic antiplatelet, statin and antihypertensive supply with bleeding-management capacity.** Reversal condition: if a PAR1 antagonist shows net clinical benefit including bleeding endpoints in a population and care setting comparable to Pakistan's, at a deliverable price, reconsider with stroke-history screening. **Decision-maker: university pharmacy departments (including SMBBMU) and anyone running automated docking pipelines.** Decision: reporting and validation standards. **Exact change: require every docking manuscript to state the PDB entry's construct coverage of the target and the identity of the centre ligand, and require pipelines to assert pocket-domain coverage and a drug-like centre before docking — a table built on a fragment complex and a glycan must be caught by the software, not by a reader.** The Islamic principles behind both recommendations are *hifz al-nafs* (preservation of life) and *hifz al-mal* (preservation of property) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). PAR1 biology has no classical precedent and none is claimed; the principle governs the spending and reporting decisions, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No human contributors, no funding, and no laboratory work are claimed.

## References

1. Jabbar ABA, Mansoor T, Sheikh S, Jafar TH, Hanif S, Razo C, et al. Burden of cardiovascular disease in Pakistan — insight from global burden of disease study 2019. BMC Cardiovasc Disord. 2026;26(1):481. doi:10.1186/s12872-026-05733-9. PMID: 42021185.
2. Coughlin SR. How the protease thrombin talks to cells. Proc Natl Acad Sci USA. 1999;96(20):11023–11027. doi:10.1073/pnas.96.20.11023. PMID: 10500117.
3. Zhang C, Srinivasan Y, Arlow DH, Fung JJ, Palmer D, Zheng Y, et al. High-resolution crystal structure of human protease-activated receptor 1. Nature. 2012;492:387–392. doi:10.1038/nature11701. PMID: 23222541.
4. Morrow DA, Braunwald E, Bonaca MP, Ameriso SF, Dalby AJ, Fish MP, et al. Vorapaxar in the secondary prevention of atherothrombotic events. N Engl J Med. 2012;366(15):1404–1413. doi:10.1056/NEJMoa1200933. PMID: 22443427.
5. Tricoci P, Huang Z, Held C, Moliterno DJ, Armstrong PW, Van de Werf F, et al. Thrombin-receptor antagonist vorapaxar in acute coronary syndromes. N Engl J Med. 2012;366(1):20–33. doi:10.1056/NEJMoa1109719.
6. ZONTIVITY (vorapaxar) tablets, prescribing information. Initial U.S. approval 2014; revised 11/2019. DailyMed setid f001f406-8cf1-40a4-bbf5-1775fe020122.
7. O'Donoghue ML, Bhatt DL, Wiviott SD, Goodman SG, Fitzgerald DJ, Angiolillo DJ, et al. Safety and tolerability of atopaxar in the treatment of patients with acute coronary syndromes: the LANCELOT-ACS trial. Circulation. 2011;123(17):1843–1853. doi:10.1161/CIRCULATIONAHA.110.000786.
8. Gandhi PS, Chen Z, Di Cera E. Crystal structure of thrombin bound to the uncleaved extracellular fragment of PAR1. J Biol Chem. 2010;285(20):15393–15398. doi:10.1074/jbc.M110.115337. PMID: 20236938.
9. Han X. PAR4: PARticularly important 4 anti-platelet therapy. Arterioscler Thromb Vasc Biol. 2018;38(2):287–289. doi:10.1161/ATVBAHA.117.310550. PMID: 29367229.
10. UniProt Consortium. P25116 · Proteinase-activated receptor 1 (F2R), Homo sapiens. Accessed 2026-12-20 via the pipeline run and live check.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-258-2026-12-20-CORRECTED.json` (corrected run, script `health-papers-agent/dock_hp258_correction.py`, log `hidden_files/dock-HP-258-2026-12-20-corrected.log`) and `hidden_files/dock-HP-258-2026-12-20.json` (invalid pipeline run, log `hidden_files/dock-HP-258-2026-12-20.log`), preserved as audit evidence; no additional data were generated. Target: human PAR1, UniProt P25116, ChEMBL CHEMBL3974. Structures: PDB 3VW7 (2.2 Å, human PAR1–vorapaxar, centre −6.33, −8.90, 58.98) and PDB 3LU9 (1.8 Å, thrombin S195A + PAR1 fragment, invalid centre on NAG B400). Compounds: vorapaxar PubChem CID 10077130 (ChEMBL CHEMBL493982); atopaxar CID 10459564 (CHEMBL2103856); ChEMBL actives CHEMBL4111522, CHEMBL3091980, CHEMBL442649, CHEMBL371069. Docking protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand.
