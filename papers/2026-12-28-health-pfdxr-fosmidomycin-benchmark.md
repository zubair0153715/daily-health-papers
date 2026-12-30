# Chloroquine Outscores the Co-Crystal Ligand: Fosmidomycin and Correct-Target Leads at Plasmodium DXR (3AU9)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 28 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Plasmodium falciparum 1-deoxy-D-xylulose 5-phosphate reductoisomerase (DXR/IspC) catalyses the first committed step of the apicoplast methylerythritol phosphate pathway, which is essential in the malaria parasite and absent in humans; fosmidomycin is an investigational DXR inhibitor, not an approved antimalarial. We asked whether a standard automated docking pipeline can benchmark DXR ligands against fosmidomycin. Identity audit failed at the pipeline step: UniProt resolved to O96693 (P. falciparum DXR), but the pipeline selected ChEMBL CHEMBL2074, human maltase-glucoamylase, so its leads were discarded. The correct ChEMBL target is CHEMBL4295619 (P. falciparum apicoplastic DXR, component Q8IKG4, 72 activities), from which four leads with recorded IC50 values of 13–32 nM were taken. Docking at PDB 3AU9, the 1.9 Å P. falciparum DXR complex with fosmidomycin, centred on co-crystallised fosmidomycin (FOM, chain A) with the NADPH cofactor excluded from centre selection, gave CHEMBL4590343 −7.58, CHEMBL4447571 −7.39 and CHEMBL4592986 −7.07 kcal/mol, chloroquine −6.98 as a wrong-target antimalarial control, fosmidomycin itself −6.23, and metformin −5.50, while CHEMBL1922604 could not be docked because its structure has two fragments. The receptor preparation strips the catalytic metal and NADPH that fosmidomycin's hydroxamate and phosphonate engage, so the table cannot rank antimalarial potency. The claim would be refuted if a single-format PfDXR assay reproduced the docked order with chloroquine inactive.

**Keywords:** Plasmodium falciparum; DXR; IspC; fosmidomycin; malaria; apicoplast; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

The malaria parasite makes isoprenoid precursors in its apicoplast through the methylerythritol phosphate (MEP) pathway, a route absent in humans, who use the mevalonate pathway instead. DXR (IspC) catalyses the first committed step of the MEP pathway, the NADPH- and divalent-metal-dependent conversion of 1-deoxy-D-xylulose 5-phosphate to 2-C-methyl-D-erythritol 4-phosphate. Fosmidomycin, a phosphonate natural product, inhibits DXR: its hydroxamate head chelates the catalytic metal and its phosphonate anchors in the substrate pocket, and the crystal structures of *P. falciparum* DXR with fosmidomycin show the induced-fit closure of the enzyme around the inhibitor [1]. Fosmidomycin has shown antimalarial activity in humans but is not an approved antimalarial; its polarity and pharmacokinetics are the long-standing problem, and analogue programmes have tried to keep the metal-binding pharmacophore while improving exposure. Chloroquine is a classic antimalarial whose target is haem detoxification in the food vacuole, not DXR, which makes it a clean wrong-target control: a specific DXR protocol should score it poorly. A docking pipeline that reports new DXR leads owes a benchmark against fosmidomycin, against chloroquine, and against a negative control — and, first, proof that it retrieved ligands for the right enzyme.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark PfDXR ligands against fosmidomycin well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure stripped of its metal and cofactor; they cannot establish binding, enzyme inhibition, parasite killing, apicoplast exposure, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 28 December 2026 plus the computation below. Every reference was verified against its RCSB or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing the MEP pathway or fosmidomycin; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and identity audit — failed, leads discarded

The LeadForge pipeline was run on 28 December 2026 with target "Plasmodium falciparum 1-deoxy-D-xylulose 5-phosphate reductoisomerase (DXR)" and query compound fosmidomycin. UniProt resolved to O96693, *P. falciparum* (isolate HB3) DXR. The pipeline then selected ChEMBL target CHEMBL2074 — human maltase-glucoamylase, the same wrong-enzyme failure seen in this series' IleRS benchmark — so its 55 bioactivities and 26 ranked leads were discarded in full. A direct ChEMBL search found the correct target: CHEMBL4295619, "1-deoxy-D-xylulose 5-phosphate reductoisomerase, apicoplastic", *Plasmodium falciparum* (isolate 3D7), component Q8IKG4, with 72 recorded activities. Four leads with nanomolar recorded IC50 values against PfDXR/IspC were taken: CHEMBL4590343 (13 nM), CHEMBL4592986 (20 nM), CHEMBL1922604 (23 nM) and CHEMBL4447571 (32 nM). Those recorded values are ChEMBL assay records, not measurements made here, and their assay formats were not re-audited.

### 2.3 Benchmark re-dock with wrong-target control

Structure 3AU9 is *P. falciparum* DXR in quaternary complex with fosmidomycin at 1.9 Å [1]. HETATM audit: the file contains co-crystallised fosmidomycin (FOM) in both chains and NADPH cofactor (NDP) in both chains, plus metal ions. The grid centre (11.41, −15.31, 13.73) is the chain-A FOM centroid; the NADPH cofactor was excluded from centre selection — centring on NADPH would have benchmarked the cofactor site, not the fosmidomycin pocket. Compounds: the four correct-target leads above; fosmidomycin (PubChem CID 572), the investigational query drug and co-crystallised ligand; chloroquine (CID 2719), an antimalarial whose target is haem detoxification, included deliberately as wrong-target control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert. The receptor preparation used here keeps protein atoms only, so the catalytic metal ion and NADPH present in 3AU9 are absent from the docked receptor — a stated limitation that bears directly on fosmidomycin, whose binding is metal chelation plus phosphonate anchoring [1].

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise, and Vina does not model metal chelation, phosphonate charge interactions, or NADPH-coupled conformational closure. The receptor is one rigid, inhibitor-closed conformation. Apicoplast import, parasite-stage specificity, human off-targets, and the exposure problem that has limited fosmidomycin itself are all unmodelled. No binding, enzyme, parasite, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL4590343 | correct-target lead, recorded IC50 13 nM | −7.58 | 327.2 | 1.72 | none |
| CHEMBL4447571 | correct-target lead, recorded IC50 32 nM | −7.39 | 291.3 | 1.41 | none |
| CHEMBL4592986 | correct-target lead, recorded IC50 20 nM | −7.07 | 351.3 | 1.46 | none |
| Chloroquine | haem-detoxification antimalarial (wrong target) | −6.98 | 319.9 | 4.81 | none |
| Fosmidomycin | DXR inhibitor (query, co-crystallised) | −6.23 | 183.1 | −0.60 | none |
| Metformin | negative control | −5.50 | 129.2 | −1.24 | none |
| CHEMBL1922604 | correct-target lead, recorded IC50 23 nM | not docked (two fragments) | 219.1 | −3.84 | none |

Three readings are honest and one is not. First, the identity audit is again the result: without it, this paper would have reported human maltase-glucoamylase inhibitors as PfDXR leads. Second, the specificity test fails in the same direction as the IleRS benchmark: chloroquine, which does not target DXR, docks at −6.98, ahead of fosmidomycin itself (−6.23), the ligand whose experimental complex defines the grid, and within noise of the weakest lead. Chloroquine is larger and far more lipophilic (logP 4.81) than fosmidomycin (MW 183.1, logP −0.60), and Vina rewards buried hydrophobic surface while giving no credit for the metal chelation and phosphonate interactions that actually bind fosmidomycin — interactions this receptor preparation removed along with the metal and NADPH. Third, the three dockable leads (−7.07 to −7.58) sit ahead of chloroquine but within or near Vina noise of it, and their order does not track recorded potency cleanly (the 32 nM lead outscores the 20 nM lead). The dishonest reading would be "CHEMBL4590343 beats fosmidomycin by 1.35 kcal/mol and is therefore the better antimalarial." The recorded 13 nM IC50 is a reason to test that compound in a PfDXR assay; the docked margin over a small polar metal-chelating ligand, in a metal-free receptor, with a wrong-target drug in between, is not evidence of superiority. The honest claim template is: "CHEMBL4590343 docked ahead of fosmidomycin and chloroquine at 3AU9; PfDXR inhibition, parasite activity and exposure are untested here."

## 4. Discussion

The reframe is that fosmidomycin is close to a worst case for this protocol, and that is exactly why it is a good benchmark. Its potency comes from a hydroxamate–metal interaction and a charged phosphonate in a polar pocket; the protocol strips the metal, docks the neutralised structure into a rigid closed pocket, and scores mostly shape and hydrophobic contact. A small polar ligand starts with a structural handicap, and a large lipophilic wrong-target drug starts with an advantage. Any DXR lead claim from this protocol must therefore clear the chloroquine row, not just the fosmidomycin row, and should be reported with molecular weight and logP so the reader can see the handicap. The repeated wrong-enzyme selection (CHEMBL2074 for both IleRS and PfDXR targets in this series) is the second lesson: automated ChEMBL target resolution is failing silently for non-human targets, returning a human enzyme with plausible nanomolar leads. A component-and-organism identity gate would stop both runs at step one. The third lesson is chemical: one of four correct-target leads (CHEMBL1922604) could not be docked at all because its recorded structure has two fragments, a salt-form artefact that silently removes exactly the polar chemotypes this target favours.

Testable hypotheses: (i) in a single-format PfDXR assay with metal and NADPH present, the three dockable leads inhibit at nanomolar concentrations while chloroquine is inactive, reversing the docked specificity order; (ii) fosmidomycin's measured potency is far stronger than its docked rank implies, because metal chelation is restored in the assay; (iii) the leads kill *P. falciparum* in culture only if they reach the apicoplast, separating enzyme potency from parasite activity. An 8–12-week validation path for a university parasitology or biochemistry laboratory: weeks 1–3, establish a PfDXR NADPH-consumption assay with fosmidomycin and chloroquine controls; weeks 4–7, dose–response for the leads, including a salt-corrected CHEMBL1922604; weeks 8–10, parasite growth inhibition where facilities permit; weeks 11–12, write up with the wrong-enzyme failure, the wrong-target control and the metal-free receptor stated in the abstract. Only a lead that clears enzyme, parasite and exposure tests earns further work.

## 5. Limitations

1. The pipeline selected the wrong ChEMBL target (CHEMBL2074, human maltase-glucoamylase); its leads were discarded, but runs without a manual identity audit would not catch this.
2. The docked receptor lacks the catalytic metal and NADPH present in 3AU9; fosmidomycin's metal-chelating binding mode is not modelled.
3. A wrong-target antimalarial, chloroquine, outscored the co-crystallised ligand; target specificity of this protocol is not demonstrated.
4. One correct-target lead (CHEMBL1922604) could not be docked because its structure has two fragments; it is reported, not silently dropped.
5. Recorded ChEMBL IC50 values (13–32 nM) come from source assays whose formats were not re-audited here.
6. The correct ChEMBL target's component (Q8IKG4, isolate 3D7) differs from the pipeline's UniProt entry (O96693, isolate HB3).
7. Apicoplast exposure, parasite-stage activity and human safety cannot be inferred from docking; fosmidomycin itself is investigational, not approved.
8. Raw Vina scores favour large lipophilic molecules over small polar metal chelators; fosmidomycin (MW 183.1) is the clearest example in this table.
9. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, parasite killing, efficacy or safety.
10. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses the MEP pathway; that gap is named, not filled.

## 6. Conclusion

The pipeline retrieved ligands for the wrong enzyme, and the corrected benchmark still ranks chloroquine ahead of fosmidomycin at its own co-crystal site in a metal-free receptor. Those two failures are the yardstick every DXR claim from this protocol must clear. Docking is triage, not proof; the PfDXR assay, with metal, NADPH and controls, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational antimalarial reports to state the UniProt accession, ChEMBL target ID, organism and protein component side by side, to dock a wrong-target antimalarial control under the same protocol, and to declare when receptor preparation removes catalytic metals or cofactors that the reference drug engages. **Reversal condition:** if independent audits show identity, wrong-target-control and cofactor reporting are routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): malaria patients are harmed when wrong-enzyme leads and metal-blind docking margins divert scarce laboratory resources from real antimalarial candidates. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for malaria policy, and no classical authority addressed the MEP pathway). Honest identity and control reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Umeda T, Tanaka N, Kusakabe Y, Nakanishi M, Kitade Y, Nakamura KT. Molecular basis of fosmidomycin's action on the human malaria parasite Plasmodium falciparum. *Scientific Reports*. 2011;1:9. doi:10.1038/srep00009. PMID: 22355528. (Structures 3AU8/3AU9/3AUA; 3AU9 is the fosmidomycin complex, 1.9 Å.)
2. RCSB Protein Data Bank. 3AU9: Crystal structure of the quaternary complex of Plasmodium falciparum DXR with fosmidomycin (1.9 Å). Accessed 28 December 2026.
3. UniProt O96693 (*Plasmodium falciparum* DXR); ChEMBL target CHEMBL4295619 (component Q8IKG4) and wrongly selected CHEMBL2074 (human maltase-glucoamylase) — verified live 28 December 2026.
4. PubChem compound records: fosmidomycin CID 572; chloroquine CID 2719; metformin CID 4091. Accessed 28 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the wrong-target selection (CHEMBL2074) and the centre audit on chain-A FOM with NADPH exclusion in 3AU9, are retained in the project workspace (`hidden_files/dock-HP-293-2026-12-28.json`, `health-papers-agent/extra-HP-293.json`) and are available from the author on request. No new experimental data were generated.
