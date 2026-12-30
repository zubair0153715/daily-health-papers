# The Covalent Bond and the Fat Droplet Are Both Invisible: Orlistat, Cetilistat and a Wrong-Enzyme Control at Pancreatic Lipase (1LPB)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 26 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Pancreatic lipase (PNLIP) hydrolyses dietary triglyceride at the fat–water interface, and its covalent beta-lactone inhibitor orlistat is approved for obesity. We asked whether a standard automated docking pipeline can benchmark PNLIP ligands against orlistat. Identity audit passed: UniProt P16233 (human PNLIP), ChEMBL CHEMBL1812 (single-protein component P16233); the pipeline's top lead, CHEMBL175247 at similarity 1.0, is orlistat itself. The benchmark used PDB 1LPB, the 2.46 Å structure of human pancreatic lipase with pig colipase inhibited by a C11 alkyl phosphonate (MUP), centred on MUP with detergent (BOG) groups excluded. Docking gave cetilistat −7.17 kcal/mol, pipeline lead CHEMBL4860907 −7.17, orlistat −7.03, −7.00, −6.96 and −6.87 across four docks of the same molecule, acarbose −6.65, and metformin −5.23 as negative control. Acarbose is an alpha-glucosidase inhibitor, the wrong digestive enzyme, yet it docks within about 0.4 kcal/mol of orlistat. All lipase-inhibitor, lead and wrong-enzyme scores sit within Vina's ±1–2 kcal/mol noise, and the score models neither orlistat's covalent reaction with the catalytic serine nor the interfacial activation by colipase and bile-salt micelles that governs real lipolysis. The claim would be refuted if a tributyrin or triolein emulsion lipase assay, with colipase and bile salts present, reproduced the docked order with acarbose inactive and orlistat clearly separated from cetilistat.

**Keywords:** PNLIP; pancreatic lipase; orlistat; cetilistat; acarbose; colipase; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

Dietary triglyceride is hydrolysed in the duodenum mainly by pancreatic lipase, an enzyme that works not in free solution but at the surface of fat droplets, where bile salts coat the interface and the cofactor colipase anchors the lipase and opens its lid domain. Orlistat exploits this step: its beta-lactone ring reacts covalently with the catalytic serine of gastric and pancreatic lipases, blocking triglyceride hydrolysis so that a fraction of dietary fat passes unabsorbed. In a 2-year randomised controlled trial, orlistat with diet produced greater weight loss and improved several cardiovascular risk factors versus placebo in obese subjects [1]. Cetilistat is a later lipase inhibitor developed for obesity, reviewed as a better-tolerated member of the class and approved in Japan [2]. Acarbose, by contrast, inhibits intestinal alpha-glucosidases and has no intended lipase activity; it is included here as a wrong-enzyme control from the same gut compartment. A docking pipeline that reports a new PNLIP lead owes a comparison against these compounds under one protocol — including the control that should score poorly if the protocol has any enzyme specificity.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised inhibitor site — can benchmark PNLIP ligands against orlistat well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, covalent reaction, interfacial inhibition, weight loss, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 26 December 2026 plus the computation below. Every reference was verified against its Europe PMC, RCSB or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing pancreatic lipase or anti-obesity pharmacology; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 26 December 2026 with target "Pancreatic lipase (PNLIP)" and query compound orlistat (PubChem CID 3034010). Identity audit passed. UniProt resolved to P16233, human pancreatic triacylglycerol lipase (gene PNLIP). ChEMBL target CHEMBL1812 was verified live as the single-protein target "Pancreatic triacylglycerol lipase", *Homo sapiens*, with sole component P16233. Thirty-seven bioactivities were retrieved and 26 leads ranked. The top-ranked lead, CHEMBL175247, has similarity 1.0 to the query and the identical molecular formula (C29H53NO5): it is orlistat itself, returned as its own lead, a deduplication failure that is reported rather than hidden. The next distinct lead was CHEMBL4860907 (similarity 0.507), a ChEMBL-recorded active whose recorded assay value was not relied upon here. The full pipeline docking phase stalled in structure search and was killed; the pipeline was re-run in pipeline-only mode (steps 1–6) and docking was done separately at the audited centre below.

### 2.3 Benchmark re-dock with class and wrong-enzyme controls

Structure 1LPB is the 2.46 Å X-ray structure of human pancreatic lipase in complex with pig colipase, inhibited by a C11 alkyl phosphonate [3]. HETATM audit: MUP (chain B, residue 901), the phosphonate inhibitor covalently occupying the active site, defines the grid centre (9.82, 23.49, 50.87); the file also contains five BOG detergent groups and a calcium ion, all excluded from centre selection — a centre placed on detergent would have benchmarked a micelle, not the enzyme. Compounds: orlistat (query; docked four times in total across pipeline, self-lead and duplicate entries, all the same molecule); lead CHEMBL4860907; cetilistat (CID 9952916), a lipase inhibitor approved in Japan [2]; acarbose (CID 9811704), an alpha-glucosidase inhibitor included deliberately as wrong-enzyme control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert. Orlistat (logP 6.88), cetilistat (7.36) and the lead (8.04) each carry one Lipinski violation for lipophilicity, expected for drugs that must partition into dietary fat.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise; orlistat's four scores (−7.03, −7.00, −6.96, −6.87) span 0.16 kcal/mol, showing reproducibility, not accuracy. Three features of real lipase inhibition are absent from the model. First, orlistat and the MUP phosphonate in the structure are covalent inhibitors; Vina scores only non-covalent fit, so the reaction that makes orlistat potent and long-lived contributes nothing to its score. Second, pancreatic lipase is interfacially activated: the lid opens at a fat–water interface, colipase anchors the complex against bile-salt displacement, and substrate arrives as an emulsion, none of which a rigid structure in a cubic box represents [3]. Third, the colipase in 1LPB is pig, not human, and the detergent molecules in the file are crystallisation artefacts, not a bile-salt micelle. Gastric lipase and carboxyl ester lipase selectivity, fat-malabsorption efficacy, and gastrointestinal tolerability are likewise unmodelled. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| Cetilistat | lipase inhibitor (approved in Japan) | −7.17 | 401.6 | 7.36 | none |
| CHEMBL4860907 | pipeline lead, similarity 0.507 | −7.17 | 488.7 | 8.04 | none |
| Orlistat | approved lipase inhibitor (same molecule, four docks) | −7.03 / −7.00 / −6.96 / −6.87 | 495.8 | 6.88 | none |
| Acarbose | alpha-glucosidase inhibitor (wrong enzyme) | −6.65 | 645.6 | −8.72 | none |
| Metformin | negative control | −5.23 | 129.2 | −1.24 | none |

The headline is the wrong-enzyme control. Acarbose, a hydrophilic pseudo-tetrasaccharide (logP −8.72) aimed at brush-border alpha-glucosidases, docks into the lipase active site at −6.65 kcal/mol — within about 0.4 kcal/mol of orlistat's mean score and far inside the noise band. A protocol that cannot separate a carbohydrate-enzyme inhibitor from the approved covalent lipase inhibitor, in a pocket evolved to bind fat, has no demonstrated enzyme specificity in this table. The rest of the table is equally flat: cetilistat and the pipeline lead tie at −7.17, orlistat follows within 0.14–0.30 kcal/mol, and every one of these differences is an order of magnitude below the ±1–2 kcal/mol yardstick. Orlistat's unremarkable score is itself informative: stripped of its covalent bond formation, the drug is a greasy beta-lactone that fits a greasy pocket about as well as any other greasy molecule, including the lead at logP 8.04. What docking does show is coarse separation from the small negative control metformin (−5.23), as expected from size alone. The honest claim template is: "CHEMBL4860907 docked within noise of cetilistat, orlistat and an alpha-glucosidase inhibitor at 1LPB; lipase inhibition, covalency and interfacial activity are untested."

## 4. Discussion

The reframe is that pancreatic lipase is close to a worst case for naive docking benchmarks, and the table shows why. The therapeutic mechanism is covalent, interfacial and emulsion-based; the model is non-covalent, rigid and aqueous-box-based. Every term that distinguishes orlistat from an arbitrary lipophilic molecule — beta-lactone reactivity toward the catalytic serine, partitioning into the fat droplet, persistence at the bile-salt-coated interface with colipase — is missing, while every term the model does contain, chiefly buried hydrophobic surface, is shared with the lead, cetilistat and, through sheer size and hydrogen-bond count, even acarbose. Two correctable pipeline choices also deserve naming. The lead list returned the query drug as its own top lead at similarity 1.0, which would have been reported as a "top hit" by any workflow that does not deduplicate against the query; and the structure file's detergent groups were a live centre-selection hazard that the audit, not the pipeline, excluded. Neither correction rescues a ranking claim: the scores span −6.65 to −7.17 kcal/mol across approved drug, class member, lead and wrong-enzyme control, a range smaller than the noise in a single score. The lead is a genuine orlistat-like chemotype and a ChEMBL-recorded active, which is a reason to test it in an emulsion assay, not a reason to call it a candidate.

Testable hypotheses: (i) in a triolein-emulsion lipase assay with colipase and bile salts, orlistat and cetilistat inhibit lipolysis while acarbose does not at matched concentrations, reversing the near-tie in the docked table; (ii) CHEMBL4860907 inhibits no more potently than orlistat once interfacial partitioning is present, whatever its aqueous-box score; (iii) pre-incubation time-dependence separates covalent orlistat from any reversible lead, a dimension docking cannot see. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish a tributyrin or triolein emulsion assay with orlistat and acarbose controls; weeks 4–7, dose–response for the lead and cetilistat with and without colipase and bile salts; weeks 8–10, pre-incubation and dilution tests for covalency, plus a gastric-lipase counter-screen; weeks 11–12, write up with the wrong-enzyme control stated in the abstract. Only an interfacial inhibitor earns further work.

## 5. Limitations

1. One rigid structure (1LPB, 2.46 Å) with pig colipase and detergent artefacts; the fat–water interface, bile-salt micelles and lid dynamics are unmodelled.
2. Orlistat is a covalent inhibitor; Vina scores non-covalent fit only, so the bond that drives potency contributes nothing to its score.
3. An alpha-glucosidase inhibitor scored within about 0.4 kcal/mol of orlistat; enzyme specificity of this protocol is not demonstrated.
4. The pipeline returned orlistat as its own top lead (CHEMBL175247, similarity 1.0); deduplication against the query is not automatic.
5. All lipase inhibitors and the lead are highly lipophilic (logP 6.88–8.04, one Lipinski violation each); scores partly measure greasiness, not recognition.
6. The pipeline lead is a ChEMBL-recorded active of unverified purity and prior art; its recorded assay value was not relied upon.
7. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, covalency, efficacy or safety.
8. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses pancreatic lipase; that gap is named, not filled.

## 6. Conclusion

At an audited lipase centre, the approved covalent inhibitor, a class member, a pipeline lead and a wrong-enzyme control all dock within noise of each other, because the covalent bond and the fat droplet that define the pharmacology are absent from the model. That control pattern is the yardstick every claim from this protocol must clear. Docking is triage, not proof; the emulsion assay, with colipase and bile salts present, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to deduplicate lead lists against the query drug, to dock a wrong-enzyme control from the same physiological compartment under the same protocol, and to state explicitly when the reference drug is covalent or interfacially activated, so that a non-covalent aqueous-box score is never presented as comparable potency. **Reversal condition:** if independent audits show query deduplication and wrong-enzyme controls are routine, the requirement can be retired. The principle is *hifz al-'aql* (protection of intellect) alongside *hifz al-nafs* (protection of life): patients with obesity, for whom orlistat's 2-year trial benefit was real but modest and bought with gastrointestinal effects [1], are harmed by inflated lead claims that divert scarce laboratory resources. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for obesity policy, and no classical authority addressed pancreatic lipase). Honest control reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Davidson MH, Hauptman J, DiGirolamo M, Foreyt JP, Halsted CH, Heber D, et al. Weight control and risk factor reduction in obese subjects treated for 2 years with orlistat: a randomized controlled trial. *JAMA*. 1999. doi:10.1001/jama.281.3.235. PMID: 9918478.
2. Gras J. Cetilistat for the treatment of obesity. *Drugs of Today*. 2013. doi:10.1358/dot.2013.49.12.2099318. PMID: 24524093.
3. Egloff MP, Marguet F, Buono G, Verger R, Cambillau C, van Tilbeurgh H. The 2.46 Å resolution structure of the pancreatic lipase-colipase complex inhibited by a C11 alkyl phosphonate. *Biochemistry*. 1995. doi:10.1021/bi00009a003. PMID: 7893686.
4. RCSB Protein Data Bank. 1LPB: human pancreatic lipase–pig colipase complex inhibited by a C11 alkyl phosphonate (2.46 Å). Accessed 26 December 2026.
5. UniProt P16233 (human pancreatic triacylglycerol lipase, PNLIP); ChEMBL target CHEMBL1812 (single-protein component P16233) — verified live 26 December 2026.
6. PubChem compound records: orlistat CID 3034010; cetilistat CID 9952916; acarbose CID 9811704; metformin CID 4091. Accessed 26 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on the MUP phosphonate with BOG detergent exclusion in 1LPB, are retained in the project workspace (`hidden_files/dock-HP-295-2026-12-26.json`, `dock-HP-295-2026-12-26-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
