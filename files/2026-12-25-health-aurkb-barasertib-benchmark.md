# An Aurora A Drug Outscores Barasertib at Aurora B: Identity-Audited Docking Benchmark at Human Aurora Kinase B (4AF3)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 25 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Aurora kinase B (AURKB), the enzymatic core of the chromosomal passenger complex, is a long-standing anticancer target, and barasertib (AZD1152) is its best-known selective inhibitor — investigational, not approved, and no longer in active development as the parent prodrug. We asked whether a standard automated docking pipeline can benchmark AURKB ligands against barasertib. It could not, unaided: the pipeline resolved the target to zebrafish aurkb (UniProt Q6NW76) and to ChEMBL CHEMBL2074, which is maltase-glucoamylase, ranked that sugar enzyme's ligands as "leads", and skipped docking. After identity correction — human AURKB Q96GD4, ChEMBL CHEMBL2185 (component Q96GD4), PDB 4AF3 (2.75 Å, human Aurora B with INCENP and VX-680), grid centre audited on VX-680 (VX6), the only non-water HETATM — docking gave tozasertib −10.54 kcal/mol, the corrected-target lead CHEMBL3680444 −9.84, alisertib −9.78, hesperadin −9.46, danusertib −9.10, barasertib −8.79 in duplicate, its active metabolite barasertib-HQPA −8.80, CHEMBL4225923 −8.53 and metformin −5.00 as negative control. Alisertib is an Aurora A inhibitor, yet it outscores the Aurora B-selective reference at Aurora B by about 1 kcal/mol: within Vina's ±1–2 kcal/mol noise, and a demonstration that one structure cannot show the selectivity that defines this drug class. The claim would be refuted if a single-format AURKB enzyme assay ranked these compounds in the docked order with alisertib more potent than barasertib-HQPA, showing the scores track potency and selectivity after all.

**Keywords:** Aurora kinase B; AURKB; barasertib; AZD1152; alisertib; tozasertib; molecular docking; AutoDock Vina; identity audit

---

## 1. Introduction

Aurora kinase B is the catalytic subunit of the chromosomal passenger complex, which governs chromosome alignment, segregation and cytokinesis; its overexpression is observed in several human cancers and associated with poor prognosis, which is why Aurora B inhibitors have been pursued for over a decade [1]. Barasertib (AZD1152) is the reference compound for selective Aurora B inhibition: a phosphate prodrug rapidly converted in plasma to the active metabolite AZD1152-HQPA (later AZD2811), it showed activity in elderly acute myeloid leukaemia in a phase 2 comparison against low-dose cytosine arabinoside [2], but the requirement for a continuous multi-day intravenous infusion limited its clinical utility and development of the parent drug did not continue; the active metabolite was later taken forward in nanoparticle form, with phase 1 safety and pharmacokinetics reported for AZD2811 [3]. Barasertib is therefore an investigational, unapproved reference — a benchmark for selectivity, not a marketed standard of care. That distinction matters for computation: a pipeline that claims a new AURKB lead must beat, or honestly fail to beat, barasertib and its active metabolite under one protocol, and must show it docked the right protein in the first place.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark AURKB ligands against barasertib well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, potency, Aurora A/B selectivity, efficacy, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 25 December 2026 plus the computation below. Every reference was verified against its Europe PMC or database record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing Aurora kinases or mitotic checkpoint pharmacology; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and identity audit — failed, then corrected

The LeadForge pipeline was run on 25 December 2026 with target "Aurora kinase B (AURKB)" and reference barasertib (PubChem CID 11497983). Identity audit **failed**: UniProt resolved to Q6NW76, *Danio rerio* (zebrafish) aurkb, and the ChEMBL target used for ligand retrieval was CHEMBL2074, maltase-glucoamylase — an intestinal sugar-digesting enzyme with no relation to Aurora B. The 55 bioactivities and 26 ranked "leads" are therefore maltase-glucoamylase ligands (iminosugar-like compounds with similarity ≤0.113 to barasertib), and docking was skipped (`no_pdb_found`). Those leads were discarded in full; none appears in the table below. Correction, verified live the same day: human AURKB is UniProt Q96GD4 (AURKB_HUMAN); the correct ChEMBL target is CHEMBL2185, "Aurora kinase B", *Homo sapiens*, whose single component accession is Q96GD4. The two corrected-target leads below are potent CHEMBL2185 actives from that target's activity set: CHEMBL4225923 (pChEMBL 11.00, Kd 0.01 nM) and CHEMBL3680444 (pChEMBL 10.38, IC50 0.042 nM), as recorded in ChEMBL.

### 2.3 Benchmark re-dock with class controls

Structure 4AF3 is human Aurora B kinase (residues 55–344) in complex with the INCENP fragment (residues 835–903) and VX-680 (tozasertib), X-ray, 2.75 Å. HETATM audit: VX6 (33 atoms, chain A, residue 500) is the only non-water HETATM in the file, so no cofactor, lipid, glycan or modified-residue exclusion was needed; the grid centre (20.83, −22.13, −10.39) is the VX6 centroid from the pipeline's own centre-selection logic, not hand-picked. Compounds: barasertib (reference, docked twice from the same SMILES); barasertib-HQPA (CID 16007391), the active metabolite; the two corrected-target ChEMBL leads above; danusertib (CID 11442891), a pan-Aurora inhibitor; alisertib (CID 24771867), an Aurora A kinase inhibitor [4]; hesperadin (CID 135421442), an Aurora B tool inhibitor; tozasertib (CID 5494449), the co-crystallised ligand; and metformin (CID 4091) as negative control. All PubChem CIDs were verified live on 25 December 2026. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound, with the series' lenient charge-blanked receptor preparation. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid, tozasertib-bound conformation of the kinase domain with an INCENP fragment; the full chromosomal passenger complex, survivin and borealin, membrane context, ATP competition kinetics and the DFG-flip dynamics discussed in the Aurora B literature [1] are unmodelled. Aurora A versus B selectivity — the entire clinical rationale for barasertib over pan-Aurora or Aurora A drugs [1,2] — is invisible to a single-structure dock, and this run demonstrates that directly (Section 3). Barasertib itself is a prodrug: the species that inhibits Aurora B in patients is barasertib-HQPA [2,3], so both are docked and neither score is a potency claim. No binding, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| Tozasertib (VX-680) | co-crystallised ligand of 4AF3 | −10.54 | 464.6 | 3.50 | none |
| CHEMBL3680444 | corrected-target lead, ChEMBL IC50 0.042 nM | −9.84 | 428.5 | 3.00 | none |
| Alisertib | Aurora A inhibitor | −9.78 | 518.9 | 5.75 | none |
| Hesperadin | Aurora B tool inhibitor | −9.46 | 516.7 | 5.79 | none |
| Danusertib | pan-Aurora inhibitor | −9.10 | 474.6 | 2.64 | none |
| Barasertib-HQPA | active metabolite of reference | −8.80 | 507.6 | 3.50 | none |
| Barasertib | reference prodrug (twice) | −8.79 / −8.79 | 587.6 | 3.62 | none |
| CHEMBL4225923 | corrected-target lead, ChEMBL Kd 0.01 nM | −8.53 | 459.6 | 4.50 | none |
| Metformin | negative control | −5.00 | 129.2 | −1.24 | none |

Three readings are honest, and one is not. First, the protocol behaves coarsely as expected: the co-crystallised ligand tozasertib scores best (−10.54), the known Aurora inhibitors and potent ChEMBL actives cluster between −8.53 and −9.84, and metformin separates clearly (−5.00). Second, the reference reproduces exactly (−8.79 twice) and its active metabolite scores the same (−8.80): docking cannot distinguish prodrug from active species here, so neither number says anything about the conversion step that governs barasertib's real pharmacology [2,3]. Third, alisertib — developed as an Aurora A inhibitor [4] — outscores barasertib and barasertib-HQPA at Aurora B by about 1 kcal/mol, and the most potent ChEMBL active by recorded Kd (CHEMBL4225923, 0.01 nM) scores worst among the inhibitors. Within Vina's ±1–2 kcal/mol band none of these gaps is a ranking; together they show the score does not track either potency or A/B selectivity in this set. The dishonest reading would be "CHEMBL3680444 beats barasertib by 1.05 kcal/mol and is a lead." The honest claim template is: "CHEMBL3680444 docked within noise of alisertib, hesperadin, danusertib and barasertib-HQPA at 4AF3; potency and selectivity are untested, and the pipeline that proposed the original leads had docked the wrong enzyme entirely."

## 4. Discussion

The reframe is that this paper's main result is not in the table; it is the audit. An automated pipeline, given a correct target name and a correct reference drug, silently substituted a zebrafish orthologue and a human sugar-digesting enzyme, ranked 26 compounds, and reported success — every step "ok" except the skipped docking. Had docking not been skipped, the series could have published a confident benchmark of maltase-glucoamylase ligands labelled as Aurora B leads. The identity audit (species, ChEMBL component accession, PDB title and HETATM inventory) is therefore not bookkeeping; it is the experiment's first control, and it caught a total target substitution that no score in the table could have revealed. The corrected benchmark then shows the second-order limit: even with the right protein, the right centre and class controls in the table, a single-structure Vina score cannot reproduce the property the drug class is defined by — Aurora B selectivity — since an Aurora A drug sits near the top of the Aurora B table. Barasertib's clinical story makes the same point from the other side: its fate was decided by infusion burden and toxicity in patients [2,3], variables no docking score contains.

Testable hypotheses: (i) in a single-format AURKB enzyme assay, barasertib-HQPA is more potent than alisertib, reversing the docked order; (ii) CHEMBL3680444 and CHEMBL4225923 show AURKB potency closer to their recorded ChEMBL values than their docked ranks suggest, i.e. the score–potency correlation across this table is near zero; (iii) adding a species-and-component check (UniProt organism = human, ChEMBL component accession = chosen UniProt accession) to the pipeline eliminates wrong-target runs of this type. An 8–12-week validation path for a university pharmacology laboratory: weeks 1–3, establish an AURKB kinase assay with barasertib-HQPA and hesperadin controls; weeks 4–7, dose–response for the two ChEMBL leads, alisertib and danusertib in the same format; weeks 8–10, AURKA counter-screen for selectivity; weeks 11–12, write up with the audit failure and the score–potency correlation stated in the abstract. Only a compound that is potent and B-selective in that assay earns further work.

## 5. Limitations

1. The pipeline's original output was for the wrong target (zebrafish aurkb; human maltase-glucoamylase) and was discarded; the benchmark is a corrected re-run, stated openly.
2. One rigid tozasertib-bound conformation (4AF3, 2.75 Å) with an INCENP fragment; full passenger complex, dynamics and ATP kinetics are unmodelled.
3. Aurora A/B selectivity, prodrug conversion, infusion burden and toxicity — the factors that decided barasertib's clinical fate — cannot be inferred from docking.
4. All inhibitor scores lie within about 1.3 kcal/mol of each other, inside Vina's ±1–2 kcal/mol noise; no ranking among them is claimed.
5. The two ChEMBL leads are literature actives of unverified purity and prior art, not novel compounds; their recorded potencies come from heterogeneous assays.
6. No laboratory data of any kind were generated; nothing here is evidence of binding, potency, selectivity, efficacy or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses Aurora B; that gap is named, not filled.

## 6. Conclusion

With the target identity corrected and class controls in the table, barasertib, its active metabolite, an Aurora A drug, a pan-Aurora drug and two potent ChEMBL actives all dock within noise of each other at human Aurora B — and the unaudited pipeline had benchmarked a sugar enzyme instead. Identity audit first, selectivity assay second, score last. Docking is triage, not proof; the enzyme assay decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to print a target-identity audit — UniProt accession with organism, ChEMBL target with component accession, PDB title and HETATM centre inventory — and to include the reference drug and one same-class selectivity control docked under the same protocol, so that a wrong-target run or a selectivity-blind score cannot be presented as a lead. **Reversal condition:** if independent audits show identity checks and selectivity controls are routine, the requirement can be retired. The principle is *hifz al-'aql* (protection of intellect) alongside *hifz al-nafs* (protection of life): leukaemia patients, for whom barasertib's real limits were infusion burden and toxicity [2], are harmed when scarce laboratory budgets chase compounds ranked against the wrong protein. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for oncology policy, and no classical authority addressed Aurora B). Printing the audit is how that safeguarding is done in a computational budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Kovacs AH, Zhao D, Hou J. Aurora B Inhibitors as Cancer Therapeutics. *Molecules*. 2023. doi:10.3390/molecules28083385. PMID: 37110619.
2. Kantarjian HM, Martinelli G, Jabbour EJ, et al. Stage I of a phase 2 study assessing the efficacy, safety, and tolerability of barasertib (AZD1152) versus low-dose cytosine arabinoside in elderly patients with acute myeloid leukemia. *Cancer*. 2013. doi:10.1002/cncr.28113. PMID: 23605952.
3. Johnson ML, Wang JS, Falchook G, et al. Safety, tolerability, and pharmacokinetics of Aurora kinase B inhibitor AZD2811: a phase 1 dose-finding study. *British Journal of Cancer*. 2023. doi:10.1038/s41416-023-02185-2. PMID: 36871042.
4. Yamamoto TM, Iwanaga R, Woodruff ER, et al. Chromobox 2 Inhibition: A Novel Activity of Alisertib, an Aurora A Kinase Inhibitor. *Molecular Cancer Therapeutics*. 2026. doi:10.1158/1535-7163.mct-25-0279. PMID: 41578831.
5. RCSB Protein Data Bank. 4AF3: Human Aurora B Kinase in complex with INCENP and VX-680 (2.75 Å). Accessed 25 December 2026.
6. UniProt Q96GD4 (human Aurora kinase B); ChEMBL target CHEMBL2185 (component Q96GD4); pipeline failure records Q6NW76 (*Danio rerio* aurkb) and CHEMBL2074 (maltase-glucoamylase) — verified live 25 December 2026.
7. PubChem compound records: barasertib CID 11497983; barasertib-HQPA CID 16007391; danusertib CID 11442891; alisertib CID 24771867; hesperadin CID 135421442; tozasertib CID 5494449; metformin CID 4091. Accessed 25 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the failed-identity pipeline run and the corrected benchmark with the VX6 centre audit, are retained in the project workspace (`hidden_files/dock-HP-237-2026-12-25.json`, `dock-HP-237-2026-12-25-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
