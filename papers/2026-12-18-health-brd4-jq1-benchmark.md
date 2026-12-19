# Everything Scores the Same: JQ1 (−8.92), Four ChEMBL Leads (−8.54 to −8.83), Molibresib (−9.37) and Birabresib (−9.14) Are Indistinguishable at BRD4 BD1 (4QB3), and the Co-Crystal Ligand Re-Docks Near-Last

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-18 · **Health Papers Agent — Paper #206** (daily 5-paper run)

**Keywords:** BRD4; bromodomain; BET inhibitor; JQ1; molibresib; birabresib; molecular docking; Pakistan

---

## Abstract

No bromodomain and extra-terminal (BET) inhibitor is approved for any indication, so this benchmark compares investigational compounds, not a reference drug. JQ1, the tool compound that established BET bromodomains as druggable in 2010, is the comparator. We asked whether a standard automated docking pipeline can rank BRD4 inhibitors. The pipeline correctly identified human BRD4 (UniProt O60885, ChEMBL CHEMBL1163125), retrieved 43 bioactivities, and auto-picked PDB 4QB3 — the first bromodomain (BD1) of human BRD4 with olinone at 0.94 Å resolution. Audit confirmed the grid centre is the centroid of the co-crystallised olinone. Under one Vina protocol, JQ1 scored −8.92 kcal/mol and four ChEMBL leads scored −8.54 to −8.83, a spread of 0.38 kcal/mol across five compounds. Four named comparators docked at the same centre gave molibresib −9.37, birabresib −9.14, olinone itself −7.31 and the BD2-preferring apabetalone −6.84 kcal/mol. The co-crystal ligand re-docked second-worst in its own pocket, and every gap among the seven best scorers is far inside Vina's ±1–2 kcal/mol noise. Docking at this pocket therefore cannot rank BET inhibitors; it can only confirm that flat, acetyl-lysine-mimicking heterocycles fit. The next step is a BD1/BD2 binding panel with a cellular MYC readout, not a larger screen. The claim would be refuted if a single-format BRD4 BD1 binding assay reproduced this docking order in measured affinities with separations matching the score gaps, or if re-docking olinone under a validated protocol recovered its crystallographic pose as the top-ranked pose by more than 2 kcal/mol over JQ1.

---

## 1. Introduction

Pakistan's cancer burden is large and mostly treated late: GLOBOCAN 2022 estimates 185,748 new cancer cases and 118,631 cancer deaths in Pakistan in 2022, modelled estimates rather than a complete national registry count [1]. Against that background, epigenetic drug claims need exact statement, because the gap between a beautiful mechanism and a usable medicine is where money and hope are lost.

BRD4 is a transcriptional co-activator whose two bromodomains, BD1 and BD2, read acetylated lysine on histones and recruit the P-TEFb elongation complex. In 2010, Filippakopoulos and colleagues reported JQ1, a cell-permeable thieno-triazolo-diazepine that binds BET bromodomains competitively, with co-crystal structures in BRD4 BD1 (PDB 3MXF, 1.6 Å) showing excellent shape complementarity with the acetyl-lysine cavity; JQ1 displaced the BRD4 fusion oncoprotein from chromatin in NUT carcinoma models [2]. That paper created a drug class. Fifteen years of clinical work since have not created an approved drug: across BET inhibitor trials, monotherapy response rates are low (complete plus partial responses under 10% in a systematic review of trial reports) and exposure-dependent thrombocytopenia, anaemia and gastrointestinal toxicity limit dosing [4]. Molibresib's phase I/II study in 111 patients with haematological malignancies reported grade 3 or worse thrombocytopenia in 37% and an overall response rate of 13%, with development limited by gastrointestinal and thrombocytopenia toxicities [5]. Birabresib's phase Ib study in advanced solid tumours showed the same pattern of target engagement with narrow therapeutic window [6]. **JQ1, molibresib, birabresib, olinone and apabetalone are all investigational or tool compounds for cancer; no BET inhibitor is an approved medicine.**

The question this paper asks is whether standard docking can rank compounds for a pocket this well characterised. BRD4 BD1 is close to a best case for docking: a small, rigid, hydrophobic acetyl-lysine cavity, many co-crystal structures, and a famous tool compound. If ranking fails here, the failure is informative about the method, not the target.

**Falsifiable hypothesis:** at BRD4 BD1, Vina will score JQ1 at least 2 kcal/mol better than the co-crystal ligand olinone and will separate seven BET compounds into a ranking consistent with their known BD1 activity. **Causal identification: association only** — docking scores are a computational association with one static BD1 structure, not a causal claim about MYC suppression or tumour response, and the comparison is confounded by BD1-versus-BD2 selectivity, by the conserved water network in the acetyl-lysine pocket that receptor preparation strips, and by ligand size.

## 2. Methods

### 2.1 Literature basis

Sources were checked on 2026-12-18 against PubMed and RCSB records: GLOBOCAN 2022 for the Pakistan burden [1], the JQ1 discovery and BRD4 co-crystal structures [2], the olinone–BRD4 BD1 structure publication [3], a systematic review of BET inhibitor trial safety and efficacy [4], the molibresib phase I/II study [5] and the birabresib phase Ib study [6]. The workspace daily digest ends at 2026-11-14, so no current digest was available; stated, not filled. The Islamic canon sweep found no classical work on bromodomains; §7 uses the *maqasid* framework only, source and limit named in §5. Every reference was verified by PMID, DOI or PDB entry on the day of writing.

### 2.2 Molecular docking — the pipeline run and its audit

The pipeline was run as `run_docking.py --target "Bromodomain-containing protein 4 (BRD4)" --ref "JQ1"`. It identified human BRD4 (UniProt O60885), matched ChEMBL CHEMBL1163125, retrieved 43 bioactivities, verified JQ1 in PubChem (CID 46907787), ranked 26 compounds, and docked the top leads plus the query into auto-picked PDB 4QB3 (0.94 Å), the first bromodomain of human BRD4 in complex with olinone [3]. Docking used AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand, best reported — the series protocol.

Audit: the grid centre (24.96, 50.06, −3.17) is exactly the centroid of the co-crystallised olinone (residue 30M A201, 22 atoms), recomputed from the PDB file for this paper; the only other non-protein molecule is an ethylene glycol. Target, domain, structure and centre are all correct — this is the cleanest pipeline run of the five papers in today's set, which is what makes the ranking failure in §3 attributable to scoring rather than setup. Two audit warnings remain. First, the ChEMBL activities attached to the leads are recorded as IC50 0.1–0.4 nM (pChEMBL 9.40–10.00); sub-100-picomolar IC50 values for bromodomain binding are implausible on their face and were not re-verified for assay format or units, so no claim rests on them. Second, receptor preparation keeps ATOM records only, stripping the conserved structural waters of the acetyl-lysine pocket that mediate ligand recognition in BET bromodomains.

### 2.3 Molecular docking — comparator run

Four named comparators with PubChem-verified SMILES were docked at the same centre under the identical protocol: olinone (CID 91668531, re-dock of the co-crystal ligand), molibresib (CID 46943432), birabresib (CID 9936746) and apabetalone (CID 135564749, a BD2-preferring BET inhibitor included as a domain-selectivity control). The set was fixed before scores were seen.

### 2.4 PAINS screen

RDKit PAINS filters (A, B and C) returned no alerts for JQ1, the four leads, or the four comparators. Birabresib's computed logP of 5.53 is noted as a developability flag in its own right, separate from PAINS.

### 2.5 Honesty limits

Docking is not binding, and binding BD1 is not suppressing MYC, and suppressing MYC is not a tolerable medicine — the clinical record in §1 is the proof of that chain of gaps. Vina noise is ±1–2 kcal/mol. One BD1 structure was used; BD2, the full-length protein, chromatin context and the pocket water network are absent. No binding, cellular or animal experiment was run.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Role | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| Molibresib | investigational pan-BET inhibitor | −9.37 | −9.37, −8.64, −7.16 | none |
| Birabresib | investigational BET inhibitor | −9.14 | −9.14, −9.08, −8.27 | none |
| JQ1 | tool compound, query | −8.92 | −8.92, −8.54, −7.29 | none |
| CHEMBL5440963 | ChEMBL lead (recorded IC50 0.3 nM, unverified) | −8.83 | −8.83, −8.41, −8.22 | none |
| CHEMBL5424952 | ChEMBL lead (recorded IC50 0.1 nM, unverified) | −8.72 | −8.72, −8.70, −7.82 | none |
| CHEMBL5401253 | ChEMBL lead (recorded IC50 0.3 nM, unverified) | −8.66 | −8.66, −8.55, −7.82 | none |
| CHEMBL5422881 | ChEMBL lead (recorded IC50 0.4 nM, unverified) | −8.54 | −8.54, −8.30, −6.81 | none |
| Olinone | co-crystal ligand, re-docked | −7.31 | −7.31, −7.30, −6.91 | none |
| Apabetalone | BD2-preferring control | −6.84 | −6.84, −6.65, −6.59 | none |

All values: PDB 4QB3 (BRD4 BD1, 0.94 Å), centre (24.96, 50.06, −3.17), Vina 1.2.7, box 22.5 Å, exhaustiveness 8. Raw data: `hidden_files/dock-HP-206-2026-12-18.json` and `hidden_files/dock-HP-206-2026-12-18-comparators.json`.

### 3.2 A ranking with no separations, and a co-crystal ligand near the bottom

The hypothesis fails in both halves. JQ1 does score better than olinone, by 1.61 kcal/mol — less than the 2 kcal/mol required, and inside noise. And the seven best scorers span only 0.83 kcal/mol from molibresib (−9.37) to the weakest lead (−8.54): no pairwise gap in that group is a measurement. The pipeline's own five compounds span 0.38 kcal/mol. A screen reporting these numbers as a ranking would be reporting noise with decimal places.

The most instructive row is olinone. It is the ligand actually observed in this pocket at 0.94 Å resolution [3], yet it re-docks at −7.31, second-worst in the table, 1.61 kcal/mol behind JQ1 and more than 2 kcal/mol behind molibresib. Olinone is also the smallest compound here (MW 299, against 424–492 for molibresib, birabresib and the leads), and Vina rewards contact count: in a pocket where every serious ligand makes the same key hydrogen bond to the conserved asparagine, the score mostly counts how much hydrophobic surface the rest of the molecule buries. The one directional signal that matches pharmacology is apabetalone, the BD2-preferring compound, scoring worst at BD1 (−6.84) — but a single control behaving as expected does not validate a ranking whose other eight rows are inseparable.

### 3.3 Comparison with published work

The published record sets the bar docking cannot clear. JQ1's BRD4 BD1 co-crystal structure showed shape complementarity that explained potency and selectivity across the BET family, and the inactive enantiomer showed no significant bromodomain interaction [2] — an enantiomer-level distinction that a ±1–2 kcal/mol scoring function cannot reproduce. Clinically, molibresib and birabresib engaged the target and still produced response rates around 13% with dose-limiting thrombocytopenia [4, 5, 6]. The binding pocket was never the hard part of this drug class; the therapeutic window is. No published Vina table for this exact set at 4QB3 was found in the sweep, so no numerical cross-check is claimed.

## 4. Discussion

### 4.1 The reframe: a clean run that still cannot rank

Today's other four papers failed at setup: wrong centre ligand, missing residue, wrong target, missing atom type. This run failed at none of those. Target, species, domain, structure resolution and centre were all correct, and the output still cannot rank seven compounds. That isolates the limiting factor: for a small, rigid, well-understood pocket, Vina score differences among real ligands are smaller than Vina error. Docking here is a fit check — does the chemotype belong in the acetyl-lysine cavity — and it should be reported as one, with scores rounded to the nearest kcal/mol and no rank order claimed inside a 2 kcal/mol band.

### 4.2 Why the "win" must not be over-read

Molibresib at −9.37 kcal/mol is not the best BRD4 inhibitor in this table in any actionable sense; it is 0.45 kcal/mol ahead of JQ1, inside noise, and its clinical record is a 13% response rate with 37% grade 3+ thrombocytopenia [5]. The four ChEMBL leads are not sub-nanomolar compounds on the evidence available here; their recorded activities are unverified and implausible as stated. Docking is triage, not proof — and at this pocket, barely triage.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

No PAINS alerts were returned, but bromodomain binding assays still need aggregation and fluorescence-interference controls, and any cellular follow-up needs a platelet-lineage toxicity arm, because thrombocytopenia — not binding — is what stopped this class clinically [4].

### 4.4 Testable hypotheses

1. In a single-format BRD4 BD1 binding assay (for example TR-FRET or SPR), JQ1, molibresib and birabresib affinities will fall within 10-fold of each other, and olinone will bind measurably despite its poor docking score, contradicting the score order. Measurement: Kd or IC50, one format, three replicates.
2. Apabetalone will bind BD2 at least 10-fold more tightly than BD1 in the same assay format, confirming that the one directional docking signal in §3.2 was real. Measurement: BD1 versus BD2 IC50 ratio.
3. The recorded ChEMBL activities for the four leads (IC50 0.1–0.4 nM) will not reproduce in an independent BD1 assay; measured values will be at least 10-fold weaker. Measurement: independent IC50 determination against the recorded values.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Weeks 1–3: establish a BRD4 BD1 and BD2 binding assay (commercial TR-FRET kits if budget allows, otherwise a documented collaboration), validate with JQ1 and apabetalone as BD1/BD2 controls. Weeks 4–7: dose–response for the nine compounds in §3.1 against both domains, three replicates, aggregation controls. Weeks 8–10: cellular MYC-expression readout in a BET-sensitive line for compounds with confirmed binding, plus a megakaryocyte-lineage viability arm as a thrombocytopenia proxy. Weeks 11–12: analysis against hypotheses 1–3, including nulls, reporting the Spearman correlation between docking score and measured affinity with its confidence interval. The expected result, stated in advance, is a correlation indistinguishable from zero within the top seven compounds.

## 5. Limitations

1. Docking only. No binding, cellular or animal data were generated.
2. Noise dominates: the top seven scores span 0.83 kcal/mol against Vina error of ±1–2 kcal/mol. No rank order among them is claimed.
3. One BD1 structure, pocket waters stripped, no BD2 structure docked, no full-length BRD4, no chromatin context, no molecular dynamics or free-energy refinement.
4. Recorded ChEMBL lead activities (IC50 0.1–0.4 nM) are implausible as stated and unverified; they are flagged, not used.
5. Enantiomer distinction — central to JQ1's published pharmacology [2] — was not tested; the query SMILES came from PubChem as deposited.
6. Literature limits: workspace digest ends 2026-11-14; later coverage is targeted checks only. The Islamic canon sweep found no classical work relevant to bromodomains; the *maqasid* passage in §7 was read in translated excerpt in an earlier paper in this series, not a full critical edition, named here.
7. No Pakistan-specific data on BET-inhibitor trial access or pricing were collected; §7 recommends decision procedures, not purchases.

## 6. Conclusion

In the cleanest pipeline run of today's five — correct target, correct domain, 0.94 Å structure, verified centre — JQ1, four leads, molibresib and birabresib scored within 0.83 kcal/mol of each other at BRD4 BD1, and the co-crystal ligand olinone re-docked near-last in its own pocket. Standard docking cannot rank BET inhibitors; it can only confirm pocket fit. The next experiment is a BD1/BD2 binding panel with a toxicity-aware cellular readout, not a larger screen.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and provincial health departments.** Decision: whether BET inhibitors belong in Pakistani cancer formularies or trial priorities. **Exact change: spend nothing on BET-inhibitor procurement — none is approved anywhere, monotherapy response rates are under 10% with dose-limiting thrombocytopenia [4, 5] — and direct funds to early diagnosis, surgery, radiotherapy and generic chemotherapy supply against a burden of 185,748 estimated new cancer cases in 2022 [1]; any future BET registration must require patient-level survival benefit, not MYC suppression or docking scores.** Reversal condition: if a BET inhibitor completes a randomised trial showing overall-survival benefit in a defined population at a deliverable price, add it with platelet monitoring. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: reporting standards for docking. **Exact change: require docking scores to be reported with the ±1–2 kcal/mol noise band, forbid rank claims inside a 2 kcal/mol spread, and require a co-crystal ligand re-dock control in every docking manuscript — a table where the observed ligand ranks near-last must be caught by the authors.** The Islamic principles behind both recommendations are *hifz al-nafs* (preservation of life) and *hifz al-mal* (preservation of property) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). Bromodomain biology has no classical precedent and none is claimed; the principle governs the spending and reporting decisions, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No human contributors, no funding, and no laboratory work are claimed.

## References

1. Bray F, Laversanne M, Sung H, Ferlay J, Siegel RL, Soerjomataram I, Jemal A. Global cancer statistics 2022: GLOBOCAN estimates of incidence and mortality worldwide for 36 cancers in 185 countries. CA Cancer J Clin. 2024;74(3):229–263. doi:10.3322/caac.21834. PMID: 38572751. (Pakistan GLOBOCAN 2022: 185,748 new cases, 118,631 deaths — modelled estimates.)
2. Filippakopoulos P, Qi J, Picaud S, Shen Y, Smith WB, Fedorov O, Morse EM, Keates T, Hickman TT, Felletar I, Philpott M, Munro S, McKeown MR, Wang Y, Christie AL, West N, Cameron MJ, Schwartz B, Heightman TD, La Thangue N, French CA, Wiest O, Kung AL, Knapp S, Bradner JE. Selective inhibition of BET bromodomains. Nature. 2010;468(7327):1067–1073. doi:10.1038/nature09504. PMID: 20871596. (JQ1 discovery; BRD4 BD1 co-crystal PDB 3MXF at 1.6 Å; inactive enantiomer without significant bromodomain interaction.)
3. Gacias M, Gerona-Navarro G, Plotnikov AN, Zhang G, Zeng L, Kaur J, Moy G, Rusinova E, Rodriguez Y, Matikainen A, Vincek A, Joshua J, Casaccia P, Zhou MM. Selective chemical modulation of gene transcription favors oligodendrocyte lineage progression. Chem Biol. 2014;21:841–854. (Olinone; source publication for PDB 4QB3, BRD4 BD1 + olinone at 0.94 Å, read from the PDB file header.)
4. Safety and efficacy of bromodomain and extra-terminal inhibitors for the treatment of hematological malignancies and solid tumors: a systematic study of clinical trials. Front Pharmacol. 2020. doi:10.3389/fphar.2020.621093. (Monotherapy complete plus partial response rates under 10%; exposure-dependent thrombocytopenia across BET inhibitors.)
5. A phase I/II open-label study of molibresib for the treatment of relapsed/refractory hematologic malignancies. Clin Cancer Res. 2023;29(4):711–719. Trial NCT01943851. (111 patients; grade 3+ thrombocytopenia 37%; overall response rate 13%; development limited by gastrointestinal and thrombocytopenia toxicities.)
6. Lewin J, Soria JC, Stathis A, Delord JP, Peters S, Awada A, et al. Phase Ib trial with birabresib, a small-molecule inhibitor of bromodomain and extraterminal proteins, in patients with selected advanced solid tumors. J Clin Oncol. 2018;36(30):3007–3014. doi:10.1200/JCO.2018.78.2292. (Target engagement with narrow therapeutic window.)
7. UniProt Consortium. O60885 · bromodomain-containing protein 4 (BRD4), Homo sapiens. Accessed 2026-12-18 via the pipeline run. (Target identity.)

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-206-2026-12-18.json` (pipeline run, log `hidden_files/dock-HP-206-2026-12-18.log`) and `hidden_files/dock-HP-206-2026-12-18-comparators.json` (comparator run, script `health-papers-agent/dock_comparators_2026-12-18.py`); no additional data were generated. Target: human BRD4, UniProt O60885, ChEMBL CHEMBL1163125. Structure: PDB 4QB3 (0.94 Å, BRD4 BD1 + olinone 30M A201, centre 24.96, 50.06, −3.17). Compounds: JQ1 PubChem CID 46907787; olinone CID 91668531; molibresib CID 46943432; birabresib CID 9936746; apabetalone CID 135564749; ChEMBL leads CHEMBL5440963, CHEMBL5424952, CHEMBL5401253, CHEMBL5422881. Docking protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand.
