# Docking Enasidenib at the Wrong Pocket Scores −7.92; at Its Own Allosteric Pocket, −11.52: An Identity-and-Site Audit of Mutant IDH2 (5I95 vs 5I96)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 25 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Enasidenib is an approved oral inhibitor of mutant isocitrate dehydrogenase 2 (IDH2) for relapsed or refractory IDH2-mutant acute myeloid leukemia, and it binds an allosteric pocket at the mutant enzyme's dimer interface, not the catalytic site. We asked whether a standard automated docking pipeline benchmarks IDH2 ligands against enasidenib at the right place. Identity audit passed: UniProt P48735 (human IDH2, not IDH1) and ChEMBL CHEMBL3991501 with component P48735. Site audit failed: the pipeline selected PDB 5I95 (IDH2 R140Q with NADPH and alpha-ketoglutarate, 1.54 Å) and centred the grid on alpha-ketoglutarate, the substrate in the orthosteric site, because the substrate is not in the centre picker's exclusion list; enasidenib scored −7.92 kcal/mol there. Re-docking at PDB 5I96 (IDH2 R140Q in complex with enasidenib, 1.55 Å), centred on co-crystallised enasidenib (69Q), gave enasidenib −11.52 kcal/mol in duplicate, pipeline leads CHEMBL4756154 −11.84 and CHEMBL4448857 −11.47, the tool inhibitor AGI-6780 −10.84, vorasidenib −9.86, ivosidenib (an IDH1 drug, wrong-isoform control) −3.46 and metformin −4.59 as negative control. The lead's 0.32 kcal/mol edge is inside Vina's ±1–2 kcal/mol noise and proves nothing. The next step is a mutant-IDH2 enzyme assay measuring 2-hydroxyglutarate suppression, not a larger screen. The claim would be refuted if a single-format R140Q IDH2 assay showed ivosidenib inhibiting as potently as enasidenib, or the leads inactive at concentrations where enasidenib is active, reversing the docked order.

**Keywords:** IDH2; enasidenib; acute myeloid leukemia; allosteric inhibitor; R140Q; ivosidenib; vorasidenib; molecular docking; AutoDock Vina

---

## 1. Introduction

Mutations in IDH2 change what the enzyme makes. Wild-type IDH2 converts isocitrate to alpha-ketoglutarate; the common AML mutations at arginine 140 (R140Q) and arginine 172 give it a new activity, reducing alpha-ketoglutarate to the oncometabolite 2-hydroxyglutarate, which blocks myeloid differentiation. Enasidenib (formerly AG-221) was developed against that mutant enzyme, suppressed 2-hydroxyglutarate and induced differentiation in preclinical models [1], and showed clinical activity in relapsed or refractory IDH2-mutant AML [2]; it was approved in the United States in 2017 for that indication, with a companion IDH2 mutation test. Two facts decide whether any computational benchmark against enasidenib means anything. First, isoform: enasidenib targets mutant IDH2, while ivosidenib targets mutant IDH1 [3] and vorasidenib targets both IDH1 and IDH2 mutants in glioma [4] — a pipeline that resolves the wrong isoform, or cannot separate these drugs, is not benchmarking. Second, site: enasidenib does not compete with substrate. Its co-crystal structure shows it bound in an allosteric pocket at the dimer interface of R140Q IDH2, holding the enzyme in an inactive conformation [1]. Docking enasidenib-like molecules into the substrate pocket therefore tests the wrong hypothesis, however clean the scores look.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — benchmarks IDH2 ligands against enasidenib at its allosteric pocket well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, enzyme inhibition, 2-hydroxyglutarate suppression, differentiation, efficacy, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 25 December 2026 plus the computation below. Every reference was verified against its Europe PMC or database record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing isocitrate dehydrogenase or leukaemia genetics; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 25 December 2026 with target "Isocitrate dehydrogenase 2 (IDH2)" and query compound enasidenib (PubChem CID 89683805). Identity audit passed: UniProt P48735, human mitochondrial isocitrate dehydrogenase [NADP] (gene IDH2, 452 residues) — not IDH1 — and ChEMBL target CHEMBL3991501, verified live with single component P48735. Forty-six bioactivities were retrieved and 26 leads ranked. The top-ranked entries are the query itself and CHEMBL3989908 at similarity 1.0, which is enasidenib under a ChEMBL identifier (recorded IC50 9.0 nM in ChEMBL; assay conditions were not retrieved and the value is reported as recorded, not as a verified potency). The top distinct leads are CHEMBL4756154 (similarity 0.768, recorded IC50 26.0 nM) and CHEMBL4448857 (similarity 0.684, recorded IC50 19.0 nM).

Site audit failed. Pipeline docking selected PDB 5I95, the R140Q mutant homodimer bound to NADPH and alpha-ketoglutarate (1.54 Å). The HETATM audit shows NADPH (NDP, chain A) and alpha-ketoglutarate (AKG, chain A) plus glycerol, acetate and calcium. The centre picker excludes cofactors, so NDP was correctly skipped — but AKG, the substrate, is not in any exclusion list, so the grid centre (−21.28, 15.24, −17.88) is the AKG centroid: the orthosteric substrate site. Enasidenib does not bind there [1]. Pipeline scores at that centre (CHEMBL5415614 −8.62, CHEMBL4756154 −8.02, enasidenib query −7.92, CHEMBL4448857 −7.91, CHEMBL3989908 −7.78 kcal/mol) are therefore reported as a wrong-site finding, not as a benchmark. This is the same failure class as the isocitrate-centre error recorded in this series for IDH1: substrate and product metabolites must be excluded from centre selection, and AKG is not yet on that list.

### 2.3 Corrected benchmark at the allosteric pocket

Structure 5I96 is the human IDH2 R140Q mutant homodimer in complex with enasidenib (AG-221), 1.55 Å; both chains carry the engineered R140Q mutation (SEQADV records against UniProt P48735). HETATM audit: enasidenib is ligand 69Q (chain B), the allosteric dimer-interface site; the file also contains two NADPH cofactors (NDP, excluded), glycerol, acetate, calcium and sodium (junk, excluded). The grid centre (−1.42, 15.19, −28.30) was obtained with the pipeline's own centre function on 5I96 — the 69Q centroid — not hand-picked. Compounds: enasidenib (CID 89683805, docked twice); pipeline leads CHEMBL4756154 and CHEMBL4448857; AGI-6780 (CID 71299339), an earlier mutant-IDH2 tool inhibitor; vorasidenib (CID 117817422), a dual IDH1/IDH2 inhibitor [4]; ivosidenib (CID 71657455), an IDH1 inhibitor used here as a wrong-isoform control [3]; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert. PubChem connectivity SMILES were used, so stereochemistry is unspecified for ivosidenib and vorasidenib in this run; that limit is stated in Limitations.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid R140Q homodimer conformation with cofactors, waters and ions removed; the R172 mutant, wild-type IDH2, heterodimers, mitochondrial context and the slow, tight-binding kinetics reported for this inhibitor class are unmodelled. Selectivity for mutant over wild-type enzyme — the therapeutic point of enasidenib [1,2] — cannot be read from a single mutant structure. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL4756154 | pipeline lead, similarity 0.768 | −11.84 | 472.4 | 4.90 | none |
| Enasidenib | approved mutant-IDH2 inhibitor (twice) | −11.52 / −11.52 | 473.4 | 4.29 | none |
| CHEMBL4448857 | pipeline lead, similarity 0.684 | −11.47 | 443.4 | 4.93 | none |
| AGI-6780 | mutant-IDH2 tool inhibitor | −10.84 | 481.5 | 5.52 | none |
| Vorasidenib | dual IDH1/IDH2 inhibitor | −9.86 | 414.7 | 4.31 | none |
| Metformin | negative control | −4.59 | 129.2 | −1.24 | none |
| Ivosidenib | IDH1 inhibitor, wrong-isoform control | −3.46 | 583.0 | 4.32 | none |

Three results matter, in order. First, the site correction is worth 3.6 kcal/mol for the reference drug itself: enasidenib scores −7.92 at the substrate site in 5I95 and −11.52, reproducibly in duplicate, at its own allosteric pocket in 5I96. Any lead claim made from the pipeline's original table would have ranked compounds by how well they fit a pocket enasidenib does not use. Second, at the correct pocket the two distinct pipeline leads sit within noise of enasidenib: CHEMBL4756154 is 0.32 kcal/mol ahead and CHEMBL4448857 is 0.05 behind, both far inside the ±1–2 kcal/mol band, and both are already recorded in ChEMBL as nanomolar IDH2 actives, so this is a rediscovery check, not a new-lead discovery. Third, the controls separate as pharmacology predicts: AGI-6780 and vorasidenib, both genuine mutant-IDH2 binders, score in the same band (−10.84, −9.86), while ivosidenib, built for IDH1, scores −3.46 — worse than the metformin negative control (−4.59) despite being the largest molecule in the table. That separation is the strongest evidence that the corrected benchmark measures something real about the pocket, and it is exactly the separation the wrong-site run could not show. The honest claim template is: "CHEMBL4756154 and CHEMBL4448857 docked within noise of enasidenib at the R140Q allosteric pocket (5I96); mutant selectivity and 2-hydroxyglutarate suppression are untested here."

## 4. Discussion

The reframe is that this benchmark's headline is a defect, not a lead. The pipeline resolved the right protein, retrieved real actives, and then docked them into the substrate pocket because alpha-ketoglutarate is missing from the centre picker's exclusion list. The fix is one line — add substrate and product metabolites (AKG, isocitrate, citrate and their kin) to the excluded HETATM codes, as cofactors, lipids, glycans and modified residues already are — but until it is made and regression-tested, every automated run on a metabolic enzyme risks the same silent wrong-site table. The audit that caught it cost minutes: read the PDB title, list the HETATM groups, and ask whether the centre ligand is the drug, the cofactor, or the substrate. That check should be printed in every paper in this series, with the centre ligand named.

What the corrected table does not show is equally important. It does not show that either lead inhibits R140Q IDH2, spares wild-type IDH2, lowers 2-hydroxyglutarate in cells, or differentiates AML blasts — the chain of effects that made enasidenib a drug [1,2]. It does not address R172 mutants, resistance mutations at the allosteric pocket, or differentiation syndrome, the boxed-warning toxicity of enasidenib therapy. And because both leads are known ChEMBL actives, nothing here is a candidate; the value is calibration. A pipeline that reproduces enasidenib in duplicate, places known actives within noise, and rejects the wrong-isoform drug has earned the right to rank genuinely new compounds for assay — at the audited pocket.

Testable hypotheses: (i) in a recombinant R140Q IDH2 assay measuring 2-hydroxyglutarate production, enasidenib, CHEMBL4756154 and CHEMBL4448857 inhibit in the nanomolar range while ivosidenib does not inhibit at the same concentrations; (ii) the same compounds inhibit wild-type IDH2 only at much higher concentrations, if at all; (iii) adding AKG and related metabolites to the centre exclusion list changes the pipeline's selected centre for 5I95-type structures and leaves inhibitor-bound structures unchanged. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish the R140Q enzyme assay with enasidenib and ivosidenib controls; weeks 4–7, dose–response for the two leads against mutant and wild-type enzyme; weeks 8–10, cellular 2-hydroxyglutarate measurement if a suitable IDH2-mutant line is available through collaboration; weeks 11–12, write up with the wrong-site audit stated in the abstract. Only mutant-selective inhibition earns further work.

## 5. Limitations

1. The pipeline's original docking used the wrong pocket (substrate site, 5I95); those scores are reported only as a finding. The corrected benchmark uses one rigid R140Q conformation (5I96, 1.55 Å) with cofactors and waters removed.
2. Lead–enasidenib gaps of 0.32 and 0.05 kcal/mol are inside Vina's ±1–2 kcal/mol noise; no superiority is claimed.
3. Both leads are known ChEMBL actives with recorded nanomolar IC50 values whose assay conditions were not retrieved; this is calibration, not discovery, and purity and prior art are unverified.
4. PubChem connectivity SMILES leave ivosidenib and vorasidenib stereochemistry unspecified; their scores are control-grade, not pose-grade.
5. R172 mutants, wild-type selectivity, resistance mutations, kinetics and differentiation syndrome are unmodelled and cannot be inferred from docking.
6. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, efficacy or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses IDH2 or leukaemia genetics; that gap is named, not filled.

## 6. Conclusion

Identity audit passed and site audit failed: the pipeline docked enasidenib into the substrate pocket (−7.92 kcal/mol) instead of its allosteric pocket (−11.52, in duplicate), and only the corrected benchmark separates mutant-IDH2 drugs from the wrong-isoform control. Name the centre ligand in every docking paper, or the table may rank compounds in a pocket the drug never visits. Docking is triage, not proof; the enzyme assay decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to name the co-crystallised ligand defining the docking centre, state whether that ligand is the drug, a cofactor or the substrate, and include a wrong-isoform or wrong-target control compound where one exists, so that a wrong-pocket table cannot be presented as a benchmark. **Reversal condition:** if independent audits show centre-ligand naming and isoform controls are routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life) alongside *hifz al-'aql* (protection of intellect): patients with IDH2-mutant AML are harmed when scarce laboratory budgets chase leads ranked in the wrong pocket. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for oncology policy, and no classical authority addressed IDH2). Honest site auditing is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Yen K, Travins J, Wang F, et al. AG-221, a first-in-class therapy targeting acute myeloid leukemia harboring oncogenic IDH2 mutations. *Cancer Discovery*. 2017. doi:10.1158/2159-8290.CD-16-1034. PMID: 28193778.
2. Stein EM, DiNardo CD, Pollyea DA, et al. Enasidenib in mutant IDH2 relapsed or refractory acute myeloid leukemia. *Blood*. 2017. doi:10.1182/blood-2017-04-779405. PMID: 28588020.
3. DiNardo CD, Stein EM, de Botton S, et al. Durable remissions with ivosidenib in IDH1-mutated relapsed or refractory AML. *New England Journal of Medicine*. 2018. doi:10.1056/NEJMoa1716984. PMID: 29860938.
4. Mellinghoff IK, van den Bent MJ, Blumenthal DT, et al. Vorasidenib in IDH1- or IDH2-mutant low-grade glioma. *New England Journal of Medicine*. 2023. doi:10.1056/NEJMoa2304194. PMID: 37272516.
5. RCSB Protein Data Bank. 5I95: IDH2 R140Q mutant homodimer bound to NADPH and alpha-ketoglutaric acid (1.54 Å); 5I96: IDH2 R140Q mutant homodimer in complex with AG-221 (enasidenib) (1.55 Å). Accessed 25 December 2026.
6. UniProt P48735 (human isocitrate dehydrogenase [NADP], mitochondrial, gene IDH2); ChEMBL target CHEMBL3991501 (component P48735) — verified live 25 December 2026.
7. PubChem compound records: enasidenib CID 89683805; AGI-6780 CID 71299339; vorasidenib CID 117817422; ivosidenib CID 71657455; metformin CID 4091. Accessed 25 December 2026.

## Data availability

Pipeline and corrected benchmark raw outputs (JSON), including the centre audit on alpha-ketoglutarate in 5I95 and on enasidenib (69Q) in 5I96, are retained in the project workspace (`hidden_files/dock-HP-238-2026-12-25.json`, `dock-HP-238-2026-12-25-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
