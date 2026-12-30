# The Pipeline Docked the Wrong Species, and a Negative Control Ties the Known Binder at *Plasmodium falciparum* FabI (1NHG): A Centre-Audited Vina Benchmark

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 22 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

*Plasmodium falciparum* enoyl-ACP reductase (PfFabI) is the terminal enzyme of apicoplast type-II fatty-acid synthesis (FAS-II) and the target of triclosan, a biocide that is not an approved antimalarial. We asked whether a standard automated docking pipeline can benchmark PfFabI ligands against triclosan. It failed identity audit at the first step: given the full PfFabI name it returned no hit, and given the short name "Enoyl-ACP reductase FabI" it resolved *Escherichia coli* FabI (UniProt P0AEK4, ChEMBL CHEMBL1857) and docked into the *E. coli* fabimycin complex 7UMW, not PfFabI (Q9BH77). Those leads are *E. coli* FabI ligands and are labelled as such. Re-docking at the correct structure — the PfFabI–triclosan complex 1NHG (2.43 Å), centre audited on the triclosan (TCL) centroid with the NAD cofactor excluded — gave triclosan −8.01 kcal/mol, the best pipeline lead (CHEMBL2178307) −7.99, and the negative control artemisinin, an approved antimalarial with no FabI mechanism, −7.92. Chloroquine scored −7.49 and the wrong-enzyme control isoniazid −6.01. Every gap except isoniazid's lies inside Vina's ±1–2 kcal/mol noise, so the ranking cannot separate a crystallographic binder from two drugs that do not touch this enzyme. The next step is a PfFabI enzyme assay with liver-stage relevance stated honestly, since FAS-II is dispensable in blood stages. The claim would be refuted if a single-format PfFabI assay showed artemisinin or chloroquine inhibiting PfFabI below 10 µmol/L, or triclosan failing to inhibit it under the same conditions.

**Keywords:** PfFabI; triclosan; *Plasmodium falciparum*; malaria; apicoplast; FAS-II; molecular docking; AutoDock Vina; negative control; target audit

## 1. Introduction

Malaria remains a live problem in Pakistan, where transmission is seasonal, *P. vivax* predominates nationally and *P. falciparum* causes the severe disease; recent Pakistani case-series work continues to document both species in RDT-confirmed patients [1]. New mechanisms matter because artemisinin partial resistance and partner-drug resistance keep narrowing the treatment window. The apicoplast — a relict plastid with bacterial-type pathways absent from human cells — is one of the oldest such ideas, and its type-II fatty-acid synthesis pathway, ending in the enoyl-ACP reductase PfFabI, is the classic example [2].

Triclosan, a chlorinated diphenyl ether biocide, inhibits PfFabI and co-crystallised with it in PDB 1NHG [3]. It is not, and never has been, an approved antimalarial: it is a reference inhibitor, not a drug, and any paper that implies otherwise misleads. Two further facts discipline this target. First, FAS-II is dispensable during blood-stage growth — parasites scavenge host fatty acids — while FabI is important for liver-stage development, so a PfFabI inhibitor is a prophylaxis-stage proposition, not a treatment for the febrile patient in Larkana today [4]. Second, FabI homologues exist across bacteria, so a name-based search for "FabI" can silently land on the wrong organism.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark PfFabI ligands against triclosan well enough to prioritise compounds for enzyme testing. **Causal identification: association only.** Docking scores are computational associations with a crystal structure; they cannot establish binding, inhibition, antiparasitic activity, or clinical benefit.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 22 December 2026 plus the computation below. Every reference was verified against its Europe PMC or publisher record on that date; no citation, PMID or DOI is invented.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 22 December 2026. With the full target string "Enoyl-[acyl-carrier-protein] reductase FabI (*Plasmodium falciparum*)" target identification returned no hit and zero leads. With the short string "Enoyl-ACP reductase FabI" it resolved UniProt P0AEK4 — *E. coli* (strain K12) FabI — retrieved 54 bioactivities from ChEMBL target CHEMBL1857, verified live the same day as *E. coli* K-12 FabI (component P0AEK4), ranked 26 leads by similarity to triclosan (PubChem CID 5564), and docked the top leads into PDB 7UMW, verified as the *E. coli* FabI–NAD–fabimycin complex (1.54 Å). The intended target is PfFabI, UniProt Q9BH77. The pipeline therefore answered a bacterial question while wearing a malaria label. Its leads are retained below only as labelled *E. coli* FabI ligands; one of them, CHEMBL849, is triclosan itself, which the similarity ranking rediscovered.

### 2.3 Benchmark re-dock at the correct structure

The benchmark was re-run on PDB 1NHG, the PfFabI–triclosan complex (2.43 Å; DBREF Q9BH77, *P. falciparum*) [3]. HETATM audit: NAD cofactor in chains A/B (44 atoms each) and triclosan (TCL, 17 atoms) in chains A/B. The grid centre (51.57, 93.10, 34.40) is the chain-A TCL centroid, recomputed from the HETATM records, with the larger NAD cofactor excluded — the centre rule this series applies after earlier cofactor-centre failures. Compounds: triclosan (query, docked twice as a repeatability check); the pipeline's top leads CHEMBL849, CHEMBL2178327, CHEMBL148755 and CHEMBL2178307; chloroquine (CID 2719) and artemisinin (CID 68827), approved antimalarials with non-FabI mechanisms, as negative controls; and isoniazid (CID 3767), a *Mycobacterium tuberculosis* InhA prodrug whose parent molecule is not a FabI inhibitor, as a wrong-enzyme control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid, triclosan-bound PfFabI conformation with NAD and waters removed, so the pocket is pre-shaped for the reference ligand. Triclosan's logP of 5.14 (one Lipinski violation) also warns that hydrophobic burial dominates this site's scores. No enzyme, parasite, animal or human data were generated for this paper.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| Triclosan | crystallographic PfFabI binder (query, twice) | −8.01 / −8.01 | 289.5 | 5.14 | none |
| CHEMBL2178307 | pipeline lead (*E. coli* FabI ligand) | −7.99 | 258.3 | 4.15 | none |
| CHEMBL849 | pipeline lead — is triclosan itself | −7.93 | 289.5 | 5.14 | none |
| Artemisinin | negative control (endoperoxide antimalarial) | −7.92 | 282.3 | 2.39 | none |
| CHEMBL148755 | pipeline lead (*E. coli* FabI ligand) | −7.61 | 200.2 | 3.49 | none |
| CHEMBL2178327 | pipeline lead (*E. coli* FabI ligand) | −7.59 | 239.6 | 3.37 | none |
| Chloroquine | negative control (haem-detoxification drug) | −7.49 | 319.9 | 4.81 | none |
| Isoniazid | wrong-enzyme control (InhA prodrug) | −6.01 | 137.1 | −0.31 | none |

The hypothesis fails at both levels tested. At the identity level, the pipeline could not find PfFabI under its full name and silently substituted the *E. coli* enzyme under its short name; without the audit, this paper would have presented *E. coli* FabI docking (triclosan −8.12 at 7UMW) as antimalarial lead discovery. At the scoring level, the corrected benchmark cannot separate signal from control: artemisinin, which kills malaria parasites through endoperoxide chemistry and does not inhibit FabI, scores −7.92, within 0.09 kcal/mol of the crystallographic binder triclosan (−8.01), and chloroquine (−7.49) sits inside the same noise band as every pipeline lead. Only isoniazid — the smallest, most polar molecule in the set — is clearly separated (−6.01), which is what a size-and-hydrophobicity-driven score predicts. The duplicate triclosan entries (−8.01 twice; CHEMBL849 −7.93 from a different input SMILES) confirm the protocol is repeatable; repeatability is not validity. Published computational work on PfFabI keeps proposing triclosan analogues from exactly this kind of ranking [5,6]; this benchmark shows the ranking, unaudited, cannot tell a binder from artemisinin.

## 4. Discussion

The reframe is that PfFabI stacks three independent traps. The first is provenance: "FabI" is a family name, not a target, and name-based resolution defaults to the best-annotated homologue (*E. coli*), not the intended parasite enzyme. The fix is mechanical — match the ChEMBL component accession to the intended UniProt accession (Q9BH77) before any ligand is ranked — and it should be automatic. The second trap is scoring: a hydrophobic, triclosan-shaped pocket rewards greasy molecules of the right size, so negative controls with no FabI pharmacology tie the known binder. Any PfFabI screen that does not dock artemisinin-class controls alongside its leads is reporting noise as discovery. The third trap is biology: even a genuine, potent PfFabI inhibitor addresses liver-stage development, not blood-stage disease [4], so the clinical claim must be prophylaxis or transmission-stage, stated in the abstract, not buried.

Testable hypotheses: (i) triclosan inhibits recombinant PfFabI in a NADH-oxidation assay at low micromolar or better potency, while artemisinin and chloroquine show no inhibition below 100 µmol/L; (ii) CHEMBL2178307, the top pipeline lead, does not inhibit PfFabI below 10 µmol/L despite its −7.99 score; (iii) any compound active on the enzyme fails to kill blood-stage *P. falciparum* at concentrations below its enzyme IC50, consistent with FAS-II dispensability [4]. An 8–12-week validation path for a university pharmacology laboratory: weeks 1–3, express and purify PfFabI (Q9BH77) and reproduce triclosan inhibition in a spectrophotometric NADH assay with artemisinin/chloroquine controls; weeks 4–7, single-format dose–response for the four pipeline leads plus controls, with detergent counter-screening for aggregation (triclosan-class hydrophobes aggregate); weeks 8–10, blood-stage *P. falciparum* growth assay for any enzyme-active compound, expecting the FAS-II disconnect; weeks 11–12, write up the negative results with the same prominence as positives. Only a compound that clears the enzyme assay earns a liver-stage model discussion.

## 5. Limitations

1. The pipeline's target was the wrong species (*E. coli* FabI, P0AEK4/CHEMBL1857/7UMW); its leads are *E. coli* ligands and no PfFabI lead claim is made for them.
2. One rigid triclosan-bound conformation (1NHG, 2.43 Å), one centre, one protocol; NAD cofactor and waters removed, although triclosan binds the enzyme–NAD+ complex, so cofactor-dependent poses are unmodelled.
3. Vina noise (±1–2 kcal/mol) exceeds every gap in the table except isoniazid's; the ranking is not evidence of relative potency.
4. No aggregation, solubility or PAINS liability beyond the RDKit filter was tested; triclosan's logP 5.14 flags developability problems docking cannot see.
5. FAS-II blood-stage dispensability [4] limits clinical relevance to liver-stage/prophylaxis settings; no stage-specific data were generated.
6. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, antiparasitic activity or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled.

## 6. Conclusion

Asked for a malaria enzyme, the pipeline docked a bacterial one; corrected to the real PfFabI structure, its ranking still cannot separate triclosan from artemisinin. Docking is triage, not proof — and at PfFabI it is triage only after species provenance, negative controls and life-stage biology are checked. The PfFabI enzyme assay decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH) malaria and antimicrobial-resistance programmes, with the Higher Education Commission (HEC). **Exact change:** make target-provenance verification — intended UniProt accession matched to ChEMBL component accession and PDB DBREF — a condition of public funding for computational drug-discovery reports, and require negative-control docking (a drug with a known different mechanism) in any screening claim. **Reversal condition:** if independent audits of funded reports show provenance errors and control-free rankings have disappeared, both requirements can be retired. The principle is *hifz al-nafs* (protection of life): in a country where malaria still fills seasonal wards [1], research money spent docking the wrong species is money taken from patients. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for malaria policy, and no classical authority addressed PfFabI). Provenance checks and honest controls are how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Mansoor A, Narjis G, Abdelmalek IB, Firasat S, Naz I, Afshan K. Malaria epidemiology and *Plasmodium* species-specific antimalarial treatment patterns among RDT-confirmed cases in Northwestern Pakistan. *Trop Med Infect Dis*. 2026. doi:10.3390/tropicalmed11070194. PMID: 42506764.
2. Mamudu CO, Tebamifor ME, Sule MO, Dokunmu TM, Ogunlana OO, Iheagwam FN. Apicoplast-resident processes: exploiting the chink in the armour of *Plasmodium falciparum* parasites. *J Parasitol Res*. 2024. doi:10.1155/2024/9940468. PMID: 38765186.
3. RCSB Protein Data Bank. 1NHG: Crystal structure analysis of *Plasmodium falciparum* enoyl-acyl-carrier-protein reductase with triclosan (2.43 Å); 7UMW: *E. coli* FabI in complex with NAD and fabimycin (1.54 Å). Accessed 22 December 2026.
4. Yu M, Kumar TRS, Nkrumah LJ, et al. The fatty acid biosynthesis enzyme FabI plays a key role in the development of liver-stage malarial parasites. *Cell Host Microbe*. 2008. doi:10.1016/j.chom.2008.11.001. PMID: 19064257.
5. Bieri C, Esmel A, Keita M, et al. Structure-based design and pharmacophore-based virtual screening of combinatorial library of triclosan analogues active against enoyl-acyl carrier protein reductase of *Plasmodium falciparum* with favourable ADME profiles. *Int J Mol Sci*. 2023. doi:10.3390/ijms24086916. PMID: 37108083.
6. Oliveira GAR, Morales BGDV, Sousa RMO, et al. Exploring novel antimalarial compounds targeting *Plasmodium falciparum* enoyl-ACP reductase: computational and experimental insights. *ACS Omega*. 2024. doi:10.1021/acsomega.3c09893. PMID: 38826533.
7. UniProt Q9BH77 (PfFabI, *P. falciparum*) and P0AEK4 (*E. coli* FabI); ChEMBL target CHEMBL1857 (*E. coli* FabI, component P0AEK4) — retrieved in error by the pipeline, verified live 22 December 2026.
8. PubChem compound records: triclosan CID 5564; chloroquine CID 2719; artemisinin CID 68827; isoniazid CID 3767. Accessed 22 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the wrong-species retrieval and the corrected 1NHG benchmark with HETATM centre audit, are retained in the project workspace (`hidden_files/dock-HP-253-2026-12-22.json`, `dock-HP-253-2026-12-22-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
