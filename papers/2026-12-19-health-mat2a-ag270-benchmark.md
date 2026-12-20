# Half a Pocket, Half the Score: AG-270 Re-Docks at −7.91 kcal/mol in a MAT2A Monomer and −13.83 in the Biological Dimer, and Four ChEMBL Leads Stay Within Noise of It at the Allosteric Site (7KCC)

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-19 · **Health Papers Agent — Paper #213** (daily 5-paper run)

**Keywords:** MAT2A; AG-270; MTAP deletion; synthetic lethality; allosteric inhibitor; molecular docking; SAM; Pakistan

---

## Abstract

No methionine adenosyltransferase 2A (MAT2A) inhibitor is approved for any indication, so this benchmark compares investigational compounds, not a reference drug. AG-270 (S095033), the first MAT2A inhibitor to enter clinical testing in MTAP-deleted cancers, is the comparator; its further development was paused after a phase 1 trial. We asked whether a standard automated docking pipeline handles MAT2A's allosteric pocket correctly. The pipeline correctly identified human MAT2A (UniProt P31153, ChEMBL CHEMBL3313835), retrieved 50 bioactivities, and auto-picked PDB 7RWG (0.97 Å, MAT2A with SAM and the allosteric inhibitor AGI-43192), with the grid centre correctly on the inhibitor, not on SAM. Audit found the real fault: the asymmetric unit is one protomer, but MAT2A is an obligate dimer and the allosteric pocket sits at the dimer interface, so the pipeline docked into a half-pocket and scored AG-270 at −7.91 kcal/mol. Re-docking in the biological dimer from PDB 7KCC (1.32 Å, MAT2A with SAM and AG-270 itself), centred on the co-crystallised AG-270, gave AG-270 −13.83, four ChEMBL leads −13.42 to −13.63, AGI-43192 −12.66, PF-9366 −11.15, IDE397 −10.34 and cycloleucine −5.61 kcal/mol. A missing protomer therefore moved the headline score by about 6 kcal/mol, three times Vina's ±1–2 kcal/mol noise, while the lead-versus-AG-270 gaps stayed inside that noise. Docking here can confirm allosteric-pocket fit only after a biological-assembly check; it cannot rank these compounds. The claim would be refuted if a single-format MAT2A enzyme assay reproduced this docking order in measured IC50 values with separations matching the score gaps, or if monomer and dimer docking of the same compounds under a validated protocol agreed within 2 kcal/mol.

---

## 1. Introduction

Pakistan's cancer burden is large and mostly treated late: GLOBOCAN 2022 estimates 185,748 new cancer cases and 118,631 cancer deaths in Pakistan in 2022, modelled estimates rather than a complete national registry count [1].
Methionine adenosyltransferase 2A (MAT2A) makes S-adenosylmethionine (SAM), the universal methyl donor, from methionine and ATP. Its interest in cancer comes from a deletion next door. The methylthioadenosine phosphorylase gene (*MTAP*) sits beside the *CDKN2A* tumour suppressor and is co-deleted with it in approximately 15% of all cancers [3, 5]. When MTAP is lost, its substrate methylthioadenosine (MTA) accumulates. MTA partly inhibits protein arginine methyltransferase 5 (PRMT5), which uses SAM and already has low affinity for it. The tumour cell is left dependent on residual PRMT5 activity and therefore on SAM supply. Marjon and colleagues showed this axis genetically in 2016: MAT2A and PRMT5 depletion selectively impaired MTAP-deleted cells [2]. Kalev and colleagues then showed it pharmacologically: potent MAT2A inhibitors reduced SAM, reduced PRMT5-dependent symmetric dimethylarginine marks, disturbed mRNA splicing, induced DNA damage and selectively blocked growth of MTAP-deleted cells and tumours [3]. That dependency exists only in the MTAP-deleted subset.

AG-270 is the compound that carried this idea into patients. Konteatis and colleagues reported its discovery in 2021: an orally bioavailable, allosteric, substrate-noncompetitive MAT2A inhibitor that blocks release of the SAM product, with a 1.32 Å co-crystal structure of MAT2A, SAM and AG-270 (PDB 7KCC) [4]. In the first-in-human phase 1 trial (NCT03435250), 40 patients with advanced MTAP-deleted malignancies were treated; plasma SAM fell by 54–70%, tumour symmetric dimethylarginine fell in paired biopsies, two partial responses were seen and five more patients had stable disease for at least 16 weeks, with reversible liver-function-test increases, thrombocytopenia, anaemia and fatigue as common toxicities [5]. The same report states that a strategic decision was made to pause further clinical development of AG-270/S095033 [5]. **AG-270 is investigational, not approved, and no MAT2A inhibitor is approved anywhere.** The class continues through other compounds, notably IDE397 in phase 1/2 testing in MTAP-deleted urothelial and lung cancer, with company-reported interim response data that are not yet a peer-reviewed efficacy record [8].

The allosteric pocket is where the method question lives. PF-9366, the first allosteric MAT2A inhibitor, binds a site overlapping the binding site of the MAT2A regulator MAT2B [6]. That site is at the dimer interface: MAT2A is an obligate dimer, and co-crystal structures show two symmetric inhibitor molecules per dimer. A docking pipeline that downloads a PDB file and prepares its asymmetric unit can therefore dock into half a pocket without any error message. This paper tests exactly that failure.

**Falsifiable hypothesis:** at the MAT2A allosteric site, Vina will score AG-270 at least 2 kcal/mol better than the weaker named comparators and will separate AG-270 from four ChEMBL leads, and the result will not depend on whether the receptor is one protomer or the biological dimer. **Causal identification: association only** — docking scores are a computational association with one static structure, not a causal claim about SAM depletion, PRMT5 suppression or tumour response, and the comparison is confounded by ligand size, by the second symmetric inhibitor copy the crystal contains, and by SAM being stripped from the receptor during preparation.

## 2. Methods

### 2.1 Literature basis

Sources were checked on 2026-12-19 against PubMed, RCSB and publisher records: GLOBOCAN 2022 for the Pakistan burden [1], the MTAP–MAT2A–PRMT5 synthetic-lethality screen [2], the pharmacological validation with AG-270 [3], the AG-270 discovery and 7KCC structure [4], the AG-270 phase 1 trial [5], PF-9366 and the allosteric site [6], the next-generation leads AGI-41998 and AGI-43192 with the 7RWG structure [7], and company-reported IDE397 interim data, labelled as such [8]. The workspace daily digest ends at 2026-11-14, so no current digest was available; stated, not filled. The Islamic canon sweep found no classical work on MAT2A or SAM metabolism; §7 uses the *maqasid* framework only, source and limit named in §5. Every reference was verified by PMID, DOI or PDB entry on the day of writing.

### 2.2 Molecular docking — the pipeline run and its audit

The pipeline was run as `run_docking.py --target "S-adenosylmethionine synthase isoform type-2 (MAT2A)" --ref "AG-270"`. It identified human MAT2A (UniProt P31153, 395 residues), matched ChEMBL CHEMBL3313835, retrieved 50 bioactivities, verified AG-270 in PubChem (CID 134307820), ranked 26 compounds, and docked the top leads plus the query into auto-picked PDB 7RWG (0.97 Å), human MAT2A in complex with SAM and the allosteric inhibitor AGI-43192 [7]. Docking used AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand, best reported — the series protocol.

Audit, in the order this series applies it. Target: correct — human MAT2A, P31153, in both UniProt and ChEMBL. Structure: correct protein — 7RWG is human MAT2A (DBREF to P31153) with SAM in the active site and AGI-43192 (residue 7UN) in the allosteric pocket. Centre: correct — the grid centre (−2.50, 5.60, −45.94) is exactly the centroid of the co-crystallised 7UN, recomputed from the PDB file for this paper; SAM (centroid −8.99, 13.16, −17.32 for heavy atoms) is excluded by the centre picker's cofactor list, and the two centroids are about 29 Å apart, so this is not a substrate-site docking dressed as an allosteric one. Ethylene glycol and glycerol cryoprotectants were not picked. **Assembly: wrong.** The 7RWG asymmetric unit contains one chain. The author-determined biological unit is dimeric, generated by the REMARK 350 BIOMT operators, and the allosteric pocket lies at the dimer interface with one inhibitor copy per protomer. Receptor preparation keeps ATOM records from the asymmetric unit only, so the pipeline receptor was a single protomer: half the pocket, open to solvent where the partner protomer should be. No warning is produced, because nothing in the file is malformed.

One further audit warning: the recorded ChEMBL activity for lead CHEMBL4573938 is IC50 0.398 nM (pChEMBL 9.40), with the same molecular formula and descriptors as AG-270 itself. Sub-nanomolar MAT2A IC50 values sit far below AG-270's reported nanomolar potency [3, 4] and were not re-verified for assay format or units, so no claim rests on the recorded lead activities (0.4–10 nM across the four leads).

### 2.3 Molecular docking — corrected dimer run

The corrected run used PDB 7KCC (1.32 Å), human MAT2A in complex with SAM and AG-270 itself [4], so AG-270 is a true re-dock control in its own structure. The receptor was the biological dimer generated by applying the REMARK 350 BIOMT operators (identity for chain A; (−x, −y, z) for chain B) to the chain-A ATOM records. The centre (−3.45, 5.61, −45.73) is the centroid of the co-crystallised AG-270 (residue WBG, chain A), from the same centre-picker logic with SAM excluded. Nine compounds were docked at that centre under the identical protocol: AG-270, the four pipeline leads, and four named comparators fixed before scores were seen — AGI-43192 (CID 139551841, the 7RWG co-crystal ligand [7]), PF-9366 (CID 12612431, first allosteric inhibitor [6]), IDE397 (CID 153608878, clinical-stage inhibitor [8]) and cycloleucine (CID 2901, a weak methionine-analogue MAT inhibitor of the active-site class, included as a weak/site control). SMILES and CIDs were verified live from PubChem on 2026-12-19. One ligand was docked into the chain-A half of the pocket with the partner protomer present; the second symmetric copy site was left empty, as in a single-ligand docking calculation.

### 2.4 PAINS screen

RDKit PAINS filters (A, B and C) returned no alerts for AG-270, the four leads, or the four comparators. Developability flags are separate: AG-270 and all four leads have computed logP 5.79–6.46, above the Lipinski limit of 5, consistent with a greasy dimer-interface pocket selecting greasy ligands.

### 2.5 Honesty limits

Docking is not binding, binding MAT2A is not depleting SAM in a tumour, and depleting SAM is not a tolerable medicine — the paused AG-270 programme is the proof of that chain of gaps [5]. Vina noise is ±1–2 kcal/mol. One structure was used in each run; SAM was stripped from the receptor in both, although the real allosteric mechanism acts on the SAM-bound enzyme [4]; MAT2B, the natural regulator of this pocket, is absent; no molecular dynamics or free-energy refinement was run. No enzyme, cellular or animal experiment was run.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Role | Dimer 7KCC (kcal/mol) | Poses (kcal/mol) | Monomer 7RWG (kcal/mol) | PAINS |
|---|---|---|---|---|---|
| AG-270 | investigational, query, co-crystal ligand WBG | −13.83 | −13.83, −13.81, −13.12 | −7.91 | none |
| CHEMBL4568226 | ChEMBL lead (recorded IC50 7.0 nM, unverified) | −13.63 | −13.63, −12.80, −11.13 | −7.65 | none |
| CHEMBL4558617 | ChEMBL lead (recorded IC50 5.0 nM, unverified) | −13.56 | −13.56, −12.40, −11.35 | −7.21 | none |
| CHEMBL4573938 | ChEMBL lead (recorded IC50 0.398 nM, unverified) | −13.43 | −13.43, −12.91, −11.35 | −7.43 | none |
| CHEMBL4585665 | ChEMBL lead (recorded IC50 10.0 nM, unverified) | −13.42 | −13.42, −12.22, −10.63 | −7.22 | none |
| AGI-43192 | preclinical lead, 7RWG co-crystal ligand | −12.66 | −12.66, −11.32, −10.66 | not docked | none |
| PF-9366 | first allosteric inhibitor, tool compound | −11.15 | −11.15, −11.04, −10.03 | not docked | none |
| IDE397 | clinical-stage MAT2A inhibitor | −10.34 | −10.34, −10.13, −9.59 | not docked | none |
| Cycloleucine | weak active-site-class control | −5.61 | −5.61, −5.21, −5.18 | not docked | none |

Dimer values: PDB 7KCC (1.32 Å) biological dimer, centre (−3.45, 5.61, −45.73). Monomer values: pipeline run, PDB 7RWG (0.97 Å) single protomer, centre (−2.50, 5.60, −45.94). Both: Vina 1.2.7, box 22.5 Å, exhaustiveness 8. Raw data: `hidden_files/dock-HP-213-2026-12-19.json` and `hidden_files/dock-HP-213-2026-12-19-CORRECTED.json`.

### 3.2 The missing protomer is worth about 6 kcal/mol

The hypothesis fails in its third clause, and that failure is the result. AG-270 scores −7.91 kcal/mol in the monomer half-pocket and −13.83 in the dimer: a 5.92 kcal/mol shift from receptor assembly alone, roughly three times the ±1–2 kcal/mol noise band usually quoted for Vina. The four leads shift by the same amount (−7.21 to −7.65 monomer; −13.42 to −13.63 dimer). Nothing about the ligands changed. The partner protomer supplies the other wall of the pocket, and Vina rewards every buried hydrophobic contact against it. A score of −13.8 kcal/mol, read naively as an affinity, would imply sub-picomolar binding for a compound whose measured potency is nanomolar [3, 4]; read correctly, it is a contact count against a greasy interface, inflated further because one docked ligand can lean into space the second symmetric copy occupies in the crystal. **Absolute Vina scores at this pocket are meaningless across receptor preparations; only same-receptor comparisons carry any information, and even those are bounded by noise.**

Within the dimer run, the ordering is directionally sane and quantitatively empty. AG-270 is top, but by 0.20–0.41 kcal/mol over the four leads — inside noise, so no lead is beaten and none wins. AGI-43192 (−12.66) sits 1.17 kcal/mol behind AG-270, also inside noise. PF-9366 (−11.15) and IDE397 (−10.34) score worse, which matches PF-9366 being the weaker early tool compound [6] but contradicts any simple reading for IDE397, the compound with the strongest current clinical signal [8]; both are also the smallest allosteric ligands in the table (MW 351 and 341, against 479–490 for AG-270 and the leads), and Vina rewards size. Cycloleucine, the weak active-site-class control, scores worst by a wide margin (−5.61), the one separation in the table that exceeds noise — a small polar amino-acid analogue does not belong in a hydrophobic allosteric pocket, and the calculation knows it. Wins and losses, stated plainly: the re-dock control ranks first, the weak control ranks last, and everything between is one inseparable band plus a size gradient.

### 3.3 Comparison with published work

The published record is stronger than this calculation at every step: genetic and pharmacological synthetic lethality [2, 3], a crystallographic AG-270 binding mode [4], and measured human pharmacology with a paused programme [5]. This table adds one thing only: a quantified setup failure any automated pipeline can produce silently at dimer-interface sites. No published Vina table for this exact set at 7KCC was found, so no numerical cross-check is claimed.

## 4. Discussion

### 4.1 The reframe: audit the assembly, not just the centre

This series has caught wrong centres, domains and targets. MAT2A adds a quieter fault: right target, right structure, right centre, wrong assembly. The PDB file is not wrong — the dimer is documented in REMARK 350 — the fault is treating the asymmetric unit as the receptor. For any oligomer-interface pocket the audit needs one more line: is the pocket complete as downloaded, or does a symmetry mate form part of it? A 6 kcal/mol shift can manufacture a lead series out of nothing, or bury a real one.

### 4.2 Why the "win" must not be over-read

AG-270 at −13.83 kcal/mol is not a better drug than IDE397 at −10.34 in any actionable sense; it is a bigger, greasier molecule (MW 490, logP 6.46, against MW 341, logP 3.04) in a pocket that rewards exactly that, and its clinical programme was paused while IDE397's continues [5, 8]. The four leads are not sub-nanomolar compounds on the evidence available here; their recorded activities are unverified and one is implausible as stated. Docking is triage, not proof — and at an interface pocket, triage only after the assembly check.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

No PAINS alerts were returned, but MAT2A enzyme assays still need aggregation controls for ligands with logP above 5, and any cellular follow-up must use MTAP-deleted and MTAP-proficient isogenic pairs, because selectivity for the deletion — not enzyme inhibition alone — is the entire therapeutic claim [2, 3]. A compound that depletes SAM equally in both genotypes has failed the mechanism even if its docking score is beautiful.

### 4.4 Testable hypotheses

1. In a single-format MAT2A enzyme assay, AG-270, AGI-43192 and the four leads will fall within 10-fold of each other, and IDE397 will not be the weakest allosteric inhibitor, contradicting the docking order. Measurement: IC50, one format, three replicates, aggregation controls.
2. Re-docking this compound set into the monomer and the dimer under a validated protocol will reproduce a systematic shift of at least 4 kcal/mol for the large allosteric ligands and a much smaller shift for cycloleucine. Measurement: paired monomer–dimer scores per compound.
3. The recorded ChEMBL activity for CHEMBL4573938 (IC50 0.398 nM) will not reproduce in an independent MAT2A assay; the measured value will be at least 10-fold weaker. Measurement: independent IC50 determination against the recorded value.
4. In MTAP-deleted versus MTAP-proficient isogenic cells, SAM depletion and growth inhibition by AG-270-class compounds will track genotype, not docking score. Measurement: cellular SAM and viability IC50 in the isogenic pair.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Weeks 1–3: establish or access a MAT2A enzyme assay (SAM-formation readout; documented collaboration if kit budget does not allow purchase), validate with AG-270 and cycloleucine controls. Weeks 4–7: dose–response for the nine compounds, three replicates, aggregation controls (hypotheses 1, 3). Weeks 8–10: cellular SAM in MTAP-deleted versus proficient cells (hypothesis 4); repeat monomer–dimer docking under one frozen protocol (hypothesis 2). Weeks 11–12: analysis including nulls, Spearman correlation of score versus IC50 with confidence interval; expected, stated in advance, indistinguishable from zero within the top six.

## 5. Limitations

1. Docking only. No enzyme, cellular or animal data were generated.
2. Assembly dominates: monomer versus dimer moved scores by about 6 kcal/mol. Absolute scores are not affinities and must not be compared across receptor preparations.
3. Noise dominates ranking: AG-270 and the four leads span 0.41 kcal/mol against Vina error of ±1–2 kcal/mol. No rank order among them is claimed.
4. SAM was stripped from the receptor in both runs although the allosteric mechanism acts on the SAM-bound enzyme; MAT2B is absent; the second symmetric inhibitor site was empty; no molecular dynamics or free-energy refinement.
5. Recorded ChEMBL lead activities (IC50 0.4–10 nM) are unverified, and the 0.398 nM value is implausible as stated; they are flagged, not used.
6. IDE397's clinical data cited here are company-reported interim results [8], not peer-reviewed; they are labelled as such wherever used.
7. Literature limits: workspace digest ends 2026-11-14; later coverage is targeted checks only. The Islamic canon sweep found no classical work relevant to MAT2A; the *maqasid* passage in §7 was read in translated excerpt in an earlier paper in this series, not a full critical edition of *Al-Mustasfa*, and the full text was not available to this run — named here.
8. No Pakistan-specific data on MTAP testing, MAT2A-inhibitor trial access or pricing were collected; §7 recommends decision procedures, not purchases.

## 6. Conclusion

In a pipeline run with the right target, the right structure and the right centre, AG-270 still scored −7.91 kcal/mol because the receptor was half a dimer; in the biological dimer it re-docked at −13.83, with four ChEMBL leads within 0.41 kcal/mol of it and the weak control cycloleucine last at −5.61. Standard docking cannot rank MAT2A allosteric inhibitors, and at interface pockets it cannot even be trusted for absolute scores until the biological assembly is audited. The next experiment is a single-format MAT2A enzyme assay with MTAP-isogenic cellular follow-up, not a larger screen.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and provincial health departments.** Decision: whether MAT2A inhibitors belong in Pakistani cancer formularies or trial priorities. **Exact change: spend nothing on MAT2A-inhibitor procurement — none is approved anywhere, AG-270's programme was paused after phase 1 with two partial responses in 40 patients [5], and any future use requires MTAP-deletion testing that must exist first — and direct funds to early diagnosis, surgery, radiotherapy, generic chemotherapy supply and basic molecular pathology against a burden of 185,748 estimated new cancer cases in 2022 [1]; any future MAT2A registration must require patient-level survival benefit in MTAP-deleted tumours, not SAM depletion or docking scores.** Reversal condition: if a MAT2A inhibitor completes a randomised trial showing overall-survival benefit in MTAP-deleted patients at a deliverable price with an available MTAP test, add it for that tested subset. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: reporting standards for docking. **Exact change: require every docking manuscript to state the biological assembly used, whether the pocket is complete in the asymmetric unit or formed by a symmetry mate, the centre ligand by residue name, and the ±1–2 kcal/mol noise band, and forbid rank claims inside a 2 kcal/mol spread — a half-pocket score must be caught by the authors, not the reviewers.** The Islamic principles behind both recommendations are *hifz al-nafs* (preservation of life) and *hifz al-mal* (preservation of property) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). MAT2A biology has no classical precedent and none is claimed; the principle governs the spending and reporting decisions, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No human contributors, no funding, and no laboratory work are claimed.

## References

1. Bray F, Laversanne M, Sung H, Ferlay J, Siegel RL, Soerjomataram I, Jemal A. Global cancer statistics 2022: GLOBOCAN estimates of incidence and mortality worldwide for 36 cancers in 185 countries. CA Cancer J Clin. 2024;74(3):229–263. doi:10.3322/caac.21834. PMID: 38572751. (Pakistan GLOBOCAN 2022: 185,748 new cases, 118,631 deaths — modelled estimates.)
2. Marjon K, Cameron MJ, Quang P, Clasquin MF, Mandley E, Kunii K, McVay M, Choe S, Kernytsky A, Gross S, Konteatis Z, Murtie J, Blake ML, Travins J, Dorsch M, Biller SA, Marks KM. MTAP deletions in cancer create vulnerability to targeting of the MAT2A/PRMT5/RIOK1 axis. Cell Rep. 2016;15(3):574–587. doi:10.1016/j.celrep.2016.03.043. PMID: 27068473. (MTA accumulation partly inhibits PRMT5; MAT2A/PRMT5 depletion selectively impairs MTAP-deleted cells.)
3. Kalev P, Hyer ML, Gross S, Konteatis Z, Chen CC, Fletcher M, et al. MAT2A inhibition blocks the growth of MTAP-deleted cancer cells by reducing PRMT5-dependent mRNA splicing and inducing DNA damage. Cancer Cell. 2021;39(2):209–224.e11. doi:10.1016/j.ccell.2020.12.010. PMID: 33450196. (MTAP co-deleted in ~15% of cancers; AG-270 reduces SAM and SDMA, selective antiproliferative activity.)
4. Konteatis Z, Travins J, Gross S, Marjon K, Barnett A, Mandley E, et al. Discovery of AG-270, a first-in-class oral MAT2A inhibitor for the treatment of tumors with homozygous MTAP deletion. J Med Chem. 2021;64(8):4430–4449. doi:10.1021/acs.jmedchem.0c01895. PMID: 33829783. (Allosteric, substrate-noncompetitive, blocks SAM release; MAT2A·SAM·AG-270 co-crystal PDB 7KCC at 1.32 Å.)
5. Gounder M, Johnson M, Heist RS, Shapiro GI, Postel-Vinay S, Wilson FH, et al. MAT2A inhibitor AG-270/S095033 in patients with advanced malignancies: a phase I trial. Nat Commun. 2025;16:423. doi:10.1038/s41467-024-55316-5. PMID: 39762248. (40 patients, NCT03435250; plasma SAM −54% to −70%; two partial responses; further development paused.)
6. Quinlan CL, Kaiser SE, Bolanos B, Nowlin D, Grantner R, Karlicek-Bryant S, et al. Targeting S-adenosylmethionine biosynthesis with a novel allosteric inhibitor of Mat2A. Nat Chem Biol. 2017;13:785–792. doi:10.1038/nchembio.2384. PMID: 28553945. (PF-9366 binds an allosteric site overlapping the MAT2B regulator site; PDB 5UGH.)
7. Li M, Konteatis Z, Nagaraja N, Chen Y, Zhou S, Ma G, et al. Leveraging structure-based drug design to identify next-generation MAT2A inhibitors, including brain-penetrant and peripherally efficacious leads. J Med Chem. 2022;65:4600–4615. doi:10.1021/acs.jmedchem.1c01595. PMID: 35293760. (AGI-41998 brain-penetrant, AGI-43192 limited brain penetration; 7RWG MAT2A + SAM + AGI-43192 at 0.97 Å.)
8. IDEAYA Biosciences. Positive interim phase 1 expansion data for IDE397 in MTAP-deletion urothelial and lung cancer, EORTC-NCI-AACR Symposium 2024 (company press release, 25 Oct 2024). (Company-reported, not peer-reviewed: 27 evaluable patients, ~33% overall response rate at 30 mg once daily; IDE397 investigational, not approved.)
9. UniProt Consortium. P31153 · S-adenosylmethionine synthase isoform type-2 (MAT2A), Homo sapiens. Accessed 2026-12-19 via the pipeline run. (Target identity.)

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-213-2026-12-19.json` (pipeline monomer run, log `hidden_files/dock-HP-213-2026-12-19.log`) and `hidden_files/dock-HP-213-2026-12-19-CORRECTED.json` (corrected dimer run, script `health-papers-agent/dock_hp213_correction.py`, log `hidden_files/dock-HP-213-2026-12-19-correction.log`); no additional data were generated. Target: human MAT2A, UniProt P31153, ChEMBL CHEMBL3313835. Structures: PDB 7RWG (0.97 Å, MAT2A + SAM + AGI-43192 7UN, centre −2.50, 5.60, −45.94, single protomer) and PDB 7KCC (1.32 Å, MAT2A + SAM + AG-270 WBG, centre −3.45, 5.61, −45.73, BIOMT-generated biological dimer). Compounds: AG-270 PubChem CID 134307820; AGI-43192 CID 139551841; PF-9366 CID 12612431; IDE397 CID 153608878; cycloleucine CID 2901; ChEMBL leads CHEMBL4573938, CHEMBL4585665, CHEMBL4558617, CHEMBL4568226. Docking protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand.
