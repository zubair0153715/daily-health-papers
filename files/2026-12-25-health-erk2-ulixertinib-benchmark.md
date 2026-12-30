# A MEK Inhibitor Scores Near the Top at ERK2: Ulixertinib, SCH772984, Ravoxertinib and Pipeline Leads Within Noise at MAPK1/ERK2 (8AOJ)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 25 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Mitogen-activated protein kinase 1 (MAPK1/ERK2) is the terminal kinase of the RAS–RAF–MEK–ERK cascade. Ulixertinib (BVD-523), a reversible ATP-competitive ERK1/2 inhibitor, is investigational; no ERK1/2 inhibitor is FDA-approved. We asked whether a standard automated docking pipeline can benchmark ERK2 ligands against ulixertinib. Identity audit passed: UniProt P28482 (human MAPK1/ERK2, not ERK1/MAPK3), ChEMBL CHEMBL4040 (single-protein component P28482), and PDB 8AOJ (1.12 Å), ERK2 in complex with the covalent inhibitor N8L, with sulfate, ethylene glycol, DMSO and the modified residue CME excluded from centre selection. Docking gave SCH772984 −9.38 kcal/mol, pipeline lead CHEMBL4113751 −8.96, trametinib −8.94, CHEMBL3905175 −8.66, ravoxertinib −8.52, CHEMBL3928081 −8.06, CHEMBL4107676 −8.02, ulixertinib −7.42 and −7.31 in duplicate, and metformin −4.12 as negative control. Trametinib is a MEK1/2 inhibitor, the wrong node of the cascade, yet it scores second-best among named drugs and 1.5 kcal/mol ahead of ulixertinib. All ERK-inhibitor and lead scores therefore sit within or near Vina's ±1–2 kcal/mol noise, and the table cannot rank potency, ERK1-versus-ERK2 selectivity, or clinical value. The next step is a single-format ERK2 kinase assay with a MEK counter-screen, not a larger screen. The claim would be refuted if such an assay showed the docked order reproduced experimentally, with trametinib inactive at ERK2 and ulixertinib the weakest ERK inhibitor tested, reversing the specificity failure reported here.

**Keywords:** MAPK1; ERK2; ulixertinib; SCH772984; ravoxertinib; trametinib; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

The RAS–RAF–MEK–ERK (MAPK) cascade transmits growth signals, and its terminal kinases ERK1 (MAPK3) and ERK2 (MAPK1) phosphorylate transcription factors and other substrates that drive cell growth, survival and differentiation. Mutations at several nodes of this cascade drive cancers, and resistance to RAF and MEK inhibitors is a recognised clinical problem. Direct ERK1/2 inhibition is therefore an attractive strategy: blocking the terminal node could, in principle, work downstream of upstream resistance. Ulixertinib (BVD-523) was the first ERK1/2 inhibitor to enter clinical trials; in a phase I dose-escalation and expansion study in MAPK-mutant advanced solid tumours, 135 patients were enrolled, the recommended phase II dose was 600 mg twice daily, partial responses were seen in a minority of evaluable patients, and diarrhoea, fatigue, nausea and acneiform dermatitis were common [1]. Ulixertinib remains investigational, and a 2025 medicinal-chemistry review states plainly that no ERK inhibitor has yet been FDA-approved [2]. Other ERK1/2 inhibitors, including SCH772984 [3] and ravoxertinib (GDC-0994) [4], are likewise preclinical or early-clinical tools, not approved drugs. Trametinib, by contrast, is an approved MEK1/2 inhibitor acting one node upstream of ERK2. A docking pipeline that reports a new ERK2 lead owes a comparison against these compounds under one protocol — including a wrong-node control that should score poorly if the protocol has any specificity.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark ERK2 ligands against ulixertinib well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, kinase inhibition, selectivity, efficacy, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 25 December 2026 plus the computation below. Every reference was verified against its Europe PMC or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing MAP kinases or cancer signalling; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 25 December 2026 with target "Mitogen-activated protein kinase 1 (MAPK1/ERK2)" and query compound ulixertinib (PubChem CID 11719003). Identity audit passed at every step. UniProt resolved to P28482, human mitogen-activated protein kinase 1 (gene MAPK1, 360 residues) — ERK2, not ERK1/MAPK3 (P27361). ChEMBL target CHEMBL4040 was verified live as the single-protein target "Mitogen-activated protein kinase 1", *Homo sapiens*, with sole component P28482; the ERK1/ERK2 protein-family target was not used. Fifty-two bioactivities were retrieved and 26 leads ranked; the top distinct leads were CHEMBL3905175 (similarity 0.391), CHEMBL4107676 (0.356), CHEMBL3928081 (0.323) and CHEMBL4113751 (0.302), all ChEMBL-recorded ERK2 actives whose recorded assay values were not relied upon here. Pipeline docking selected PDB 8AOJ and succeeded for every ligand; no receptor-preparation failure occurred.

### 2.3 Benchmark re-dock with class and wrong-node controls

Structure 8AOJ is human ERK2 (MAPK1, UniProt P28482) in complex with a specific covalent inhibitor, ligand N8L, at 1.12 Å resolution [5]. HETATM audit: N8L (chain A, residue 407) is the drug site and defines the grid centre (9.14, 10.33, 43.26); the file also contains sulfate ions, ethylene glycol, DMSO, waters, and CME at residue 161, a modified cysteine residue, all excluded from centre selection. Compounds: ulixertinib (query, docked twice); the four pipeline leads above; SCH772984 (CID 24866313) and ravoxertinib (CID 71727581), investigational ERK1/2 inhibitors [3,4]; trametinib (CID 11707110), an approved MEK1/2 inhibitor included deliberately as a wrong-node control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise; ulixertinib's duplicate scores (−7.42, −7.31) show tight run-to-run reproducibility, which is not the same as accuracy. The receptor is one rigid conformation crystallised with a covalent inhibitor, so the pocket shape may favour covalent-inhibitor-like poses and penalise reversible inhibitors such as ulixertinib [1,2]; the covalent bond itself, phosphorylation state, ATP competition, ERK1 selectivity, feedback reactivation of the cascade, and cellular activity are all unmodelled. No binding, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| SCH772984 | investigational ERK1/2 inhibitor | −9.38 | 587.7 | 3.69 | none |
| CHEMBL4113751 | pipeline lead, similarity 0.302 | −8.96 | 513.5 | 4.97 | none |
| Trametinib | approved MEK1/2 inhibitor (wrong node) | −8.94 | 615.4 | 3.94 | none |
| CHEMBL3905175 | pipeline lead, similarity 0.391 | −8.66 | 479.9 | 4.30 | none |
| Ravoxertinib | investigational ERK1/2 inhibitor | −8.52 | 440.9 | 3.16 | none |
| CHEMBL3928081 | pipeline lead, similarity 0.323 | −8.06 | 470.0 | 3.84 | none |
| CHEMBL4107676 | pipeline lead, similarity 0.356 | −8.02 | 464.9 | 3.95 | none |
| Ulixertinib | investigational ERK1/2 inhibitor (query, twice) | −7.42 / −7.31 | 433.3 | 4.67 | none |
| Metformin | negative control | −4.12 | 129.2 | −1.24 | none |

The headline is the wrong-node control. Trametinib, whose pharmacology is MEK1/2 inhibition one step upstream, docks at ERK2 at −8.94 kcal/mol — essentially tied with the best pipeline lead, ahead of ravoxertinib, and about 1.5 kcal/mol ahead of ulixertinib, the compound with actual phase I evidence of ERK inhibition in patients [1]. A protocol that cannot separate a MEK inhibitor from ERK inhibitors at the ERK2 pocket has no demonstrated specificity in this table, whatever it says about individual leads. Size is part of the explanation: trametinib (MW 615.4) and SCH772984 (MW 587.7) are the largest molecules docked, and Vina scores reward buried hydrophobic surface; ulixertinib (MW 433.3) is among the smallest ERK inhibitors in the table. On the ±1–2 kcal/mol yardstick, SCH772984, both top leads, trametinib, ravoxertinib and the remaining leads are indistinguishable from each other, and ulixertinib's apparent deficit is at the edge of noise, not a potency ranking. What docking does show is coarse separation from the small negative control metformin (−4.12), as expected from size alone. The honest claim template is: "CHEMBL4113751 and CHEMBL3905175 docked within noise of SCH772984, ravoxertinib and a MEK inhibitor at 8AOJ; ERK2 inhibition and selectivity are untested."

## 4. Discussion

The reframe is that this benchmark's most useful row is its control, not its lead. Series papers usually warn that Vina noise is ±1–2 kcal/mol; here a drug aimed at a different kinase lands near the top of the table, which converts that warning into a demonstrated specificity failure for this protocol at this structure. Two correctable choices contribute. First, 8AOJ was crystallised with a covalent inhibitor [5]; a rigid pocket shaped by that ligand is a biased host for reversible ATP-competitive inhibitors such as ulixertinib and ravoxertinib [1,2,4]. Second, raw Vina scores favour large lipophilic molecules, so any lead claim should be reported alongside molecular weight, or as a size-normalised efficiency, before the word "better" is used. Neither correction rescues a ranking claim on its own: the ERK inhibitors and leads span −7.31 to −9.38 kcal/mol, a range comparable to the noise band, and none of them is an approved drug whose clinical performance could anchor the scale [2]. The pipeline leads are genuine ulixertinib-like chemotypes and ChEMBL-recorded actives, which is a reason to test them in a kinase assay, not a reason to call them candidates.

Testable hypotheses: (i) in a single-format ERK2 kinase assay, ulixertinib, SCH772984 and ravoxertinib inhibit ERK2 while trametinib does not at matched concentrations, reversing the docked specificity order; (ii) CHEMBL4113751 and CHEMBL3905175 inhibit ERK2 no more potently than ulixertinib once size is accounted for; (iii) re-docking into a reversible-inhibitor ERK2 structure, rather than the covalent-inhibitor structure 8AOJ, moves ulixertinib up the table relative to trametinib. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish an ERK2 kinase assay with ulixertinib and SCH772984 controls; weeks 4–7, dose–response for the two top leads and ravoxertinib; weeks 8–10, MEK1/2 and ERK1 counter-screens including trametinib; weeks 11–12, write up with the wrong-node control stated in the abstract. Only a selective ERK2 inhibitor earns further work.

## 5. Limitations

1. One rigid ERK2 conformation (8AOJ, 1.12 Å) crystallised with a covalent inhibitor; pocket bias against reversible inhibitors is likely and unquantified.
2. A MEK1/2 inhibitor scored near the top at ERK2; specificity of this protocol at this structure is not demonstrated.
3. Raw Vina scores favour large molecules; no size normalisation was applied, and the two largest compounds top the table.
4. ERK1-versus-ERK2 selectivity, ATP competition, phosphorylation state and cascade feedback cannot be inferred from docking.
5. Ulixertinib, SCH772984 and ravoxertinib are investigational; no approved ERK1/2 inhibitor exists to anchor the scale [2].
6. Pipeline leads are ChEMBL-recorded actives of unverified purity and prior art; their recorded assay values were not relied upon.
7. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, selectivity, efficacy or safety.
8. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses MAPK signalling; that gap is named, not filled.

## 6. Conclusion

At an audited ERK2 centre, with class and wrong-node controls in the table, ERK inhibitors, pipeline leads and a MEK inhibitor all dock within or near noise of each other, and the MEK inhibitor beats the clinically tested ERK inhibitor. That control row is the yardstick every claim from this protocol must clear. Docking is triage, not proof; the kinase assay, with its counter-screen, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to include a wrong-node or off-target control drug docked under the same protocol, to report molecular weight beside every docking score, and to state the control's score next to any lead claim, so that a lead which cannot beat a drug aimed at a different target cannot be presented as specific. **Reversal condition:** if independent audits show off-target controls and size reporting are routine, the requirement can be retired. The principle is *hifz al-'aql* (protection of intellect) alongside *hifz al-nafs* (protection of life): patients with MAPK-mutant cancers, for whom ulixertinib's phase I benefit was real but partial and bought with substantial toxicity [1], are harmed by inflated specificity claims that divert scarce trial and laboratory resources. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for oncology policy, and no classical authority addressed MAPK signalling). Honest control reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Sullivan RJ, Infante JR, Janku F, et al. First-in-class ERK1/2 inhibitor ulixertinib (BVD-523) in patients with MAPK mutant advanced solid tumors: results of a phase I dose-escalation and expansion study. *Cancer Discovery*. 2018. doi:10.1158/2159-8290.CD-17-1119. PMID: 29247021.
2. Sah VK, Singh AK, Kumar A, et al. Advances in ERK1/2 inhibition: a medicinal chemistry perspective on structure and regulation. *Journal of Enzyme Inhibition and Medicinal Chemistry*. 2025. doi:10.1080/14756366.2025.2555510. PMID: 40928301.
3. Wong DJ, Robert L, Atefi MS, et al. Antitumor activity of the ERK inhibitor SCH772984 against BRAF mutant, NRAS mutant and wild-type melanoma. *Molecular Cancer*. 2014. doi:10.1186/1476-4598-13-194. PMID: 25142146.
4. Blake JF, Burkard M, Chan J, et al. Discovery of (S)-1-(1-(4-chloro-3-fluorophenyl)-2-hydroxyethyl)-4-(2-((1-methyl-1H-pyrazol-5-yl)amino)pyrimidin-4-yl)pyridin-2(1H)-one (GDC-0994), an extracellular signal-regulated kinase 1/2 (ERK1/2) inhibitor in early clinical development. *Journal of Medicinal Chemistry*. 2016. doi:10.1021/acs.jmedchem.6b00389. PMID: 27227380.
5. RCSB Protein Data Bank. 8AOJ: Specific covalent inhibitor of ERK2 (1.12 Å), mitogen-activated protein kinase 1, UniProt P28482. Accessed 25 December 2026.
6. UniProt P28482 (human mitogen-activated protein kinase 1, MAPK1/ERK2); ChEMBL target CHEMBL4040 (single-protein component P28482) — verified live 25 December 2026.
7. PubChem compound records: ulixertinib CID 11719003; SCH772984 CID 24866313; ravoxertinib CID 71727581; trametinib CID 11707110; metformin CID 4091. Accessed 25 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on N8L with sulfate, ethylene glycol, DMSO and modified-residue exclusion, are retained in the project workspace (`hidden_files/dock-HP-254-2026-12-25.json`, `dock-HP-254-2026-12-25-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
