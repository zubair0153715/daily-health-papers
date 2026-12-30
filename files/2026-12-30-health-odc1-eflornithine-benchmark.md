# The Negative Control Outscores the Leads: Eflornithine and Pipeline Leads at Ornithine Decarboxylase (7S3F)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 30 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Ornithine decarboxylase (ODC1) is the rate-limiting enzyme of polyamine synthesis; its irreversible inhibitor eflornithine (DFMO) is used in African trypanosomiasis and is now approved as oral maintenance therapy for high-risk neuroblastoma. We asked whether a standard automated docking pipeline can benchmark ODC1 ligands against eflornithine. Identity audit passed: UniProt P11926 (human ornithine decarboxylase), ChEMBL CHEMBL1869 (ornithine decarboxylase, single protein). The benchmark used PDB 7S3F, the 2.49 Å human ODC complex with pyridoxal phosphate and the inhibitor 1-amino-oxy-3-aminopropane (APA), centred on APA (XAP, chain A), with the PLP cofactor excluded from centre selection; a first-choice structure, 2OO0, failed receptor preparation and is reported as such. Docking gave eflornithine −5.89, pipeline leads CHEMBL6133966 −5.01, CHEMBL2261742 −4.97 and CHEMBL281021 −4.45 kcal/mol, one lead (CHEMBL6164810) undockable, and metformin −5.29 as negative control — ahead of every lead. In this small, polar, cofactor-dependent site, Vina scores do not separate recorded nanomolar inhibitors from the negative control, and they cannot capture eflornithine's irreversible mechanism. The claim would be refuted if a single-format ODC1 enzyme assay reproduced the docked order, with metformin inhibiting more strongly than the recorded leads.

**Keywords:** ornithine decarboxylase; ODC1; eflornithine; DFMO; neuroblastoma; trypanosomiasis; molecular docking; benchmark

---

## 1. Introduction

Ornithine decarboxylase catalyses the conversion of ornithine to putrescine, the rate-limiting step in polyamine synthesis, and polyamine supply is a growth requirement that cancer cells exploit [1,2]. Eflornithine (alpha-difluoromethylornithine, DFMO) is a mechanism-based irreversible inhibitor of this enzyme: the enzyme's own pyridoxal-phosphate chemistry activates it, and the resulting species inactivates the enzyme covalently. It has a long clinical history in African trypanosomiasis, where the parasite enzyme is the target, and it has recently been approved by the US FDA as the first oral maintenance therapy for high-risk neuroblastoma [3,4]. The human enzyme's inhibition by 1-amino-oxy-3-aminopropane (APA), an aminooxy analogue that engages the PLP cofactor, has been characterised structurally in both human and Leishmania enzymes and again in a later human ODC structure [1,2]. This is therefore a hard benchmark case by design: the reference drug works irreversibly through cofactor chemistry, the known inhibitors are small and polar, and the binding site is built around PLP. A docking pipeline that reports a clean ranking here should be distrusted until it shows its controls.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark ornithine decarboxylase ligands against eflornithine well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one PLP-bound conformation; they cannot establish enzyme inhibition, irreversible inactivation, polyamine depletion, antitumour or antiparasitic effect, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 30 December 2026 plus the computation below. Every reference was verified against its PubMed or RCSB record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing ornithine decarboxylase or polyamine synthesis; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 30 December 2026 with target "Ornithine decarboxylase 1 (ODC1)" and query compound eflornithine (PubChem CID 3009). Identity audit passed. UniProt resolved to P11926, human ornithine decarboxylase. ChEMBL target CHEMBL1869 was verified live as the single-protein target "Ornithine decarboxylase", *Homo sapiens*. Twenty-five bioactivities were retrieved and 25 leads ranked. The top leads were CHEMBL2261742 (similarity to eflornithine 0.314, ChEMBL-recorded Kd 500 nM), CHEMBL281021 (0.194, IC50 40 nM; its structure is APA itself, the co-crystallised inhibitor class), CHEMBL6164810 (0.091, IC50 50 nM; supplied as a dihydrochloride salt) and CHEMBL6133966 (0.068, IC50 180 nM). Those recorded values are ChEMBL assay records, not measurements made here, and their assay formats were not re-audited. The pipeline's own docking at PDB 7S3G (1.66 Å, citrate complex) gave eflornithine −5.20, CHEMBL2261742 −5.19, CHEMBL6133966 −4.91 and CHEMBL281021 −4.17 kcal/mol, with CHEMBL6164810 failing there as well.

### 2.3 Benchmark re-dock with controls

The first-choice benchmark structure, 2OO0 (1.90 Å human ODC with APA), failed receptor preparation in the docking toolchain ("pdb parse failed" for every compound); that failure is reported, not hidden, and no scores from 2OO0 are used. The benchmark therefore used 7S3F, human ODC in complex with PLP and APA at 2.49 Å [2]. HETATM audit: the file contains PLP cofactor (chains A and B) and APA (XAP, chains A and B); PLP was excluded from centre selection. The grid centre (2.01, 21.39, 50.20) is the chain-A XAP centroid. Compounds: the four pipeline leads above; eflornithine (CID 3009) as reference; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert. Docking is non-covalent and does not model PLP chemistry or irreversible inactivation.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise, which is large relative to every gap in this table. The receptor is one PLP-bound conformation; the preparation does not model the PLP–inhibitor covalent chemistry that APA and eflornithine both exploit, nor antizyme regulation, polyamine transport, or the difference between human and trypanosome enzymes. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| Eflornithine | irreversible reference inhibitor | −5.89 | 182.2 | −0.23 | none |
| Metformin | negative control | −5.29 | 129.2 | −1.24 | none |
| CHEMBL6133966 | pipeline lead, similarity 0.068, recorded IC50 180 nM | −5.01 | 130.2 | −0.12 | none |
| CHEMBL2261742 | pipeline lead, similarity 0.314, recorded Kd 500 nM | −4.97 | 147.2 | −1.36 | none |
| CHEMBL281021 | pipeline lead (APA itself), recorded IC50 40 nM | −4.45 | 90.1 | −0.77 | none |
| CHEMBL6164810 | pipeline lead, recorded IC50 50 nM | undockable | 207.1 | 0.42 | none |

Three readings are honest and one is not. First, the negative control beats every lead: metformin at −5.29 sits ahead of three recorded nanomolar inhibitors, which means this protocol, at this site, has no discriminating power for lead ranking. Second, eflornithine does score best (−5.89), but its margin over metformin (0.60 kcal/mol) is inside Vina noise, and its real potency is kinetic and irreversible, not an equilibrium score. Third, one lead could not be docked at all, in either structure tried; an undockable entry is a data point about input preparation (a salt form), not about activity, and it must be reported rather than silently dropped. The dishonest reading would be "CHEMBL6133966 is the best new ODC1 lead at −5.01." The honest claim template is: "At the audited 7S3F site, recorded ODC1 inhibitors did not separate from the negative control, so this docking protocol cannot prioritise ODC1 leads; enzyme inhibition remains a laboratory measurement."

## 4. Discussion

The reframe is that ODC1 exposes a class of targets where standard docking benchmarks should be expected to fail, and recognising the class is the contribution. The site is small, polar and organised around a reactive cofactor; the known inhibitors are tiny aminooxy and amino-acid-like molecules whose potency comes from PLP chemistry that a non-covalent scoring function cannot see; and a generic polar molecule such as metformin can collect enough hydrogen bonds to outscore them. The same pattern appeared at the pipeline's own structure (7S3G), so this is not one bad structure. Two correctable choices follow. First, benchmark reports should include the negative control in the headline table and state plainly when it outscores the leads — that single line prevents a meaningless ranking from entering the literature. Second, for cofactor-reactive targets, the honest computational options are covalent docking, quantum-mechanical treatment of the PLP step, or no docking claim at all; a standard Vina table is the one option that misleads. ODC1 drug development is limited by polyamine transport compensation, antizyme feedback and host toxicity, none of which is visible here in any case.

Testable hypotheses: (i) in a single-format human ODC1 enzyme assay, APA and the recorded leads inhibit in the nanomolar-to-micromolar range while metformin shows no inhibition at the highest soluble concentration, reversing the docked order; (ii) eflornithine inhibition is time-dependent and survives dilution, confirming irreversibility that docking cannot rank; (iii) covalent docking against the PLP site separates the aminooxy leads from metformin where non-covalent docking did not. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish an ODC activity assay with eflornithine and APA controls; weeks 4–7, dose–response for the leads and the metformin predicted negative; weeks 8–10, time-dependence and dilution checks for irreversibility; weeks 11–12, write up with the negative-control result in the abstract. Only a compound with measured, mechanism-consistent inhibition earns further work.

## 5. Limitations

1. One PLP-bound human ODC conformation (7S3F, 2.49 Å); the first-choice structure (2OO0) failed preparation and contributed no scores.
2. The negative control outscored every lead; the protocol has no ranking power at this site.
3. Eflornithine and APA act through PLP chemistry and irreversible or covalent steps that non-covalent docking cannot model.
4. All score gaps are inside Vina ±1–2 kcal/mol noise.
5. One lead (CHEMBL6164810, a salt form) was undockable in both structures tried.
6. Recorded ChEMBL values (40–500 nM) come from source assays whose formats were not re-audited here.
7. Antizyme regulation, polyamine transport, species differences and toxicity cannot be inferred from docking.
8. No laboratory data of any kind were generated; nothing here is evidence of enzyme inhibition, efficacy or safety.
9. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses ornithine decarboxylase; that gap is named, not filled.

## 6. Conclusion

At an audited ODC1 centre, the negative control outscored every recorded lead and eflornithine's margin was inside noise, because this cofactor-reactive site defeats non-covalent scoring. The benchmark's value is the warning, not a ranking. Docking is triage, not proof; here it is not even triage, and the enzyme assay decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to include a negative control in the headline results table and to withdraw any lead ranking when that control outscores the leads. **Reversal condition:** if independent audits show negative-control reporting is routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life): children with high-risk neuroblastoma and patients with trypanosomiasis are harmed when meaningless rankings divert scarce laboratory resources from genuine candidates. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for oncology policy, and no classical authority addressed ornithine decarboxylase). Honest control reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Dufe VT, Ingner D, Heby O, Khomutov AR, Persson L, Al-Karadaghi S. A structural insight into the inhibition of human and *Leishmania donovani* ornithine decarboxylases by 1-amino-oxy-3-aminopropane. *Biochem J*. 2007;405:261-268. doi:10.1042/BJ20070188. PMID: 17407445.
2. Zhou XE, Suino-Powell K, Schultz CR, Aleiwi B, Brunzelle JS, Lamp J, et al. Structural basis of binding and inhibition of ornithine decarboxylase by 1-amino-oxy-3-aminopropane. *Biochem J*. 2021. doi:10.1042/BCJ20210647. PMID: 34796899.
3. Shakeel A, Baloch A, Kumari V, Kazmi SKZ, Aftab K, Abid S, Syed A, Yousuf J. Iwilfin (eflornithine) approved by the FDA as the first and only oral maintenance therapy for high-risk neuroblastoma in adult and pediatric patients: narrative review. *Medicine (Baltimore)*. 2024;103:e40662. doi:10.1097/MD.0000000000040662. PMID: 39612452.
4. Jiang J, Yu Y. Eflornithine for treatment of high-risk neuroblastoma. *Trends Pharmacol Sci*. 2024;45:577-578. doi:10.1016/j.tips.2024.04.005. PMID: 38749882.
5. RCSB Protein Data Bank. 7S3F: PLP-bound human ornithine decarboxylase with 1-amino-oxy-3-aminopropane (2.49 Å); 7S3G: with citrate (1.66 Å); 2OO0: human ODC with APA (1.90 Å, preparation failed here). Accessed 30 December 2026.
6. UniProt P11926 (human ornithine decarboxylase); ChEMBL target CHEMBL1869 (ornithine decarboxylase) — verified live 30 December 2026.
7. PubChem compound records: eflornithine CID 3009; metformin CID 4091. Accessed 30 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the 2OO0 preparation failure, the undockable lead, and the centre audit on chain-A XAP with PLP exclusion in 7S3F, are retained in the project workspace (`hidden_files/dock-HP-289-2026-12-30.json`, `health-papers-agent/extra-HP-289.json`) and are available from the author on request. No new experimental data were generated.
