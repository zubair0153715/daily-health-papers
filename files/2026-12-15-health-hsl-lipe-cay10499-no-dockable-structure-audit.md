# No Dockable Structure, No Selective Reference, and Human Genetics Pointing the Other Way: An Audit of Hormone-Sensitive Lipase (LIPE) Inhibition with CAY10499

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-15 · **Health Papers Agent — Paper HP-221** (daily 5-paper run)

**Keywords:** hormone-sensitive lipase; LIPE; CAY10499; lipolysis; type 2 diabetes; cryo-EM; 8ZVQ; molecular docking

---

## Abstract

Hormone-sensitive lipase (HSL, gene LIPE) hydrolyses diacylglycerol in adipocyte lipolysis, and blocking it is often proposed to cut free-fatty-acid release in type 2 diabetes — but no HSL inhibitor is approved anywhere, and the usual reference compound, CAY10499, is a non-selective, apparently irreversible lipase inhibitor (reported IC50 90 nM for human HSL, 14 nM for fatty acid amide hydrolase, 144 nM for monoacylglycerol lipase). We asked whether a standard docking benchmark against CAY10499 is even possible today. It is not, for four independent reasons. First, the LeadForge pipeline resolved human HSL (UniProt Q05469, ChEMBL target CHEMBL3590) but retrieved zero ChEMBL bioactivities, so there is no measured-potency comparator set. Second, the only human HSL experimental structure, the 3.4 Å cryo-EM homodimer 8ZVQ (2025), is apo: the deposited file contains no HETATM ligand at all, the inhibitor used during sample preparation was not observed in the map, and only 576 of 775 residues per chain are modelled, with most of the regulatory domain (residues 492–637) missing — so there is no ligand centroid to dock against. Third, in the deposited coordinates the catalytic triad (Ser424, Asp693, His723) is not in hydrogen-bonding geometry (Ser424 OG to His723 NE2 is 5.6 Å in chain A and 5.4 Å in chain B), so a pocket score would rank poses against an uncertain active site. Fourth, human genetics warns against the direction itself: a null LIPE mutation causes dyslipidaemia, hepatic steatosis, insulin resistance and diabetes, so chronic HSL blockade may reproduce harm rather than relieve it. Docking was therefore skipped, honestly, rather than faked. The claim would be refuted by a ligand-bound human HSL structure at better than 3 Å with a selective, reversible reference inhibitor and a measured-potency series — at which point the benchmark should be run.

---

## 1. Introduction

Pakistan carries one of the heaviest diabetes burdens in the world. The International Diabetes Federation Diabetes Atlas (11th edition, 2025) estimates 34.5 million adults aged 20–79 living with diabetes in Pakistan in 2024, an age-standardised prevalence of 31.4% — the highest reported globally — projected to reach 70.2 million by 2050 [1]. In a system carrying that load, cheap oral drugs matter, and every proposed metabolic target deserves a hard look before scarce research money follows it. This paper gives one such target that hard look, and the answer is mostly negative. That is the point: a negative audit that stops a weak programme early is worth more than a docking table that flatters it.

Lipolysis in the adipocyte runs in sequence. Adipose triglyceride lipase (ATGL) hydrolyses triacylglycerol to diacylglycerol (DAG); hormone-sensitive lipase (HSL, encoded by *LIPE*) hydrolyses DAG to monoacylglycerol; monoacylglycerol lipase (MGL) finishes the job to glycerol [2, 4]. HSL also hydrolyses cholesteryl and retinyl esters, is activated downstream of catecholamine–cAMP–protein kinase A signalling, and is suppressed by insulin [4, 5]. The therapeutic idea is simple: in insulin-resistant states, excessive lipolysis floods the liver and muscle with free fatty acids, so inhibiting HSL should cut that flux and improve insulin sensitivity [5]. The idea has been in the literature for decades. No HSL inhibitor has been approved or marketed anywhere; the compounds used in laboratories are research tools, not medicines [4, 5].

The most commonly used tool is CAY10499 (CAS 359714-55-9, PubChem CID 9924775, formula C18H17N3O5, MW 355.35), a carbamate-containing compound first characterised as a monoacylglycerol lipase inhibitor in 2008 [6]. Its product data report IC50 values of 90 nM against human recombinant HSL, 144 nM against MGL and 14 nM against fatty acid amide hydrolase (FAAH), plus 60–95% inhibition of ATGL, DAG lipase alpha, ABHD6 and carboxylesterase 1 at 5 µM [9]. A systematic specificity study using recombinant human lipases found that CAY10499 inhibited every human lipase tested [7]. Its inhibition of MGL was irreversible over the assay time course in the original characterisation [6]. In short, the standard "HSL reference inhibitor" is more potent against FAAH than against HSL, hits at least seven serine hydrolases, and appears to act irreversibly. A standard noncovalent docking score models none of that.

The question this paper asks is the one that should precede any "better than CAY10499" docking screen: does a dockable human HSL structure, a selective reference compound, and a measured-potency comparator set exist today — and does human genetics support inhibiting this enzyme at all?

**Falsifiable hypothesis:** a standardised Vina benchmark of CAY10499 against known HSL inhibitors can be run today at an experimental human HSL structure, with a ligand-defined pocket and measured potencies for ranking. **Causal identification: association only** — and in the event, not even that, because the audit below shows the inputs for a meaningful association do not exist. The hypothesis fails on every clause, which is the result.

## 2. Methods

### 2.1 Literature basis

Searched PubMed-indexed sources, the RCSB Protein Data Bank record as deposited, ChEMBL and PubChem on 15 December 2026 for: HSL/LIPE mechanism and regulation, CAY10499 identity, potency, selectivity and reversibility, the human HSL structure (8ZVQ) and its source publication, human LIPE loss-of-function genetics, and Pakistan diabetes burden. Every citation in the References section was verified against its publisher, PubMed or deposited-structure record. The Islamic literature sweep (see §7) checked the canon for the principle behind the policy recommendation; the primary text used there was read in a translated excerpt, not the full Arabic work, and that gap is stated plainly in §5.

### 2.2 Computation: pipeline run and structure audit

The standard LeadForge pipeline was run exactly as for previous papers in this series (`run_docking.py --target "Hormone-sensitive lipase (LIPE)" --ref "CAY10499"`, RDKit venv, cleaned NO_PROXY; raw output in `hidden_files/dock-HP-221-2026-12-15.json`). The pipeline resolved the target correctly — UniProt Q05469, gene LIPE, *Homo sapiens*, ChEMBL target CHEMBL3590 — and verified the query compound against PubChem live (CID 9924775, C18H17N3O5, matching the literature identity [6, 9]). It then retrieved **zero** ChEMBL bioactivities for CHEMBL3590, so the similarity screen was skipped and the only "lead" was CAY10499 itself. Docking returned `no_pdb_found`: the pipeline's structure picker accepts only X-ray structures better than 3.0 Å with a drug-like bound ligand whose centroid defines the docking centre, and no such structure exists for Q05469.

Because "no PDB found" from an automated picker is a claim that must be checked, not repeated, the one human HSL experimental structure was audited directly. PDB 8ZVQ [2] was downloaded through the pipeline's own RCSB route and parsed independently: organism, chains, modelled residues and gaps, HETATM contents, the pipeline's ligand-centre function applied to the file, catalytic-triad geometry, and residues within 6 Å of the catalytic serine. No docking was performed, for the reasons in §3; no centre was hand-rolled, and no substitute structure (bacterial homologue, AlphaFold model) was used, per the standing rule of this series.

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) was run on CAY10499 by the pipeline: **clean**, no alerts. Descriptors: MW 355.35, logP 2.89, HBD 1, HBA 6, TPSA 95.59 Å², 5 rotatable bonds, zero Lipinski violations. ToxGuard Tox21 kNN read-across (12 assays) gave a highest predicted probability of 0.14 (NR-AhR) at low read-across similarity (maximum similarity 0.351) — a read-across estimate, not a measurement, and silent on the serine-hydrolase promiscuity that is this compound's real liability [7, 9].

### 2.4 Honesty limits

**The central confounder, stated in bold: HSL inhibition is a direction human genetics warns against. Carriers of a null LIPE mutation — absent HSL protein in adipose tissue — had dyslipidaemia, hepatic steatosis, systemic insulin resistance and diabetes, with small adipocytes, impaired lipolysis and adipose inflammation [3]. A drug that chronically blocks HSL risks reproducing parts of that phenotype. Any docking "win" against CAY10499 would say nothing about this, and the burden of proof on safety sits with the inhibition hypothesis, not with its critics.** Second, CAY10499 is non-selective and apparently irreversible [6, 7, 9]; a noncovalent Vina score omits the covalent step and cannot rank selectivity across the seven-plus hydrolases it hits. Third, Vina's noise is ±1–2 kcal/mol even when a proper pocket exists; here no ligand-defined pocket exists at all. Fourth, no molecular dynamics, free-energy refinement or experimental data were generated. Fifth, species translation in this exact enzyme family is treacherous: the specificity study found marked human-versus-mouse differences in ATGL and HSL inhibitor sensitivity, with some HSL inhibitors potent on mouse enzyme and much weaker on human [7] — so rodent lipolysis data cannot rescue a human claim.

## 3. Results

### 3.1 The pipeline result: target resolved, comparators absent, docking skipped

| Step | Result |
|---|---|
| Target identification (UniProtKB + ChEMBL, live) | Q05469, LIPE, *Homo sapiens*; ChEMBL CHEMBL3590 |
| Known ligand retrieval (ChEMBL bioactivities) | **0 bioactivities** — no comparator set exists in ChEMBL |
| Query verification (PubChem, live) | CAY10499 = CID 9924775, C18H17N3O5, MW 355.35 |
| Similarity screen | Skipped (no known actives to screen against) |
| ADMET/PAINS panel | PAINS-clean; 0 Lipinski violations; logP 2.89 |
| Docking | **Skipped — `no_pdb_found`** (no X-ray <3.0 Å ligand-bound structure) |

Table 1. LeadForge pipeline output for HP-221, 15 December 2026 (raw JSON in Data availability). The single ranked "lead" was the query compound itself, which is a statement about database emptiness, not about drug quality.

Zero ChEMBL bioactivities for a target studied since the 1960s [4] is itself a finding: whatever HSL inhibitor potency data exist in patents and papers, they have not been curated into the database this pipeline — and much of the field's quick screening — relies on. A Spearman correlation between docking score and measured potency, reported in other papers in this series where data allowed, cannot be computed here because there is nothing to correlate.

### 3.2 Structure audit: 8ZVQ exists, and is not dockable

A human HSL experimental structure does now exist, and the pipeline's `no_pdb_found` must not be misread as "no structure". Peng and colleagues reported the cryo-EM structure of human HSL at 3.4 Å in 2025 (PDB 8ZVQ, EMDB-60512), solving the lipid-droplet association mechanism: an H-motif (residues 489–538) in the regulatory domain plus an N-terminal four-helix bundle mediate direct lipid-droplet binding, independent of PKA phosphorylation [2]. It is good structural biology. It is not a docking target, for reasons verified directly from the deposited file:

1. **Organism and construct.** *Homo sapiens*, gene LIPE, adipocyte isoform (UniProt Q05469-2, 775 residues), expressed in Expi293F cells; the deposited model is a homodimer, chains A and B [2].
2. **No ligand.** The file contains **zero HETATM records**. The authors incubated HSL with an inhibitor (HSL-IN-1) before grid preparation, but state plainly that it was not observed in the cryo-EM map [2]. The pipeline's ligand-centre function applied to 8ZVQ returns None, correctly. There is no co-crystallised ligand centroid, so any docking box would have to be placed by hand — exactly the centre-picking this series forbids without a verified ligand.
3. **A quarter of the protein is missing.** Each chain models 576 of 775 residues (Arg4–Pro752), with gaps at 199–213, 325–336 and 492–637 — the last being most of the regulatory domain, including the H-motif and the PKA phosphorylation sites (Ser552, Ser649, Ser650 in human numbering [2]). The domain that decides where HSL acts in the cell is absent from the model.
4. **Resolution.** 3.4 Å overall, cryo-EM. Side-chain placement at this resolution does not support ranking small molecules by fractions of a kcal/mol, even before Vina's own ±1–2 kcal/mol noise.
5. **Catalytic-triad geometry.** The triad is Ser424, Asp693, His723 [2]. In the deposited coordinates, Ser424 OG to His723 NE2 measures 5.6 Å (chain A) and 5.4 Å (chain B), and the closest Asp693 carboxylate oxygen to His723 ND1 measures about 6.2 Å (chain A) and 4.7 Å (chain B) — well outside hydrogen-bonding distance (roughly 2.6–3.2 Å) in both protomers. Whether this reflects an inactive conformation, model uncertainty at 3.4 Å, or both, a pocket built around this triad is not a validated active site — notable because kinetic work on recombinant human HSL found the catalytic serine highly reactive and readily accessible in solution [8], so the deposited geometry should not be read as the enzyme's working state. Residues within 6 Å of Ser424 OG in chain A (Trp242, Gly351–Gly353, Gln357, Asp423, Ser424, Ala425, Gly426, Tyr452, His723, Gly724) confirm the pocket's identity as the catalytic site; they do not make it dockable.

### 3.3 The reference compound audit: CAY10499 cannot anchor a benchmark

CAY10499's reported human IC50 values are 14 nM (FAAH), 90 nM (HSL) and 144 nM (MGL), with 60–95% inhibition of four further lipases at 5 µM [9]; in a head-to-head recombinant panel it inhibited all human lipases tested [7]; its MGL inhibition was irreversible over the assay course, with an unprecedented mechanism for that enzyme [6]. It is PAINS-clean and drug-like on paper (§2.3), which underlines the point: every cheap computational metric flatters a compound whose actual pharmacology — promiscuous, apparently covalent serine-hydrolase blockade — is the opposite of a benchmark reference. "Beats CAY10499 in docking" would be a claim about noncovalent fit to an apo pocket, measured against a compound whose potency comes from chemistry docking does not model, at an enzyme it does not even prefer.

### 3.4 Comparison with published docking

No published docking benchmark of CAY10499 against an experimental human HSL structure was identified in the sweep — unsurprising, since the first human structure appeared in 2025 [2] and is apo. Docking studies against bacterial HSL-family homologues or homology models exist in the wider literature; given the documented human-versus-mouse inhibitor-sensitivity differences in this family [7], bacterial-surrogate scores cannot be read as human HSL rankings, and none are relied on here.

## 4. Discussion

### 4.1 The reframe: the negative result is the result

Four independent failures — no curated potency data, no ligand-bound structure, an uncertain active-site geometry, and a non-selective irreversible reference — each alone would block a credible benchmark. Together they describe a target that is not ready for computational lead ranking, whatever its biological interest. And behind all four sits the genetics: complete human HSL loss causes insulin resistance and diabetes [3], the very conditions inhibition is meant to treat. The honest summary is not "HSL is undruggable" — partial, tissue-restricted or time-restricted modulation is a different claim from chronic systemic blockade — but "nobody should be docking against HSL today, and nobody should be proposing chronic HSL inhibition without answering Albert et al. first" [3].

### 4.2 Why a docking number here would have been worse than none

It would have been easy to place a box on Ser424, dock CAY10499, and report a number like −8 kcal/mol with a table of analogues. That number would have ranked poses in a 3.4 Å apo pocket missing its regulatory domain, against a reference whose potency is covalent and off-target, with no measured potencies to validate against, in service of a direction human genetics contradicts. Each layer of that stack is a known failure mode this series has flagged separately in other papers; here they coincide. Skipping the docking is not a missing result. It is the result, with the audit trail to prove the skip was forced rather than lazy.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

CAY10499 is PAINS-clean, so the artefact risk is not the usual redox/aggregation panel. It is serine-hydrolase promiscuity: any cellular lipolysis experiment using CAY10499 as an "HSL inhibitor" is simultaneously inhibiting FAAH, MGL, ATGL, ABHD6, DAGLα and CES1 to varying degrees [7, 9], and endocannabinoid readouts will move for reasons that have nothing to do with HSL. Validation design must therefore include a counter-screen panel across those enzymes, a structurally unrelated HSL inhibitor as a second chemotype, washout/reversibility testing given the apparent irreversibility [6], and genetic controls (LIPE knockdown/knockout) to show the phenotype tracks HSL and not the other six targets.

### 4.4 Testable hypotheses

1. **No selective, reversible HSL inhibitor with a curated potency series exists in public databases today.** Falsifier: a ChEMBL (or equivalent) query returning a CHEMBL3590 bioactivity series with a compound showing >100-fold selectivity for HSL over FAAH, MGL, ATGL and CES1 in one assay format; refuted the day such a series is deposited.
2. **8ZVQ's active site, as deposited, cannot support pose ranking.** Falsifier: a ligand-bound human HSL structure (cryo-EM or X-ray, better than 3 Å) in which the catalytic triad is in hydrogen-bonding geometry and a bound inhibitor's pose is resolved; refuted if re-docking known inhibitors into that structure reproduces their measured order.
3. **Chronic systemic HSL inhibition worsens, rather than improves, insulin sensitivity.** Falsifier: a controlled human or large-animal study of a selective HSL inhibitor showing improved insulin sensitivity without dyslipidaemia or hepatic steatosis over chronic dosing; the LIPE-null phenotype [3] predicts the opposite.
4. **CAY10499's cellular lipolysis effects are not HSL-specific.** Falsifier: CAY10499 dose–response in LIPE-knockout versus wild-type adipocytes; refuted if its anti-lipolytic effect disappears completely in the knockout at concentrations used in the literature.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–3): database and literature curation — assemble every published human HSL inhibitor potency value with assay format, species and selectivity data into an open table, filling the CHEMBL3590 void manually; this alone is a publishable resource. Stage 2 (weeks 3–6): recombinant human HSL activity assay (p-nitrophenyl butyrate or EnzChek substrate, as in Peng et al. [2], who report Km 186.1 µM and kcat 124.5 s⁻¹ for purified human HSL) with CAY10499 dose–response, pre-incubation time-dependence and washout to test irreversibility on HSL specifically. Stage 3 (weeks 6–9): counter-screens against FAAH, MGL and CES1 in the same format, following the Iglesias et al. panel design [7], to put selectivity ratios on one page. Stage 4 (weeks 9–12): adipocyte lipolysis assay with LIPE knockdown control (hypothesis 4) and write-up including all negative results. No animal work and no patient material are proposed.

## 5. Limitations

1. **No docking was performed.** This is an audit paper; it produces no affinity estimates and ranks no compounds.
2. **Single structure, apo, 3.4 Å.** The 8ZVQ audit reflects the deposited model; a future ligand-bound structure could change every structural conclusion here.
3. **Triad-geometry measurement is coordinate arithmetic, not dynamics.** Distances were measured on the deposited static model; they show the model is not in catalytic geometry, not that the enzyme cannot adopt it.
4. **CAY10499 potency values are partly product-sheet data** [9], cross-checked against peer-reviewed sources [6, 7] where possible; IC50 values from different assay formats are not strictly comparable, and the 14/90/144 nM ordering should be read as approximate.
5. **Irreversibility is demonstrated for MGL, inferred for HSL.** The original characterisation showed irreversible MGL inhibition [6]; HSL-specific washout data were not identified, which is why §4.5 proposes measuring it.
6. **ChEMBL emptiness is a database statement, not a literature statement.** Potency data may exist in patents and papers that ChEMBL has not curated; §4.5 Stage 1 exists precisely to check.
7. **Human genetics is one null-mutation kindred study** [3], in Old Order Amish participants; partial pharmacological inhibition is not identical to lifelong complete loss, and the paper says so rather than over-claiming.
8. **No Pakistan data.** No local data on HSL-inhibitor availability, LIPE variant frequency, or lipolysis-targeted therapy in Pakistan were identified.
9. **Islamic canon gap.** The maqasid principle in §7 rests on Al-Ghazali's *Al-Mustasfa* read in a translated excerpt of the maslaha passage, not the full Arabic text; Al-Shatibi's *Al-Muwafaqat* was not read in full, and the classical medical works (Ibn Sina's *al-Qanun fi al-Tibb*, Al-Razi's *Kitab al-Hawi*) contain no account of adipocyte lipases and were not mined for one — inventing a classical precedent for HSL would be dishonest. The sweep covered the available digitised canon relevant to the policy principle, not every manuscript ever written.

## 6. Conclusion

Hormone-sensitive lipase cannot be benchmarked by docking today: ChEMBL holds zero bioactivities for the human target, the only human structure (8ZVQ, 3.4 Å cryo-EM) is apo with its regulatory domain largely unmodelled and its catalytic triad outside hydrogen-bonding geometry, the standard reference CAY10499 is a non-selective, apparently irreversible inhibitor more potent against FAAH than HSL, and human LIPE loss causes the insulin resistance and diabetes that inhibition is meant to treat. The next step is curation and a bench selectivity panel, not a docking run. Any "better than CAY10499" claim from docking into 8ZVQ or a surrogate should be treated as noise until a ligand-bound human structure and a selective reference exist.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and the Ministry of National Health Services.** Decision: how to treat any future lipolysis-inhibitor proposal for diabetes or obesity in a country with 34.5 million adults living with diabetes [1]. **Exact change: require, before registration or compassionate import of any HSL or broader lipase inhibitor, a published human selectivity panel across the serine hydrolases the compound hits and chronic-dosing data on lipids, liver fat and insulin sensitivity — because the human LIPE-null phenotype is dyslipidaemia, hepatic steatosis, insulin resistance and diabetes [3], and a non-selective tool compound like CAY10499 [6, 7] shows how easily this class hides off-target pharmacology.** Reversal condition: if a selective HSL modulator arrives with regulatory approval elsewhere and chronic human data showing improved insulin sensitivity without the null-phenotype signature, register it with routine monitoring. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: what to do with this audit. **Exact change: run the curation and counter-screen programme in §4.5 before any HSL docking claim leaves the department, and teach the four-failure audit — empty database, apo structure, uncertain triad, promiscuous reference — as a standard pre-docking checklist in computational practicals, rather than importing a docking score as a conclusion.** The Islamic principle behind both recommendations is *hifz al-nafs* (preservation of life) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). A drug that blocks fat mobilisation while reproducing the metabolic harm of HSL loss fails the preservation-of-life test unless selectivity and monitoring contain that harm, and a policy that registers it without either fails the public-benefit test. Lipase biology has no classical precedent and none is claimed; the principle governs the decision, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. International Diabetes Federation. IDF Diabetes Atlas, 11th edition. Brussels: IDF; 2025. (Pakistan: 34.5 million adults aged 20–79 with diabetes in 2024; age-standardised prevalence 31.4%; projected 70.2 million by 2050.)
2. Peng H, Xu Q, Zhang T, Zhu J, Pan J, Guan X, Feng S, Wu J, Hu Q. Molecular determinants for the association of human hormone-sensitive lipase with lipid droplets. Nat Commun. 2025;16:3497. doi:10.1038/s41467-025-58887-z. PMID: 40221426. (Cryo-EM structure of human HSL at 3.4 Å, PDB 8ZVQ; inhibitor HSL-IN-1 not observed in map; regulatory domain largely unresolved.)
3. Albert JS, Yerges-Armstrong LM, Horenstein RB, Pollin TI, Sreenivasan UT, Chai S, Blaner WS, Snitker S, O'Connell JR, Gong DW, Breyer RJ 3rd, Ryan AS, McLenithan JC, Shuldiner AR, Sztalryd C, Damcott CM. Null mutation in hormone-sensitive lipase gene and risk of type 2 diabetes. N Engl J Med. 2014;370(24):2307–2315. doi:10.1056/NEJMoa1315496. PMID: 24848981.
4. Recazens E, Mouisel E, Langin D. Hormone-sensitive lipase: sixty years later. Prog Lipid Res. 2021;82:101084. doi:10.1016/j.plipres.2020.101084. PMID: 33387571.
5. Althaher AR. An overview of hormone-sensitive lipase (HSL). Sci World J. 2022;2022:1964684. doi:10.1155/2022/1964684. PMID: 36530555.
6. Muccioli GG, Labar G, Lambert DM. CAY10499, a novel monoglyceride lipase inhibitor evidenced by an expeditious MGL assay. ChemBioChem. 2008;9(16):2704–2710. doi:10.1002/cbic.200800428. PMID: 18855964. (Irreversible MGL inhibition over assay time course; FAAH inhibition IC50 76 nM in that assay format.)
7. Iglesias J, Lamontagne J, Erb H, Gezzar S, Zhao S, Joly E, Truong VL, Skorey K, Crane S, Madiraju SRM, Prentki M. Simplified assays of lipolysis enzymes for drug discovery and specificity assessment of known inhibitors. J Lipid Res. 2016;57(1):131–141. doi:10.1194/jlr.D058438. PMID: 26423520. (CAY10499 inhibited all human lipases tested; marked human–mouse inhibitor-sensitivity differences.)
8. Ben Ali Y, Chahinian H, Petry S, Muller G, Carrière F, Verger R, Abousalham A. Might the kinetic behavior of hormone-sensitive lipase reflect the absence of the lid domain? Biochemistry. 2004;43(29):9298–9306. PMID: 15260473. (Recombinant human HSL kinetics; catalytic serine highly reactive and accessible.)
9. Cayman Chemical. CAY10499 product information (Item No. 10007875; CAS 359714-55-9). Accessed 15 December 2026. (Non-selective lipase inhibitor: IC50 144 nM MAGL, 90 nM HSL, 14 nM FAAH, human recombinant; 60–95% inhibition of ATGL, DAGLα, ABHD6, CES1 at 5 µM. Product-sheet data, not peer-reviewed.)

## Data availability

All pipeline output reported here is in `hidden_files/dock-HP-221-2026-12-15.json` (run log: `hidden_files/dock-HP-221-2026-12-15.log`); no additional data were generated and no docking scores exist to report. Target: human hormone-sensitive lipase, UniProt Q05469, ChEMBL target CHEMBL3590 (0 bioactivities retrieved live). Compound: CAY10499, PubChem CID 9924775, C18H17N3O5, MW 355.35, PAINS-clean. Structure audited: PDB 8ZVQ (3.4 Å cryo-EM, human HSL homodimer, chains A/B, 576 of 775 residues modelled per chain, zero HETATM records, ligand-centre function returns None); catalytic triad Ser424/Asp693/His723 with Ser424 OG–His723 NE2 distances 5.6 Å (chain A) and 5.4 Å (chain B) measured from the deposited coordinates.
