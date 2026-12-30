# A Negative Control Ties the Known Binder at SARS-CoV-2 nsp15 (6WLC): A Centre-Audited Vina Benchmark, and the Wrong-Protein Structure the Pipeline Picked First

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 21 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

The SARS-CoV-2 non-structural protein 15 (nsp15, NendoU), a uridine-specific endoribonuclease that helps the virus evade host immunity, has no approved inhibitor; the best-characterised binders are tipiracil, which occupies the uridine pocket in a crystal structure and inhibits the enzyme in vitro with only modest whole-cell effect, and NSC95397, a screening hit that inhibited the enzyme in vitro but not viral growth in Vero E6 cells. We asked whether a standard automated docking pipeline can benchmark nsp15 ligands against tipiracil. The pipeline first failed an identity audit: it resolved the parent replicase polyprotein (UniProt P0DTD1; ChEMBL CHEMBL4523582, verified live) and auto-selected PDB 7TX0, the highest-resolution structure of that polyprotein — which is the nsp3 macrodomain, not nsp15. Those scores were discarded. Re-docking at PDB 6WLC (nsp15 with uridine-5′-monophosphate, 1.82 Å; grid centre exactly on the chain-A ligand centroid) gave tipiracil −6.22 kcal/mol, four pipeline leads −7.42 to −7.78, NSC95397 −5.64 with a quinone PAINS alert, and trifluridine — tipiracil's partner drug and not an nsp15 inhibitor, included as a negative control — −6.17, statistically indistinguishable from tipiracil. A benchmark that cannot separate a known binder from its non-binding partner cannot rank nsp15 candidates. The next step is a fluorescence-based EndoU enzyme assay with RNase counter-screens, not a larger screen. The claim would be refuted if a single-format EndoU assay showed trifluridine inhibiting nsp15 within 3-fold of tipiracil, or any pipeline lead inhibiting below 1 µmol/L with a clean counter-screen, or NSC95397 inhibiting below 100 nmol/L without redox artefacts.

**Keywords:** SARS-CoV-2; nsp15; NendoU; endoribonuclease; tipiracil; NSC95397; molecular docking; AutoDock Vina; negative control; PAINS

## 1. Introduction

SARS-CoV-2 caused a global pandemic whose health and economic burden fell heavily on countries with thin hospital capacity, including Pakistan, and coronaviruses with pandemic potential continue to circulate in animal reservoirs. Approved antivirals target the main protease and the RNA-dependent RNA polymerase. The non-structural protein 15 (nsp15), also called NendoU, is a different kind of target: a uridine-specific endoribonuclease, conserved across coronaviruses, that trims viral RNA and helps the virus avoid detection by host innate immune sensors. Blocking it is hypothesised to expose the virus to the immune system rather than to stop replication directly — an attractive preparedness target, because its conservation suggests activity across variants and possibly across future coronaviruses.

No nsp15 inhibitor is approved for any indication. The structural literature is, however, unusually good. Kim and colleagues reported the first high-resolution nsp15 crystal structures in 2020, including the apo enzyme (6VWW, 2.20 Å) and a citrate complex (6W01, 1.90 Å) [1]. In 2021 the same group reported nucleotide-bound structures — uridine-5′-monophosphate (6WLC, 1.82 Å), 3′-UMP, the dinucleotide product 5′-GpU, a vanadate transition-state mimic — and showed that tipiracil, a component of an approved colorectal-cancer combination (trifluridine/tipiracil) but not an approved antiviral, binds the uridine-recognition pocket and inhibits nsp15 in vitro, with only modest effect in infected cells [2]. Independently, Canal and colleagues screened over 5,000 compounds in a fluorescence-based EndoU assay and validated NSC95397 as a selective nsp15 inhibitor in vitro; it did not inhibit SARS-CoV-2 growth in Vero E6 cells [3]. The field's honest summary is that nsp15 has binders and enzyme inhibitors, but no compound that has translated into cellular antiviral activity through nsp15.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark nsp15 ligands against tipiracil well enough to prioritise compounds for an enzyme assay. **Causal identification: association only.** Docking scores are computational associations with a crystal structure; they cannot establish binding, inhibition, antiviral activity, or clinical benefit.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted PubMed, RCSB PDB, ChEMBL and PubChem checks performed on 21 December 2026 plus the computation below. Every reference was verified against its PubMed record on that date; no citation, PMID or DOI is invented.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 21 December 2026 with target "SARS-CoV-2 non-structural protein 15 (nsp15)" and query compound tipiracil (PubChem CID 6323266; there is no approved nsp15 reference drug, so tipiracil serves as the literature comparator). It resolved UniProt P0DTD1, replicase polyprotein 1ab — correct as the parent protein, since nsp15 is cleaved from it — and ChEMBL target CHEMBL4523582, verified live the same day as SARS-CoV-2 replicase polyprotein 1ab with component accession P0DTD1. It retrieved 51 bioactivities and ranked 26 leads by similarity to tipiracil; the four highest-ranked non-query leads (similarity 0.16–0.17, i.e. essentially dissimilar) were taken forward.

The structure audit failed, and the failure is reported rather than hidden. The pipeline auto-selected PDB 7TX0 and docked the leads and tipiracil there (tipiracil −7.17 kcal/mol; leads −8.53 to −9.36). Inspection of the PDB header shows 7TX0 is the SARS-CoV-2 **nsp3 macrodomain** in complex with ADP-ribose (0.84 Å; DBREF residues 1025–1191 of P0DTD1) — a different protein that happens to be cleaved from the same polyprotein and to have the best resolution in the polyprotein's structure list. All 7TX0 scores were discarded. This is a general failure mode for polyprotein targets: accession-level matching cannot distinguish cleavage products, and resolution-based selection actively prefers the wrong one.

### 2.3 Benchmark re-dock

All compounds were re-docked at PDB 6WLC, the nsp15–uridine-5′-monophosphate complex (1.82 Å; chains A/B in the asymmetric unit, DBREF residues 6453–6798 of P0DTD1; the functional form is a hexamer). The grid centre (93.95, −19.95, −25.57) is exactly the centroid of the 21-atom chain-A U5P ligand, recomputed from the PDB HETATM records; buffer species (acetate, ethylene glycol, Tris, sulfate, formate) were excluded. The set comprised the four pipeline leads, tipiracil, NSC95397 (PubChem CID 262093; Canal et al. screening hit [3]) and trifluridine (CID 6256) as a negative control: it is tipiracil's combination partner, a thymidine analogue with no reported nsp15 activity. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid, nucleotide-bound conformation with the ligand and all waters removed; the catalytic Mn²⁺ dependence of EndoU chemistry is not modelled, and the hexameric allosteric behaviour reported for nsp15 cannot appear in a single-site rigid dock. Protonation is as prepared by the pipeline. No enzyme, cell, animal or human data were generated for this paper.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL5188982 | pipeline lead | −7.78 | 506.4 | 1.61 | none |
| CHEMBL5192350 | pipeline lead | −7.64 | 492.3 | 1.61 | none |
| CHEMBL5201620 | pipeline lead | −7.56 | 492.3 | 1.61 | none |
| CHEMBL5181886 | pipeline lead | −7.42 | 506.4 | 1.61 | none |
| Tipiracil | literature binder (query) | −6.22 | 242.7 | 0.29 | none |
| Trifluridine | negative control | −6.17 | 296.2 | −0.80 | none |
| NSC95397 | in vitro inhibitor, cell-negative | −5.64 | 310.4 | 1.73 | quinone_A |

Three findings matter. First, the hypothesis fails its cleanest test: trifluridine, which has no business binding nsp15, scores −6.17 kcal/mol against tipiracil's −6.22 — a 0.05 kcal/mol gap, far inside noise. Whatever Vina is measuring at this polar, solvent-exposed nucleotide pocket, it is not the specific uridine recognition that crystallography demonstrated for tipiracil [2]. Second, NSC95397, the only compound in the set validated as a selective enzyme inhibitor in a purpose-built assay [3], scores worst (−5.64) and carries a quinone PAINS alert — consistent with its known promiscuity (it also inhibits Cdc25 phosphatases and multiple kinases) and with the possibility that its enzyme inhibition involves redox or covalent chemistry that rigid docking cannot price. Third, the four pipeline leads cluster tightly (−7.42 to −7.78) and beat tipiracil by 1.2–1.6 kcal/mol, but they are near-duplicates of one dichlorophenyl-uracil chemotype, roughly twice tipiracil's molecular weight, with similarity to the query of only 0.16–0.17. Their advantage is the size-and-contacts advantage Vina routinely grants larger ligands, observed repeatedly in this series; it is not evidence of nsp15 inhibition, and the ChEMBL activities behind them attach to the whole polyprotein target record, so even their provenance as nsp15 (rather than another cleavage product) actives is not guaranteed by the target annotation alone.

The discarded 7TX0 run is itself a result: had the audit not been performed, this paper would have reported tipiracil at −7.17 and leads to −9.36 against the nsp3 macrodomain and called it nsp15. The numbers would have looked better and meant nothing.

## 4. Discussion

The reframe is that nsp15 is a target where the benchmark, not the chemistry, is the current bottleneck. The pocket is a polar nucleotide site evolved to bind RNA; small polar ligands like tipiracil (MW 243, logP 0.29) earn modest Vina scores, a non-binder of similar size earns the same, and larger greasier molecules earn more by construction. Ranking by score therefore selects for size, not for the uridine-pocket recognition that the crystal structures show matters. The published record reinforces caution in both directions: tipiracil binds the right pocket yet barely moves infected cells [2], and NSC95397 inhibits the enzyme selectively yet does not suppress viral growth in Vero E6 cells [3] — partly, the authors note, because Vero E6 cells are interferon-deficient, so an immune-evasion target may be invisible in that model. Even a perfect docking ranking would not settle whether nsp15 inhibition helps a patient; that requires interferon-competent cell systems and, ultimately, animal challenge models.

What would settle the narrower computational claim is cheap and specific. A fluorescence-based EndoU assay of the Canal type [3], run with tipiracil, trifluridine, NSC95397 and the four leads in one format, with RNase A and benzonase counter-screens and a detergent/redox control for the quinone, would test every number in Table 1 within weeks. Testable hypotheses: (i) trifluridine shows no EndoU inhibition up to its solubility limit while tipiracil inhibits in the range reported by Kim et al. [2]; (ii) NSC95397 inhibition weakens or disappears under redox-controlled conditions; (iii) none of the four leads inhibits below 10 µmol/L. An 8–12-week validation path for a laboratory with BSL-2 enzyme capability (no live virus needed for the enzyme work): weeks 1–2, express/purify nsp15 or procure it and reproduce the tipiracil control; weeks 3–6, single-format dose–response for all seven compounds plus counter-screens; weeks 7–9, orthogonal gel-based cleavage assay for any hit; weeks 10–12, crystallographic soaking of confirmed hits into the 6WLC crystal form. Only a compound surviving all four steps earns cellular work in interferon-competent models under appropriate containment.

## 5. Limitations

1. One rigid structure (6WLC), one centre, one protocol; no ensemble, induced-fit, explicit-water or Mn²⁺ modelling, and no hexamer allostery.
2. Vina noise (±1–2 kcal/mol) exceeds most gaps reported here; the tipiracil–trifluridine gap (0.05) is a tie, and lead advantages (1.2–1.6) are marginal.
3. The pipeline's ChEMBL target is the whole replicase polyprotein; lead provenance as nsp15-specific actives is not established, and similarity to tipiracil is very low (0.16–0.17).
4. The pipeline's auto-selected structure was the wrong protein (nsp3 macrodomain, 7TX0); those scores were discarded after audit, but other polyprotein targets in any automated series remain exposed to the same fault.
5. NSC95397's quinone PAINS alert is a flag, not proof of artefact; its published selectivity over RNase A and benzonase [3] is noted.
6. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, antiviral activity or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled.

## 6. Conclusion

At the correct structure, with the centre audited onto the uridine ligand, rigid docking cannot distinguish tipiracil from its non-binding partner drug, ranks the one validated enzyme inhibitor last, and rewards four near-duplicate leads mainly for size. Before that, the pipeline docked everything into the wrong protein entirely. Docking is triage, not proof; for nsp15 it is not yet even reliable triage. The enzyme assay decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), and the Higher Education Commission (HEC) research-funding leadership. **Exact change:** make a documented structure-identity audit — PDB title, DBREF residue range against the intended cleavage product, and grid-centre recomputation from the co-crystallised ligand — a mandatory reporting item in any publicly funded computational drug-discovery proposal or progress report involving polyprotein or multi-domain targets, with negative-control docking (a known non-binder scored alongside candidates) required before any compound is described as a "hit". **Reversal condition:** if an independent audit of a sample of funded computational reports finds no wrong-structure or control-free claims, the requirement can be retired as unnecessary overhead. The principle is *hifz al-nafs* (protection of life) joined to *sidq* (truthfulness) in reporting: public money and public hope must not be spent on numbers computed against the wrong protein. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, defines the purposes of the law around preservation of religion, life, intellect, progeny and property, writing that "the objective of the Sharia is to promote the well-being of the people, which lies in safeguarding their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text is a source for the principle, not a precedent for antiviral policy, and no classical authority addressed molecular docking). Preparedness funding that cannot tell nsp3 from nsp15 does not safeguard life; an audit line-item costing nothing does.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Kim Y, Jedrzejczak R, Maltseva NI, et al. Crystal structure of Nsp15 endoribonuclease NendoU from SARS-CoV-2. *Protein Sci*. 2020;29(7):1596–1605. doi:10.1002/pro.3873. PMID: 32304108.
2. Kim Y, Wower J, Maltseva NI, et al. Tipiracil binds to uridine site and inhibits Nsp15 endoribonuclease NendoU from SARS-CoV-2. *Commun Biol*. 2021;4:193. doi:10.1038/s42003-021-01735-9. PMID: 33564093.
3. Canal B, Fujisawa R, McClure AW, et al. Identifying SARS-CoV-2 antiviral compounds by screening for small molecule inhibitors of nsp15 endoribonuclease. *Biochem J*. 2021;478(13):2465–2479. doi:10.1042/BCJ20210199. PMID: 34198324.
4. RCSB Protein Data Bank. 6WLC: Crystal structure of NSP15 endoribonuclease from SARS-CoV-2 in complex with uridine-5′-monophosphate (1.82 Å). Accessed 21 December 2026.
5. RCSB Protein Data Bank. 7TX0: Crystal structure of SARS-CoV-2 nsp3 macrodomain in complex with ADP-ribose (0.84 Å) — auto-selected in error by the pipeline; scores discarded. Accessed 21 December 2026.
6. ChEMBL target CHEMBL4523582 (SARS-CoV-2 replicase polyprotein 1ab, component P0DTD1), verified live 21 December 2026. UniProt P0DTD1 (R1AB_SARS2).
7. PubChem compound records: tipiracil CID 6323266; NSC95397 CID 262093; trifluridine CID 6256. Accessed 21 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON and logs), including the discarded wrong-structure run and the corrected 6WLC benchmark with centre audit, are retained in the project workspace (`hidden_files/dock-HP-249-2026-12-21.json`, `dock-HP-249-2026-12-21-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
