# A Micromolar Antipsychotic Outscores a Nanomolar Clinical Inhibitor: Pimozide (−11.75) Matches KSQ-4279 (−11.69) at the Human USP1–UAF1 Cryptic Site (9DI1), While ML323 Scores −10.53

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-20 · **Health Papers Agent — Paper #262** (daily 5-paper run)

**Keywords:** USP1; UAF1; KSQ-4279; RO7623066; ML323; pimozide; BRCA1; deubiquitinase; molecular docking; Pakistan

---

## Abstract

No USP1 inhibitor is approved for any indication. KSQ-4279 (RO7623066), the query compound here, is an investigational allosteric inhibitor of the USP1–UAF1 deubiquitinase complex whose phase 1 trial in advanced solid tumours is recorded as completed, and pimozide is an approved antipsychotic that inhibits USP1/UAF1 only weakly in vitro (IC50 2 µM). We asked whether standard docking at the experimentally determined USP1 cryptic site can rank USP1 inhibitors by potency. The automated pipeline correctly identified human USP1 (UniProt O94782) and the correct ChEMBL target (CHEMBL1795087, component O94782), but auto-picked PDB 6DO5 — the KLHDC2 ubiquitin ligase bound to a USP1 C-end degron peptide — found no ligand site, and docked nothing; its ranked leads were also similarity-sorted KSQ-4279 analogues carrying repeated patent-bin IC50 values of 55 nM. A corrected run docked eight compounds at the KSQ-4279 site of the cryo-EM USP1–UAF1–ubiquitin complex 9DI1 (2.70 Å) under one protocol (Vina 1.2.7, box 22.5 Å, exhaustiveness 8). KSQ-4279 re-docked at −11.69 kcal/mol, but pimozide scored −11.75 despite roughly 180-fold weaker recorded potency than KSQ-4279's ChEMBL IC50 of 11 nM; ML323 scored −10.53, and the identical compound entered again under its ChEMBL ID scored −11.05, a 0.52 kcal/mol replicate spread. One ChEMBL active, CHEMBL5558715 (recorded IC50 4.1 nM), scored best at −12.51, and the quinone tool SJB3-019A scored worst (−9.19) with a PAINS alert. With Vina noise of ±1–2 kcal/mol, docking confirms cryptic-pocket fit but cannot rank these inhibitors. The claim would be refuted if a single-format USP1/UAF1 enzyme assay showed pimozide inhibiting within 10-fold of KSQ-4279, or if repeated docking of identical compounds under this protocol routinely agreed within 0.1 kcal/mol.

---

## 1. Introduction

Ubiquitin-specific protease 1 (USP1) works with its cofactor UAF1 (WDR48); alone it has almost no activity, and with UAF1 it removes monoubiquitin from FANCD2 and PCNA in the Fanconi anaemia pathway and translesion synthesis [4, 14]. Blocking that switch leaves ubiquitinated PCNA/FANCD2 in place longer than the cell tolerates — the proposed therapeutic mechanism.

The cancer rationale is synthetic lethality. Lim and colleagues showed that USP1 is upregulated in BRCA1-deficient tumours, that loss of USP1 and BRCA1 together is synthetic lethal, and that persistent monoubiquitinated PCNA is the mechanism of cell death when USP1 is removed [5]. Cadzow and colleagues then showed that the USP1 inhibitor KSQ-4279 can overcome PARP-inhibitor resistance in homologous-recombination-deficient tumours in preclinical models [7]. A 2025 review summarises the field as early clinical development: potent, specific USP1 inhibitors are in phase 1 evaluation, with anaemia reported as the most common side effect for RO7623066 (KSQ-4279) in dose escalation [9]. The registry record for that study, NCT05240898, a phase 1 study of RO7623066 alone and in combination in advanced solid tumours, is listed as completed [13]. Completed phase 1 is not approval: **no USP1 inhibitor is approved for any indication**, and this paper treats every compound below as investigational or as a tool.

The inhibitor history matters because the compounds span three generations. Chen and colleagues found pimozide, an approved antipsychotic, as a noncompetitive USP1/UAF1 inhibitor with IC50 2 µM and Ki 0.5 µM in 2011 [1]. Mistry and colleagues reported SJB3-019A with a biochemical IC50 of 0.078 µM in leukaemic-cell work in 2013 [2]. Liang and colleagues reported ML323 as a selective USP1–UAF1 inhibitor in 2014 [3], and cryo-EM later showed ML323 binding a cryptic site that disrupts part of the hydrophobic core of USP1 [6]. Rennie and colleagues showed in 2024 that KSQ-4279 binds the same cryptic site as ML323 but perturbs the structure in subtly different ways [8]. TNG348 [10] and TNG-6132 [11] confirm this pocket, not the catalytic cysteine, is where modern USP1 chemistry binds.

No Pakistan-specific figure for BRCA1/2-mutant cancer burden or USP1 trial access was found in this sweep, so none is stated. The question here is methodological: if an automated pipeline's auto-picked structure or similarity ranking is wrong, its output still looks like a result.

**Falsifiable hypothesis:** at the human USP1–UAF1 cryptic site, Vina will score the nanomolar cryptic-site inhibitors KSQ-4279 and ML323 at least 2 kcal/mol better than the micromolar early tool pimozide, separating potency generations. **Causal identification: association only** — docking scores are a computational association with one static cryo-EM complex, not a causal claim about enzyme inhibition in cells, synthetic lethality, or patient benefit, and the comparison is confounded by ligand size and hydrophobicity, by the stripped zinc ion and buffer, and by recorded activities measured in different assay formats.

## 2. Methods

### 2.1 Literature basis

Sources were checked on 2026-12-20 against PubMed, RCSB, ChEMBL, PubChem and ClinicalTrials.gov records: the pimozide [1] and SJB3-019A [2] primary reports, the ML323 report [3], the USP1–UAF1 structural basis [4], the BRCA1 synthetic-lethality study [5], the ML323 cryptic-site cryo-EM study [6], the KSQ-4279 preclinical study [7] and its structural mechanism study [8], a 2025 clinical-translation review [9], TNG348 [10] and TNG-6132 [11] as same-pocket comparators in the literature, the 6DO5 primary citation [12], the KSQ-4279 phase 1 registry record [13], and the UniProt/ChEMBL target records [14]. The workspace daily digest ends at 2026-11-14, so no current digest was available; stated, not filled. The Islamic canon sweep found no classical work on deubiquitinases or ubiquitin signalling; §7 uses the *maqasid* framework only, source and limit named in §5. Every reference was verified by PMID, DOI, PDB entry or registry number on the day of writing.

### 2.2 Molecular docking — the pipeline run and its audit

The pipeline was run as `run_docking.py --target "Ubiquitin carboxyl-terminal hydrolase 1 (USP1)" --ref "KSQ-4279"`. It identified human USP1 (UniProt O94782, gene USP1, 785 residues), verified KSQ-4279 in PubChem (CID 150782011, C27H25F3N8O), retrieved 57 bioactivities, and ranked 26 compounds. Docking was then skipped: the auto-picked structure, PDB 6DO5, returned `no_ligand_site`.

Audit found the target right and the structure wrong. Right: live ChEMBL confirms CHEMBL1795087 is human USP1 with component accession O94782, so the ligand set is genuinely USP1 chemistry. Wrong: 6DO5 is "KLHDC2 ubiquitin ligase in complex with USP1 C-end degron" [12] — USP1 appears only as a short degron peptide, which is why it carries a USP1 cross-reference and why a resolution-sorted picker chose it. There is no USP1 pocket in 6DO5; refusing to dock was the only correct outcome. The lead list is also weak: similarity ranking returned KSQ-4279 near-analogues whose recorded activities repeat one value, IC50 55 nM, from a single patent-derived assay (CHEMBL5738663) — patent binning, not precise measurements. KSQ-4279 itself is CHEMBL5095186, recorded IC50 11 nM, used only as comparator for pimozide's published 2 µM [1], assay formats differing.

### 2.3 Molecular docking — corrected run

The corrected run (`dock_hp262_correction.py`) docked eight compounds at the KSQ-4279 cryptic site of PDB 9DI1, the cryo-EM structure of the human USP1–UAF1–ubiquitin complex inhibited by KSQ-4279 (2.70 Å) [15]. 9DI1 is distributed by RCSB as mmCIF only — the legacy PDB file returns 404, checked on 2026-12-20, because its ligand code A1IB8 has five characters — so the script converts the mmCIF `atom_site` records to a PDB file, renaming the ligand KSQ, and then uses the series centre picker (`dock._ligand_center`), which selected the KSQ group (auth chain B, residue 802, 39 heavy atoms, matching C27H25F3N8O) over an 8-atom buffer group and a single zinc ion. The centre is (114.63, 141.02, 76.43). Receptor preparation keeps all ATOM chains — UAF1/WDR48 (chain A), USP1 (chain B) and ubiquitin (chain C) — and strips the zinc ion and buffer, as in the series protocol. Docking used AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand, best reported.

The set was fixed before scores were seen: KSQ-4279 (CID 150782011), also the co-crystallised ligand, so its row is the re-dock control; four CHEMBL1795087 actives chosen for scaffold diversity — CHEMBL5558715 (recorded IC50 4.1 nM), CHEMBL3182437 (76 nM), CHEMBL5898942 (pipeline rank 1, 55 nM patent bin) and CHEMBL6031698 (125 nM patent bin); and three literature comparators with PubChem-verified SMILES — ML323 (CID 60167849) [3, 6], SJB3-019A (CID 78358325) [2] and pimozide (CID 16362) [1]. One selection error is reported, not hidden: CHEMBL3182437 and ML323 have identical InChIKey (VUIRVWPJNKZOSS-UHFFFAOYSA-N, RDKit-verified), so the table contains an inadvertent internal replicate.

### 2.4 PAINS screen

RDKit PAINS filters (A, B and C) returned no alerts for KSQ-4279, the four ChEMBL actives, ML323 or pimozide. SJB3-019A returned one alert, quinone_A(370), consistent with its naphthoquinone-like structure and with published promiscuity concerns for this chemotype; it is reported, not hidden. Developability flags: KSQ-4279 carries two Lipinski violations on the computed descriptors in the raw data (molecular weight 534.55, logP 5.68), so even the clinical compound is not a clean rule-of-five molecule.

### 2.5 Honesty limits

Docking is not binding, binding the cryptic pocket is not inhibiting USP1 in a cell, and inhibiting USP1 is not synthetic lethality in a patient — the phase 1 record [9, 13] is where that chain currently ends. Vina noise is ±1–2 kcal/mol. One cryo-EM complex was used, with ubiquitin bound, the zinc ion and buffer stripped, no waters, no molecular dynamics and no free-energy refinement. Recorded ChEMBL activities mix assay formats and patent bins and were not re-verified; they are flagged wherever used. No enzyme, cellular or animal experiment was run.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Role | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| CHEMBL5558715 | ChEMBL active, recorded IC50 4.1 nM (unverified) | −12.51 | −12.51, −12.44, −11.69 | none |
| Pimozide | early tool, IC50 2 µM [1]; approved antipsychotic, not a USP1 drug | −11.75 | −11.75, −11.42, −10.91 | none |
| CHEMBL5898942 | pipeline rank-1 lead, recorded 55 nM patent bin | −11.72 | −11.72, −11.19, −10.60 | none |
| KSQ-4279 (RO7623066) | query + co-crystal ligand re-dock; phase 1, not approved | −11.69 | −11.69, −10.87, −10.68 | none |
| CHEMBL3182437 | ChEMBL active, recorded IC50 76 nM; identical to ML323 | −11.05 | −11.05, −10.50, −10.47 | none |
| CHEMBL6031698 | ChEMBL active, recorded 125 nM patent bin | −10.62 | −10.62, −10.35, −10.33 | none |
| ML323 | literature tool inhibitor [3, 6], not approved | −10.53 | −10.53, −10.51, −10.40 | none |
| SJB3-019A | literature tool, IC50 0.078 µM [2], not approved | −9.19 | −9.19, −9.12, −9.08 | quinone_A |

All values: PDB 9DI1 (human USP1–UAF1–ubiquitin + KSQ-4279, cryo-EM, 2.70 Å), centre (114.63, 141.02, 76.43) on the co-crystallised KSQ-4279 ligand, Vina 1.2.7, box 22.5 Å, exhaustiveness 8. Raw data: `hidden_files/dock-HP-262-2026-12-20-CORRECTED.json`. The pipeline run is preserved in `hidden_files/dock-HP-262-2026-12-20.json`: correct target, wrong structure (6DO5), docking skipped, no scores.

### 3.2 A failed hypothesis, a replicate spread, and a size effect

The hypothesis fails. KSQ-4279 does not outscore pimozide at all (−11.69 versus −11.75), and ML323 trails pimozide by 1.22 kcal/mol, so the required 2 kcal/mol separation of potency generations does not exist in these scores. The recorded potency gap being missed is large: pimozide's published IC50 is 2 µM [1], against 11 nM recorded for KSQ-4279 in ChEMBL and 76 nM recorded for ML323 under its ChEMBL ID — roughly 180-fold and 26-fold gaps that docking compresses into nothing, or reverses. The likely reason is visible in the table: pimozide is a large, flexible, hydrophobic molecule (C28H29F2N3O) docking into a hydrophobic tunnel-like pocket [8], and Vina rewards buried hydrophobic surface. Score here tracks fit and size, not the specific interactions that make KSQ-4279 a selective clinical compound [7, 8] or pimozide a promiscuous antipsychotic whose USP1 activity was a screening hit [1].

Two rows discipline the ranking. First, the replicate: ML323 as CHEMBL3182437 scored −11.05, as ML323 −10.53 — a 0.52 kcal/mol spread for the identical compound under the identical protocol, differing only in SMILES atom ordering. Any gap below ~0.5 kcal/mol, including pimozide versus KSQ-4279, is below the method's demonstrated replicate noise, before Vina's ±1–2 kcal/mol error. Second, CHEMBL5558715 scores best (−12.51) and has the most potent recorded IC50 (4.1 nM), so the top direction is not random, but its margin over pimozide (0.76) is inside noise and its activity is unverified. SJB3-019A, a genuine 78 nM inhibitor [2], scores worst (−9.19) with the only PAINS alert — a quinone whose inhibition may be redox chemistry at the catalytic cysteine, not cryptic-pocket binding. That is a loss for the benchmark design, reported as such.

### 3.3 Comparison with published work

No published Vina table for this set at 9DI1 was found, so no numerical cross-check is claimed. The structural literature supports the site: ML323 and KSQ-4279 share the cryptic pocket [6, 8]. KSQ-4279's value rests on synthetic-lethality and PARP-resistance models [5, 7] and phase 1 data [9, 13], none of which a pocket score can see. The audit also generalises: UniProt cross-references include degron-peptide complexes like 6DO5 [12], so "best-resolution structure for this accession" is not "structure of this protein's drug site".

## 4. Discussion

### 4.1 The reframe: two audits, one usable lesson each

As drug discovery this says little: nothing here is a lead. As methods it says two things. First, structure selection needs a site check, not only a resolution sort: 6DO5 would have produced confident scores against KLHDC2 if it had contained a drug-like ligand. Require a full target chain plus a contacting drug-like ligand, and fail loudly otherwise. Second, cross-chemotype potency ranking by score fails where it would be most used: a micromolar tool matched a nanomolar clinical compound. Within a congeneric series docking may triage; across USP1 generations it cannot.

### 4.2 Why the "win" must not be over-read

CHEMBL5558715 at −12.51 kcal/mol is not a better drug than KSQ-4279. It is 0.82 kcal/mol ahead of the co-crystal ligand, inside Vina noise and barely above the 0.52 kcal/mol replicate spread demonstrated in the same table, with an unverified recorded IC50 and no selectivity, cellular or safety data in this paper. Pimozide's score is not a repurposing signal either: its USP1 potency is micromolar [1], it is a dopamine-receptor antipsychotic with its own toxicity, and docking into a hydrophobic pocket is precisely the setting where such molecules over-score. Docking is triage, not proof.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

SJB3-019A's quinone alert changes how it must be tested, not whether: a USP1/UAF1 enzyme assay for this compound needs redox controls (for example reducing-agent dependence and a catalytic-cysteine counter-screen), aggregation controls, and a deubiquitinase selectivity panel, because quinones can inhibit cysteine proteases by oxidation rather than by pocket binding. The same panel should include pimozide, whose antipsychotic pharmacology makes any cellular readout ambiguous without a USP1-specific biomarker such as ubiquitinated PCNA or FANCD2 [4, 5].

### 4.4 Testable hypotheses

1. In a single-format USP1/UAF1 enzyme assay (ubiquitin-rhodamine or di-ubiquitin cleavage, one format, three replicates), KSQ-4279 and ML323 will inhibit at least 25-fold more potently than pimozide, confirming that the docking ranking — not the pharmacology — was wrong. Measurement: IC50 for all eight compounds in §3.1.
2. Repeated docking of identical compounds under this protocol with permuted SMILES atom ordering will spread best scores by at least 0.3 kcal/mol, confirming that sub-0.5 kcal/mol gaps in this series are uninterpretable. Measurement: ten permutations each for ML323, KSQ-4279 and pimozide.
3. SJB3-019A's USP1 inhibition will weaken substantially under reducing conditions or against a catalytic-cysteine mutant, while KSQ-4279's will not, separating redox inhibition from cryptic-pocket binding. Measurement: IC50 with and without reducing agent, plus mutant counter-screen.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Weeks 1–2: implement the structure site check and SMILES-permutation replicate test, using 6DO5 and ML323 as regression cases. Weeks 3–6: establish a USP1/UAF1 enzyme assay via collaboration or commercial recombinant complex if budget allows, validated with KSQ-4279, ML323 and pimozide. Weeks 7–10: dose–response for the eight compounds, three replicates, redox/aggregation controls, small deubiquitinase panel. Weeks 11–12: analysis against hypotheses 1–3 including nulls, with docking-versus-IC50 rank correlation. Expected: real potency separation docking missed, replicate spread ≥0.3 kcal/mol, SJB3-019A redox-sensitive. No clinical claim follows [9, 13].

## 5. Limitations

1. Docking only. No enzyme, cellular or animal data were generated.
2. Noise: the headline gap (pimozide −11.75 versus KSQ-4279 −11.69) is 0.06 kcal/mol, far inside Vina error (±1–2 kcal/mol) and below the 0.52 kcal/mol identical-compound replicate spread measured in the same run. No rank order among the top four compounds is claimed.
3. One cryo-EM complex (9DI1, 2.70 Å) with ubiquitin bound; zinc ion, buffer and waters stripped by preparation; mmCIF-to-PDB conversion preserves coordinates but the converted file is a derived artefact, named as such; no molecular dynamics or free-energy refinement. The ML323 complex 8A9K and the TNG-6132 crystal structure exist [6, 11] and were not docked.
4. Recorded ChEMBL activities mix formats and patent bins (55 nM and 125 nM repeated values); they are flagged, not used as precise potencies. The 11 nM KSQ-4279 and 76 nM ML323 values are ChEMBL records, not re-measured here, and pimozide's 2 µM comes from a different assay format [1].
5. The compound set contains an inadvertent duplicate (CHEMBL3182437 = ML323), so the "four diverse actives" are three diverse actives plus a replicate; reported openly and used as a noise measurement.
6. Literature limits: workspace digest ends 2026-11-14; later coverage is targeted checks only. No Pakistan-specific BRCA1/2 burden, USP1 trial-access or pricing data were found or collected. The Islamic canon sweep found no classical work relevant to deubiquitinases; the *maqasid* passage in §7 was read in translated excerpt in an earlier paper in this series, not a full critical edition, named here.

## 6. Conclusion

At the human USP1–UAF1 cryptic site (9DI1), KSQ-4279 re-docked at −11.69 kcal/mol and was matched by pimozide (−11.75), a micromolar antipsychotic tool, while ML323 scored −10.53 and its identical ChEMBL entry scored −11.05. The pipeline that prompted this benchmark had the right target and the wrong structure — 6DO5, a KLHDC2 ligase complex containing only a USP1 degron peptide — and docked nothing. The next step is a structure site check plus a single-format USP1/UAF1 enzyme panel including pimozide and the quinone SJB3-019A as controls, not a larger screen and not a clinical claim for any compound here.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP), hospital formulary committees, and clinicians asked about USP1 inhibitors.** Decision: whether any USP1 inhibitor belongs in Pakistani cancer formularies or off-label use. **Exact change: spend nothing on USP1-inhibitor procurement and do not repurpose pimozide as a USP1 drug — no USP1 inhibitor is approved anywhere, KSQ-4279/RO7623066 has only a completed phase 1 study behind it [13], pimozide inhibits USP1 only at micromolar concentrations [1] while carrying antipsychotic toxicity, and docking scores like the −11.75 reported here are not evidence of anticancer effect; direct funds to approved BRCA-associated cancer care, genetic testing pathways and trial referral instead, and require randomised patient-level benefit before any future USP1 registration.** Reversal condition: if a selective USP1 inhibitor meets a prespecified primary endpoint in an adequately powered randomised trial in BRCA1/2-mutant or homologous-recombination-deficient cancer at a deliverable price, reconsider with anaemia monitoring [9]. **Decision-maker: university pharmacy departments (including SMBBMU) and anyone running automated docking pipelines.** Decision: reporting and validation standards. **Exact change: require every docking manuscript to state the ChEMBL target ID with its UniProt accession, the PDB entry's actual contents (full target chain versus peptide or partner complex), the centre ligand's identity, and an identical-compound replicate spread — a table docked into the wrong protein, or ranked inside replicate noise, must be caught by the software and the checklist, not by a reader.** The Islamic principles behind both recommendations are *hifz al-nafs* (preservation of life) and *hifz al-mal* (preservation of property) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). USP1 biology has no classical precedent and none is claimed; the principle governs the spending and reporting decisions, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No human contributors, no funding, and no laboratory work are claimed.

## References

1. Chen J, et al. Selective and cell-active inhibitors of the USP1/UAF1 deubiquitinase complex reverse cisplatin resistance in non-small cell lung cancer cells. Chem Biol. 2011;18:1390–1400. doi:10.1016/j.chembiol.2011.08.014. PMID: 22118673.
2. Mistry H, Hsieh G, Buhrlage SJ, Huang M, Park E, Cuny GD, et al. Small-molecule inhibitors of USP1 target ID1 degradation in leukemic cells. Mol Cancer Ther. 2013;12:2651–2662. doi:10.1158/1535-7163.MCT-13-0103-T. PMID: 24130053.
3. Liang Q, et al. A selective USP1-UAF1 inhibitor links deubiquitination to DNA damage responses. Nat Chem Biol. 2014;10:298–304. doi:10.1038/nchembio.1455. PMID: 24531842.
4. Rennie ML, Arkinson C, Chaugule VK, Toth R, Walden H. Structural basis of FANCD2 deubiquitination by USP1-UAF1. Nat Struct Mol Biol. 2021;28:356–364. doi:10.1038/s41594-021-00576-8. PMID: 33795880.
5. Lim KS, et al. USP1 is required for replication fork protection in BRCA1-deficient tumors. Mol Cell. 2018;72:925–941.e4. doi:10.1016/j.molcel.2018.10.045. PMID: 30576655.
6. Rennie ML, Arkinson C, Chaugule VK, Walden H. Cryo-EM reveals a mechanism of USP1 inhibition through a cryptic binding site. Sci Adv. 2022;8:eabq6353. doi:10.1126/sciadv.abq6353. PMID: 36170365.
7. Cadzow L, Brenneman J, Tobin E, Sullivan P, Nayak S, Ali JA, et al. The USP1 inhibitor KSQ-4279 overcomes PARP inhibitor resistance in homologous recombination-deficient tumors. Cancer Res. 2024;84:3419–3434. doi:10.1158/0008-5472.CAN-24-0293. PMID: 39402989.
8. Rennie ML, et al. Structural and biochemical insights into the mechanism of action of the clinical USP1 inhibitor, KSQ-4279. J Med Chem. 2024;67:15557–15568. doi:10.1021/acs.jmedchem.4c01184. PMID: 39190802.
9. Torrado C, et al. USP1 inhibition: a journey from target discovery to clinical translation. Pharmacol Ther. 2025;271:108865. doi:10.1016/j.pharmthera.2025.108865. PMID: 40274197.
10. Simoneau A, et al. Characterization of TNG348: a selective, allosteric USP1 inhibitor that synergizes with PARP inhibitors in tumors with homologous recombination deficiency. Mol Cancer Ther. 2025;24:678–691. doi:10.1158/1535-7163.MCT-24-0515. PMID: 39886906.
11. Throner S, Feng T, Andersen JN, Bandi M, Engel JL, Gong S, et al. Discovery of TNG-6132, a potent, selective, and orally bioavailable USP1 inhibitor. Bioorg Med Chem Lett. 2025;124:130262. doi:10.1016/j.bmcl.2025.130262. PMID: 40315934.
12. Rusnac DV, Lin HC, Canzani D, Tien KX, Hinds TR, Tsue AF, et al. Recognition of the diglycine C-end degron by CRL2-KLHDC2 ubiquitin ligase. Mol Cell. 2018;72:813–822.e4. doi:10.1016/j.molcel.2018.10.021. PMID: 30526872.
13. A phase 1 study of RO7623066 alone and in combination in patients with advanced solid tumors. ClinicalTrials.gov NCT05240898. Status: completed, checked 2026-12-20.
14. UniProt Consortium. O94782 · Ubiquitin carboxyl-terminal hydrolase 1 (USP1), Homo sapiens; ChEMBL target CHEMBL1795087 (component accession O94782). Accessed 2026-12-20.
15. RCSB Protein Data Bank. 9DI1: Cryo-EM structure of the USP1-UAF1-ubiquitin complex inhibited by KSQ-4279. Resolution 2.70 Å. doi:10.2210/pdb9DI1/pdb. Accessed 2026-12-20.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-262-2026-12-20-CORRECTED.json` (corrected run, script `health-papers-agent/dock_hp262_correction.py`, log `hidden_files/dock-HP-262-2026-12-20-corrected.log`) and `hidden_files/dock-HP-262-2026-12-20.json` (pipeline run, log `hidden_files/dock-HP-262-2026-12-20.log`), preserved as audit evidence; no additional data were generated. Target: human USP1, UniProt O94782, ChEMBL CHEMBL1795087. Structure: PDB 9DI1 (cryo-EM, 2.70 Å, USP1–UAF1–ubiquitin + KSQ-4279 ligand A1IB8, centre 114.63, 141.02, 76.43; mmCIF converted to PDB by the correction script). Pipeline structure 6DO5 (KLHDC2 + USP1 degron peptide) docked nothing. Compounds: KSQ-4279 PubChem CID 150782011; ML323 CID 60167849; SJB3-019A CID 78358325; pimozide CID 16362; ChEMBL actives CHEMBL5558715, CHEMBL3182437 (= ML323), CHEMBL5898942, CHEMBL6031698. Docking protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand.
