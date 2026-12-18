# The Resistance Residue Is Not in the Structure: PC786 Scores −9.57 kcal/mol in the RSV Polymerase Palm Pocket (9N36), Behind Four ChEMBL Leads, and Tyr1631 Is Absent From Every L–P Structure Checked

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-18 · **Health Papers Agent — Paper #228** (daily 5-paper run)

**Keywords:** respiratory syncytial virus; RSV polymerase; L protein; PC786; lumicitabine; cryo-EM; molecular docking; Pakistan

---

## Abstract

No respiratory syncytial virus (RSV) polymerase inhibitor is approved for any indication, so this benchmark compares investigational compounds, not a reference drug. PC786, an inhaled non-nucleoside L-protein inhibitor with a reported minigenome IC50 of 0.5 nM, is the comparator; its resistance mutation is Tyr1631His in the L protein. We asked whether a standard automated docking pipeline can rank RSV polymerase inhibitors. The pipeline identified the L protein (UniProt Q9IWW8) and ChEMBL target CHEMBL6195764 with 22 activities, then found no PDB structure and stopped. Audit showed why that answer is incomplete and why the obvious correction also fails: L–P cryo-EM structures exist (6PZK, 6UEN, 9ECV, 9N36), but in every one checked, chain A ends at residue 1460–1461, so Tyr1631 — the residue that defines PC786 resistance — is not present in any available structure. We therefore docked seven compounds into the only ligand-defined pocket available to the protocol, the palm-domain non-nucleoside site of 9N36 (2.72 Å cryo-EM), centred on the co-modelled ligand. PC786 scored −9.57 kcal/mol, behind all four ChEMBL leads (−10.75 to −11.36), including the lead with the weakest recorded activity (IC50 3,830 nM, score −11.36, best in table). Lumicitabine scored −7.82 and ribavirin −6.06 kcal/mol. Docking rank here does not track recorded potency, and the pocket docked into is not the pocket PC786 resistance maps to. The next step is a minigenome or RdRp assay panel, not a larger screen. The claim would be refuted if a single-format RSV polymerase assay reproduced this docking order in measured IC50 values, or if a structure containing Tyr1631 showed PC786 bound at that site with the four leads scoring worse by more than 2 kcal/mol under the same protocol.

---

## 1. Introduction

RSV is a leading cause of infant hospitalisation in Pakistan. In a three-year prospective study at Aga Khan University Hospital, Karachi, RSV was detected in 223 of 1,150 children under five admitted with acute respiratory illness (19%), with the highest detection rate in infants under three months (48 of 168, 29%) [1]. Treatment remains supportive for most children. Vaccines and monoclonal antibodies now prevent some disease, but there is no approved small-molecule polymerase inhibitor to treat established infection. That gap is the reason the L protein matters.

The L protein is the viral RNA-dependent RNA polymerase and also carries the capping (polyribonucleotidyl transferase) and methyltransferase activities, working with the tetrameric phosphoprotein P [3, 6]. PC786 is a nebulised, non-nucleoside L inhibitor. In preclinical work it inhibited RSV RdRp activity in a cell-free enzyme assay at IC50 2.1 nM and in a minigenome assay at IC50 0.5 nM; passaging under escalating PC786 selected a single dominant resistance mutation, Tyr1631His in L, the same position selected by the related inhibitor AZ-27, and the mutant virus was more than 660-fold less sensitive [2]. **PC786 is investigational and not approved; neither is lumicitabine, the nucleoside analogue also docked here. No RSV polymerase inhibitor is an approved medicine.** Ribavirin, included as a weak comparator, is a broad-spectrum nucleoside analogue with a long and controversial history in severe RSV; it is not a selective L inhibitor.

The question this paper asks is whether the standard automated pipeline — target identification, ChEMBL retrieval, structure auto-pick, Vina docking — produces a ranking that means anything for this target. The answer has two parts: the pipeline stopped at "no PDB found," which is wrong as a statement about the literature; and the corrected docking, into a real ligand-defined pocket, ranks compounds in an order that contradicts their recorded potencies, in a pocket that is not where PC786 resistance maps.

**Falsifiable hypothesis:** at a ligand-defined pocket of an RSV L–P structure, Vina will score PC786 (minigenome IC50 0.5 nM) at least 2 kcal/mol better than ribavirin and will rank seven compounds in the same order as their recorded activities. **Causal identification: association only** — docking scores are a computational association with one static cryo-EM model, not a causal claim about viral load in an infant, and the comparison is confounded by pocket choice (palm domain versus the Tyr1631 region), by truncation of the structure at residue ~1460, and by removal of the P tetramer and all non-protein molecules in receptor preparation.

## 2. Methods

### 2.1 Literature basis

Sources were checked on 2026-12-18 against PubMed and RCSB PDB records: RSV hospitalisations in Karachi children [1], the PC786 preclinical characterisation including the Tyr1631His escape mutant [2], the RSV polymerase complex structure [3], the 9N36 palm-domain inhibitor structure record [4], the 9ECV capping-domain inhibitor structure record [5], and a review of L-protein domain organisation [6]. The workspace daily digest series ends at 2026-11-14, so no current digest was available; that gap is stated rather than filled. The Islamic canon sweep found no classical work on viral polymerases — the subject is a twentieth-century discovery — so no classical precedent is claimed; §7 uses the *maqasid* framework only, with its source and limit named in §5. Every reference was verified by PMID, DOI or PDB entry on the day of writing.

### 2.2 Molecular docking — the pipeline run and its audit

The pipeline was run as `run_docking.py --target "RNA-directed RNA polymerase L (human respiratory syncytial virus)" --ref "PC786"`. It identified L (UniProt Q9IWW8, 2,165 residues), matched ChEMBL target CHEMBL6195764 (RSV polymerase, protein complex), retrieved 22 bioactivities, verified PC786 in PubChem (CID 121276461), and ranked 23 compounds. Docking then failed: `dock_leads` returned `no_pdb_found`.

Audit: that failure is a property of the auto-picker, not of the literature. RSV L–P structures exist, starting with the 3.2 Å cryo-EM structure 6PZK [3]. But the obvious corrected run — dock at the PC786 resistance residue Tyr1631 — is impossible with current structures. Chain A residue ranges were read directly from the structure files for this paper: 6PZK residues 11–1460, 6UEN 10–1461, 9ECV 10–1461, 9N36 11–1460. The C-terminal ~700 residues of L, including Tyr1631 in the methyltransferase region, are unresolved in all four. A docking paper that claimed to dock PC786 "at its binding site" using any of these structures would be claiming something the coordinates do not contain.

### 2.3 Molecular docking — the corrected run

The corrected run used PDB 9N36 (2.72 Å cryo-EM), in which a spiroindolinone non-nucleoside inhibitor (compound 22, ligand code A1BVR) is co-modelled in a palm-domain pocket adjacent to the nucleotide site [4]. 9N36 is deposited as mmCIF only, so ATOM records were converted to PDB format by script; the receptor was trimmed to chain A (the L protein) after the full L+P conversion failed the RDKit valence check at a chain junction, and the grid was centred on the A1BVR centroid (121.75, 128.34, 125.26; 26 ligand atoms). Seven compounds were docked under the standard protocol (AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses, best reported): PC786, lumicitabine (CID 89658382) and ribavirin (CID 37542) with PubChem-verified SMILES, plus the top four ChEMBL leads from the pipeline ranking. The compound set and pocket were fixed before scores were seen. This pocket is a real, experimentally defined non-nucleoside site; it is not the Tyr1631 site, and the paper does not pretend otherwise.

### 2.4 PAINS screen

RDKit PAINS filters (A, B and C) returned no alerts for any of the seven docked compounds. That is reported as a negative screen result, not as proof of clean behaviour: PAINS filters catch known artefact chemotypes only, and polymerase assays have their own artefact modes (aggregation, RNA binding, fluorescence interference) that a structure filter cannot see.

### 2.5 Honesty limits

Docking is not antiviral activity. Vina error is roughly ±1–2 kcal/mol. The receptor is one cryo-EM model of a truncated polymerase (residues 11–1460 of 2,165) with the P tetramer removed, no RNA template, no nucleotides and no waters. The ChEMBL activities attached to the four leads are reported as recorded in the pipeline output; their assay formats were not independently re-verified, so the rank comparison in §3.2 is a comparison against recorded values, labelled as such. No minigenome, RdRp, cell-culture or animal experiment was run.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Role / recorded activity | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| CHEMBL6166119 | ChEMBL lead, recorded IC50 3,830 nM | −11.36 | −11.36, −10.87, −10.83 | none |
| CHEMBL6170701 | ChEMBL lead, recorded IC50 450 nM | −11.31 | −11.31, −10.91, −10.78 | none |
| CHEMBL6173036 | ChEMBL lead, recorded IC50 130 nM | −10.85 | −10.85, −10.15, −10.03 | none |
| CHEMBL6164839 | ChEMBL lead, recorded IC50 39 nM | −10.75 | −10.75, −10.42, −10.42 | none |
| PC786 | investigational NNI, minigenome IC50 0.5 nM [2] | −9.57 | −9.57, −9.31, −9.00 | none |
| Lumicitabine | investigational nucleoside | −7.82 | −7.82, −7.81, −7.75 | none |
| Ribavirin | weak broad-spectrum comparator | −6.06 | −6.06, −5.93, −5.84 | none |

All values: PDB 9N36 chain A, centre (121.75, 128.34, 125.26), Vina 1.2.7, box 22.5 Å, exhaustiveness 8. Raw data: `hidden_files/dock-HP-228-2026-12-18.json` (pipeline) and `hidden_files/dock-HP-228-2026-12-18-CORRECTED.json` (corrected run).

### 3.2 Rank does not track recorded potency

The first half of the hypothesis holds: PC786 (−9.57) scores 3.51 kcal/mol better than ribavirin (−6.06). The second half fails completely. Among the four ChEMBL leads, docking rank is the reverse of recorded potency rank: the lead with the weakest recorded activity (CHEMBL6166119, IC50 3,830 nM) has the best score (−11.36), and the lead with the strongest recorded activity (CHEMBL6164839, IC50 39 nM) has the worst lead score (−10.75). PC786, with a reported minigenome IC50 of 0.5 nM [2] — roughly 80-fold more potent than the best recorded lead value — scores behind all four leads by 1.2–1.8 kcal/mol. Two readings are possible, and the data cannot separate them: the palm pocket is simply not where PC786 and these leads act (PC786 resistance maps to Tyr1631, which is not in the structure), or Vina scoring in this pocket rewards size and lipophilicity over the interactions that drive potency. Both readings lead to the same operational conclusion: this score table must not be used to prioritise compounds for synthesis or purchase.

### 3.3 Comparison with published work

The structural literature explains the trap. Gilman and colleagues' L–P structure rationalised inhibitor escape mutants available at the time [3], and newer work has defined at least two distinct non-nucleoside pockets: a capping-domain pocket (9ECV, compound 16 from a DNA-encoded library screen) [5] and the palm-domain pocket used here (9N36, compound 22) [4]. "The RSV polymerase binding site" is therefore not one place. A docking result that does not name its pocket — and does not check whether the resistance residue for its comparator is even present in the coordinates — has not yet said anything testable. No published Vina table for this exact compound set at 9N36 was found in the sweep, so no numerical cross-check is claimed.

## 4. Discussion

### 4.1 The reframe: two failures, one lesson

The pipeline failure ("no PDB found") and the corrected-run failure (rank inversion) are the same lesson at two levels. Automated structure picking fails silently for large viral polymerases, and manual correction fails differently: it produces a precise-looking table in a pocket the comparator drug may never visit. The audit steps that caught both — reading chain residue ranges from the files, checking whether Tyr1631 exists in the coordinates, comparing rank against recorded activity — cost minutes. They are the difference between a benchmark and a decoration.

### 4.2 Why the "win" must not be over-read

CHEMBL6166119 at −11.36 kcal/mol is not a lead compound; it is the compound with the weakest recorded activity in the table, scoring best in a pocket chosen because it was available. The gaps among the four leads (0.61 kcal/mol from best to worst) are well inside Vina noise. Docking is triage, not proof. Only a polymerase assay decides.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

No PAINS alerts were returned, but the validation assay still needs artefact controls: detergent sensitivity, an unrelated-enzyme counter-screen, and a fluorescence-interference check for any optical readout. A clean PAINS screen narrows the artefact list; it does not empty it.

### 4.4 Testable hypotheses

1. In a single-format RSV minigenome assay, PC786 will inhibit at sub-nanomolar to low-nanomolar concentration while the four ChEMBL leads require at least 10-fold higher concentrations, reversing the docking order. Measurement: minigenome IC50, one cell line, one readout, three replicates.
2. The Tyr1631His L mutant will shift PC786 potency by at least 100-fold in the same assay (published shift: >660-fold in virus, 190-fold in minigenome [2]) but will not shift lumicitabine potency by more than 3-fold, because the nucleoside acts at the nucleotide site. Measurement: wild-type versus Y1631H minigenome IC50 ratio per compound.
3. If a future L structure resolves residues beyond 1460 including Tyr1631, re-docking PC786 at that site under this protocol will score it at least 2 kcal/mol better than its palm-pocket score of −9.57. Measurement: identical Vina protocol, centre defined from the new coordinates.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Weeks 1–3: establish or access an RSV minigenome system (plasmid-based, BSL-2, no live virus) through a documented collaboration if the home institution lacks it; validate with PC786 and ribavirin as strong and weak controls. Weeks 4–7: dose–response for the seven compounds in §3.1 against wild-type L, three independent replicates, with cytotoxicity counter-screen in the same cells. Weeks 8–10: repeat PC786 and lumicitabine against Y1631H L to test hypothesis 2. Weeks 11–12: analysis against the pre-stated hypotheses, including nulls, and a short report stating the Spearman correlation between docking rank and measured rank with its confidence interval. If minigenome access is impossible, the honest fallback is to publish the audit (§2.2) alone and not the score table as a prioritisation claim.

## 5. Limitations

1. Docking only. No polymerase, minigenome, cell or animal data were generated.
2. Wrong-pocket risk is the central limit: the palm pocket of 9N36 is experimentally real, but PC786 resistance maps to Tyr1631, which is absent from 6PZK, 6UEN, 9ECV and 9N36 (chain A ends at residue 1460–1461 in each, verified from the files).
3. Truncated receptor: residues 11–1460 of a 2,165-residue protein, P tetramer removed, no RNA, nucleotides or waters. Cryo-EM model at 2.72 Å, not a crystal structure.
4. Noise: Vina ±1–2 kcal/mol covers all lead-to-lead gaps and the PC786-to-lead gaps.
5. Recorded ChEMBL activities for the leads were not re-verified for assay format; if those values are wrong, §3.2's rank inversion weakens, though the Tyr1631 absence finding stands independently.
6. Literature limits: workspace digest ends 2026-11-14; recent RSV literature was covered by targeted PubMed/RCSB checks only. The Islamic canon sweep found no classical work relevant to viral polymerases; the *maqasid* passage in §7 was read in translated excerpt in an earlier paper in this series, not a full critical edition, and that limit is named here.
7. No Pakistan-specific data on PC786, lumicitabine or RSV monoclonal/vaccine programme costs were collected; §7 recommends a decision procedure, not a purchase.

## 6. Conclusion

The pipeline found no structure for RSV L, and the structures that do exist do not contain Tyr1631, the residue that defines PC786 resistance. Docked into the palm-domain pocket of 9N36, PC786 scored −9.57 kcal/mol behind four ChEMBL leads whose recorded potencies rank in the opposite order to their scores. For this target, docking without a pocket-and-residue audit produces numbers that must not be used to prioritise compounds. The next experiment is a minigenome panel, wild-type versus Y1631H, not a larger screen.

## 7. Policy implications

**Decision-maker: the Ministry of National Health Services, Pakistan, and provincial health departments.** Decision: where RSV money goes first. **Exact change: spend nothing on investigational polymerase inhibitors — none is approved, and this benchmark shows the computational case for prioritising them is currently unsound — and direct RSV funds to oxygen, paediatric intensive-care capacity and evaluated prevention (maternal vaccine or monoclonal programmes) for the under-three-month group in whom Karachi data show the highest detection rate (29% of admissions) [1], with any future antiviral procurement requiring patient-level trial outcomes, not docking scores.** Reversal condition: if an L inhibitor completes a randomised trial showing reduced hospitalisation or oxygen duration in infants, at a deliverable price, add it to guidelines with resistance monitoring at Tyr1631. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: what to require of viral-polymerase docking work. **Exact change: require every such manuscript to state the structure's residue range, whether the comparator's resistance residue is present in the coordinates, and which named pocket was docked into — a score table without those three lines does not leave the department.** The Islamic principles behind both recommendations are *hifz al-nafs* (preservation of life) and *hifz al-mal* (preservation of property) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). RSV biology has no classical precedent and none is claimed; the principle governs the spending decision, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No human contributors, no funding, and no laboratory work are claimed.

## References

1. Ali A, Yousafzai MT, Waris R, Jafri F, Aziz F, Abbasi IN, Zaidi A. RSV associated hospitalizations in children in Karachi, Pakistan: implications for vaccine prevention strategies. J Med Virol. 2017;89(7):1151–1157. doi:10.1002/jmv.24768. PMID: 28092107. (RSV in 223/1,150 under-five admissions, 19%; 29% detection under 3 months.)
2. Coates M, Brookes D, Kim YI, Allen H, Fordyce EAF, Meals EA, Colley T, Ciana CL, Parra GF, Sherbukhin V, Stockwell JA, Thomas JC, Hunt SF, Anderson-Dring L, Onions ST, Cass L, Murray PJ, Ito K, Strong P, DeVincenzo JP, Rapeport G. Preclinical characterization of PC786, an inhaled small-molecule respiratory syncytial virus L protein polymerase inhibitor. Antimicrob Agents Chemother. 2017;61(9):e00737-17. doi:10.1128/AAC.00737-17. PMID: 28652242. (RdRp IC50 2.1 nM; minigenome IC50 0.5 nM; Tyr1631His escape, >660-fold resistance.)
3. Gilman MSA, Liu C, Fung A, Behera I, Jordan P, Rigaux P, Ysebaert N, Tcherniuk S, Sourimant J, Eleouet JF, Sutto-Ortiz P, Decroly E, Roymans D, Jin Z, McLellan JS. Structure of the respiratory syncytial virus polymerase complex. Cell. 2019;179(1):193–204.e14. doi:10.1016/j.cell.2019.08.014. PMID: 31495574. (3.2 Å cryo-EM L–P complex, PDB 6PZK.)
4. RCSB Protein Data Bank. 9N36: cryoEM structure of respiratory syncytial virus polymerase with novel non-nucleoside inhibitor compound 22. Resolution 2.72 Å. Associated publication: discovery of a non-nucleoside inhibitor that binds to a novel site in the palm domain of the RSV RNA-dependent RNA polymerase. J Virol. 2025. Accessed 2026-12-18. (Palm pocket and ligand A1BVR used here; chain A residues 11–1460 read from the file.)
5. RCSB Protein Data Bank. 9ECV: cryoEM structure of respiratory syncytial virus polymerase in complex with novel non-nucleoside inhibitor compound 16. Resolution 2.79 Å. Associated publication: DNA-encoded library screen identifies novel series of RSV polymerase inhibitors. J Med Chem. 2025;68:6407–6430. Accessed 2026-12-18. (Capping-domain pocket; chain A residues 10–1461 read from the file.)
6. Sutto-Ortiz P, Eléouët JF, Ferron F, Decroly E. Biochemistry of the respiratory syncytial virus L protein embedding RNA polymerase and capping activities. Viruses. 2023;15(2):341. doi:10.3390/v15020341. (L domain organisation: RdRp, PRNTase/capping, methyltransferase, C-terminal domain.)
7. UniProt Consortium. Q9IWW8 · L protein, RNA-directed RNA polymerase L, human respiratory syncytial virus, 2,165 residues. Accessed 2026-12-18 via the pipeline run. (Target identity and length.)

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-228-2026-12-18-CORRECTED.json` (corrected run, script `health-papers-agent/dock_hp228_rsv2.py`, log `hidden_files/dock-HP-228-2026-12-18-corrected.log`) and `hidden_files/dock-HP-228-2026-12-18.json` (original pipeline run, `no_pdb_found`); no additional data were generated. Target: RSV L protein, UniProt Q9IWW8, ChEMBL CHEMBL6195764. Structure: PDB 9N36 (2.72 Å cryo-EM, chain A residues 11–1460, palm pocket, ligand A1BVR centroid 121.75, 128.34, 125.26; mmCIF converted to PDB and trimmed to chain A by script). Compounds: PC786 PubChem CID 121276461; lumicitabine CID 89658382; ribavirin CID 37542; ChEMBL leads CHEMBL6166119, CHEMBL6170701, CHEMBL6173036, CHEMBL6164839. Docking protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand.
