# A 4,813-Da Peptide Cannot Be Benchmarked Like a Small Molecule: Tirzepatide, a GIPR Identity Audit and a Small-Molecule Modulator-Pocket Benchmark at 7RBT

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 25 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Tirzepatide is a 39-amino-acid fatty-acylated peptide and dual agonist of the glucose-dependent insulinotropic polypeptide receptor (GIPR) and the glucagon-like peptide-1 receptor (GLP-1R). We asked whether a standard automated small-molecule docking pipeline can benchmark GIPR ligands against tirzepatide. Identity audit passed: UniProt P48546 (human GIPR), ChEMBL CHEMBL4383 with component P48546, and cryo-EM structure 7RBT (3.08 Å), human GIPR bound to tirzepatide as a peptide chain, with the small-molecule GIPR modulator LSN3556672 (41Y) co-bound. The pipeline itself then proved the feasibility problem: tirzepatide (molecular weight 4,813.53, 163 rotatable bonds) and its top peptide leads all failed conformer generation, and pipeline docking was skipped or centred on 2QKH, an extracellular-domain fragment structure, not the tirzepatide site. Tirzepatide was therefore not docked. Instead, small molecules were benchmarked at the audited 41Y modulator pocket in 7RBT: LSN3556672 re-docked at −8.06 kcal/mol, four ChEMBL GIPR ligands with measured IC50 values of 12–64 nM scored −7.39 to −7.90 kcal/mol, the GLP-1R small molecules orforglipron and danuglipron as wrong-receptor controls scored −10.08 and −8.43 kcal/mol, better than every GIPR ligand, and metformin scored −3.77 kcal/mol as negative control. All gaps must be read against Vina's ±1–2 kcal/mol noise, and no score here is comparable with tirzepatide's peptide agonism, GIPR/GLP-1R balance, or clinical effect. The next step is a GIPR cAMP functional assay, not a larger screen. The claim would be refuted if a single-format GIPR binding and cAMP assay showed the docked order reversing the measured IC50 order while the GLP-1R controls were the most potent GIPR ligands.

**Keywords:** GIPR; tirzepatide; LSN3556672; incretin; obesity; type 2 diabetes; molecular docking; AutoDock Vina; identity audit

---

## 1. Introduction

Tirzepatide was designed to test whether adding GIP receptor activity to GLP-1 receptor activity improves on selective GLP-1 receptor agonists [1]. It beat semaglutide 1 mg on glycated haemoglobin in SURPASS-2 [2] and produced large weight reductions in SURMOUNT-1 [3]. Those are clinical results for a weekly injected peptide, not small-molecule results. Tirzepatide is a fatty-acid-modified peptide of 39 amino acids [1,4]; cryo-EM shows it as a helical peptide occupying the GIPR and GLP-1R peptide-binding sites [4]. A small-molecule docking pipeline — similarity-ranked leads, RDKit conformers, AutoDock Vina in a 22.5 Å box — cannot treat that peptide as an ordinary reference drug. This paper therefore audits what the standard pipeline actually does with this target and reference, and benchmarks only compounds that can legitimately be docked, at an audited small-molecule pocket, with wrong-receptor and negative controls in the same table.

**Hypothesis (falsifiable).** A standard docking pipeline cannot benchmark GIPR ligands against tirzepatide, a 4,813-Da peptide; a corrected benchmark at the 7RBT modulator pocket can at most triage small molecules for functional testing. **Causal identification: association only** — docking cannot establish binding, agonism, antagonism, receptor balance, efficacy, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks on 25 December 2026 plus the computation below; every reference was verified that date and no citation is invented. A same-week report of PF-07976016, a small-molecule GIPR antagonist candidate with low-nanomolar potency [5], confirms small-molecule GIPR antagonism is a real direction — the opposite pharmacology to tirzepatide's agonism. The Islamic-canon sweep required by this series found no classical work on incretin receptors; that gap is named, not filled.

### 2.2 Pipeline run and identity audit

The LeadForge pipeline was run on 25 December 2026 with target "Gastric inhibitory polypeptide receptor (GIPR)" and query tirzepatide. Identity audit passed: UniProt P48546 (human GIPR, 466 amino acids), ChEMBL CHEMBL4383 verified live with component P48546, 59 bioactivities retrieved, 26 leads ranked. The query's descriptors state the problem: molecular weight 4,813.53, 58 hydrogen-bond donors, 65 acceptors, 163 rotatable bonds (PubChem CID 166567236). The top leads are likewise peptides of about 5,000 Da at similarity about 0.91. Pipeline docking was skipped in the main step; lead docking selected 2QKH (1.9 Å), the isolated GIPR extracellular domain with a GIP fragment — not the full receptor, not the tirzepatide site — and every dock, query included, failed with "conformer_failed". That failure is a result: the standard protocol cannot generate a dockable conformer for the reference or its peptide leads.

### 2.3 Corrected small-molecule benchmark

Structure 7RBT is the cryo-EM structure of human GIPR bound to tirzepatide (3.08 Å) [4]. HETATM audit: the only drug-like small molecule is 41Y (37 atoms, chain R), LSN3556672, a GIPR modulator used to stabilise the tirzepatide–receptor complex [4]; the other HETATM records are the two AIB residues of the peptide. Tirzepatide is a polymer chain (chain P), so no small-molecule centre exists at the peptide site. The grid centre (131.20, 141.73, 109.55) is the 41Y centroid from the pipeline's own centre function; it was not hand-rolled. The receptor was chain R only (G protein, nanobody, antibody fragment, tirzepatide and 41Y removed), charge-blanked. Compounds: LSN3556672 as re-dock control; four ChEMBL GIPR ligands with measured binding IC50 values against human cloned GIPR (CHEMBL453457, 12 nM; CHEMBL198736, 28.3 nM; CHEMBL219384, 38 nM; CHEMBL386446, 64 nM); orforglipron (CID 137319706) and danuglipron (CID 134611040), GLP-1R agonists, as wrong-receptor controls; metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å box, exhaustiveness 8, three poses, best reported, identical for all; RDKit PAINS and descriptors computed for all. Tirzepatide was not docked, deliberately.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid cryo-EM conformation with membrane and G protein removed. The 41Y pocket is a modulator pocket, not the peptide site: a score there says nothing about competition with GIP or tirzepatide, and the ChEMBL ligands' binding site is not established here. Agonism versus antagonism — both pursued at GIPR for obesity [5] — is invisible to docking. No laboratory data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| Orforglipron | GLP-1R agonist, wrong-receptor control | −10.08 | 883.0 | 7.44 | none |
| Danuglipron | GLP-1R agonist, wrong-receptor control | −8.43 | 555.6 | 4.89 | none |
| 41Y / LSN3556672 | co-bound GIPR modulator, re-dock control | −8.06 | 504.7 | 8.08 | none |
| CHEMBL386446 | ChEMBL GIPR ligand, IC50 64 nM | −7.90 | 566.5 | 7.39 | none |
| CHEMBL453457 | ChEMBL GIPR ligand, IC50 12 nM | −7.57 | 615.7 | 6.76 | none |
| CHEMBL198736 | ChEMBL GIPR ligand, IC50 28.3 nM | −7.49 | 563.6 | 6.43 | none |
| CHEMBL219384 | ChEMBL GIPR ligand, IC50 38 nM | −7.39 | 557.6 | 6.33 | none |
| Metformin | negative control | −3.77 | 129.2 | −1.24 | none |

Tirzepatide does not appear in this table, and that absence is the headline. A 4,813.53-Da peptide with 163 rotatable bonds fails conformer generation, its peptide leads fail with it, and the pipeline's X-ray-only structure picker accepts only an extracellular-domain fragment (2QKH) lacking the transmembrane peptide site. Any "tirzepatide docking score" from this protocol would be fabricated by construction. The corrected benchmark then fails its own specificity test, and that failure is the second headline. The best score in the table belongs to orforglipron (−10.08 kcal/mol), a GLP-1R agonist with no established GIPR activity, docked here as a wrong-receptor control; the other wrong-receptor control, danuglipron (−8.43), also beats the co-bound modulator LSN3556672 (−8.06) and every measured GIPR ligand (−7.39 to −7.90). Within the ChEMBL set, docked order does not track measured potency: CHEMBL386446, the weakest binder by IC50 (64 nM), scores best (−7.90), while the most potent, CHEMBL453457 (12 nM), scores −7.57 — although all four ChEMBL scores and the modulator re-dock sit within Vina's ±1–2 kcal/mol noise of each other, so no ranking among them is defensible. The pattern fits size and lipophilicity driving the score: orforglipron is the largest compound (883.0 Da), all other test compounds are large and lipophilic (logP 4.89–8.08), and only small, polar metformin separates cleanly (−3.77). No compound triggered a PAINS alert. This pocket, protocol and chemotype set do not discriminate GIPR from GLP-1R ligands; a screen run this way would have promoted the wrong receptor's drug as its top hit. The honest claim template is: "these small molecules docked at the 41Y modulator pocket of 7RBT with the scores above; GIPR function, site competition and any comparison with tirzepatide are untested."

## 4. Discussion

The reframe is that a failed dock can be the most informative output of a pipeline. Here the approved reference is a peptide, the highest-ranked leads are also peptides, and the structure picker — restricted to X-ray entries — cannot even see the cryo-EM tirzepatide complex that defines the target's pharmacology. Each fact was discoverable only by auditing identity, descriptors, HETATM records and failure modes, not by reading a score table. The corrected benchmark asked whether GIPR ligands, a co-bound modulator, wrong-receptor controls and a negative control separate in the one small-molecule pocket observed in 7RBT. They do not: the wrong-receptor controls win. Even a clean separation would only have justified a functional assay; this failure does not justify even that on docking evidence alone. No compound here is a tirzepatide competitor: tirzepatide's value is dual-receptor peptide agonism proven in randomised trials [2,3], and GIPR antagonism — the direction of the ChEMBL ligands and PF-07976016 [5] — is pharmacologically opposite at GIPR. Docking cannot adjudicate that paradox; only functional data can.

Testable hypotheses: (i) in a GIPR cAMP assay, the four ChEMBL ligands antagonise GIP signalling with potency order matching measured IC50, not docked order; (ii) orforglipron and danuglipron show no GIPR activity at GLP-1R-active concentrations, whatever they score here; (iii) LSN3556672 modulates tirzepatide signalling without displacing peptide binding. An 8–12-week university-lab path: weeks 1–3, GIPR binding for the four ligands; weeks 4–7, cAMP agonism/antagonism against GIP and tirzepatide; weeks 8–10, GLP-1R counter-screen; weeks 11–12, write up with the peptide-docking failure in the abstract.

## 5. Limitations

1. Tirzepatide was not and cannot be meaningfully docked by this protocol; no score here is comparable with it.
2. One rigid cryo-EM conformation (7RBT, 3.08 Å), membrane/G protein/peptide removed; functional state unmodelled.
3. The 41Y pocket is a modulator pocket, not the peptide site, and the ChEMBL ligands' site is unestablished, so score–IC50 agreement is weak evidence either way. The wrong-receptor controls winning shows this benchmark does not discriminate.
4. Agonism, antagonism, GIPR/GLP-1R balance and clinical effect cannot be inferred from docking [5].
5. Pipeline docking failed (conformer generation; 2QKH extracellular domain); the corrected receptor was charge-blanked chain R only, stated openly. ChEMBL ligands are large and flexible, purity and prior art unverified; PAINS results are reported.
6. No laboratory data were generated. The literature sweep is targeted, not systematic; the digest gap after 14 November 2026 and the absence of any classical Islamic work on GIPR are named, not filled.

## 6. Conclusion

Identity audit passed and docking still failed, because the reference drug is a 4,813-Da peptide and the pipeline is a small-molecule tool. The corrected benchmark triages small-molecule GIPR ligands at the experimentally observed modulator pocket of 7RBT, with controls, and nothing more. Docking is triage, not proof; the functional assay decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports to state the reference drug's molecular weight and rotatable-bond count, to declare when the reference is a peptide or otherwise outside the docking protocol's valid domain, and to report conformer-generation and structure-selection failures instead of omitting them, **Reversal condition:** if independent audits show domain-of-applicability and failure reporting are routine, the requirement can be retired. The principle is *hifz al-nafs* (protection of life) alongside *hifz al-'aql* (protection of intellect): patients for whom tirzepatide's benefit is trial-proven [2,3] and access is costly are harmed by inflated claims of cheaper equivalents. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for incretin policy, and no classical authority addressed GIPR). Honest failure reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Coskun T, Sloop KW, Loghin C, et al. LY3298176, a novel dual GIP and GLP-1 receptor agonist for the treatment of type 2 diabetes mellitus: From discovery to clinical proof of concept. *Molecular Metabolism*. 2018. doi:10.1016/j.molmet.2018.09.009. PMID: 30473097.
2. Frías JP, Davies MJ, Rosenstock J, et al. Tirzepatide versus Semaglutide Once Weekly in Patients with Type 2 Diabetes. *New England Journal of Medicine*. 2021. doi:10.1056/NEJMoa2107519. PMID: 34170647.
3. Jastreboff AM, Aronne LJ, Ahmad NN, et al. Tirzepatide Once Weekly for the Treatment of Obesity. *New England Journal of Medicine*. 2022. doi:10.1056/NEJMoa2206038. PMID: 35658024.
4. Sun B, Willard FS, Feng D, et al. Structural determinants of dual incretin receptor agonism by tirzepatide. *Proceedings of the National Academy of Sciences of the United States of America*. 2022. doi:10.1073/pnas.2116506119. PMID: 35333651.
5. Filipski KJ, Amar NLA, Balesano A, et al. Discovery of Glucose-Dependent Insulinotropic Polypeptide Receptor (GIPR) Small-Molecule Antagonist Clinical Candidate PF-07976016 as a Treatment of Obesity. *Journal of Medicinal Chemistry*. 2026. doi:10.1021/acs.jmedchem.6c02746. PMID: 43209280.
6. RCSB Protein Data Bank. 7RBT: cryo-EM structure of human Gastric inhibitory polypeptide receptor GIPR bound to tirzepatide (3.08 Å); 2QKH: crystal structure of the extracellular domain of human GIP receptor in complex with the hormone GIP (1.9 Å). Accessed 25 December 2026.
7. UniProt P48546 (human gastric inhibitory polypeptide receptor); ChEMBL target CHEMBL4383 (component P48546) — verified live 25 December 2026.
8. PubChem compound records: tirzepatide CID 166567236; orforglipron CID 137319706; danuglipron CID 134611040; metformin CID 4091. Accessed 25 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on 41Y/LSN3556672 and the pipeline conformer failures at 2QKH, are retained in the project workspace (`hidden_files/dock-HP-259-2026-12-25.json`, `dock-HP-259-2026-12-25-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
