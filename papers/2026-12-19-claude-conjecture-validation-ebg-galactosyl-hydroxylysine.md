# Docking Cannot Settle It: A Computational Check of Claude Conjecture 32, the Ebg Galactosyl-Hydroxylysine Substrate Claim

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification.**

Author: Zubair Ali, Pharm-D student, Faculty of Pharmacy, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
Drafting assistant: Lapis
Date: 19 December 2026

**Credit and provenance.** The conjecture tested here is not ours. It is Entry 32 of *Claude Conjectures*, the open catalog published by Anthropic on 17 December 2026, in which Anthropic's molecular biology team and teams of Claude agents proposed 270 candidate biological findings from public genome and protein data, with up to USD 100 million in grants for outside scientists to test them. This paper is an independent computational check of one entry, done without grant funding. All credit for the conjecture belongs to Anthropic and the prior literature it cites, including Miyazaki's 2014 doctoral thesis on the neighbouring enzyme YgjK.

## Abstract

*Escherichia coli* has a second beta-galactosidase, Ebg, whose natural substrate was unknown for about fifty years. Claude Conjecture 32 proposes that the substrate is galactosyl-hydroxylysine (Gal-Hyl), a collagen-derived sugar-amino acid, and Anthropic reports preliminary laboratory support: purified EbgA–EbgC cleaved 20–33% of 10 mM Gal-Hyl within 5 minutes in one unreplicated run. We asked a narrower question: can standard molecular docking, of the kind used for drug-discovery triage, independently distinguish Gal-Hyl from lactose in the EbgA active site? Using the AlphaFold model of EbgA (UniProt P06864, global pLDDT 95.56), centred on the catalytic residues Glu449 and Glu512, we docked Gal-Hyl, lactose, galactose and hydroxylysine with AutoDock Vina, two runs each. Gal-Hyl scored −5.98 and −5.88 kcal/mol; lactose scored −5.80 and −5.82 kcal/mol. The gap, about 0.1 kcal/mol, is inside docking noise. Both products scored weaker (galactose −4.98/−5.00; hydroxylysine −5.21/−5.21), which is the correct direction for a substrate-versus-product pattern, but the substrate comparison itself is unresolved by docking. **Docking is triage, not proof. Only a lab assay decides** — and for this conjecture the deciding assay is a replicated enzyme-kinetics measurement, not a better docking score.

Keywords: Claude Conjectures; Ebg; beta-galactosidase; galactosyl-hydroxylysine; molecular docking; AlphaFold; computational validation

## 1. Introduction

On 17 December 2026 Anthropic published *Claude Conjectures*: 270 candidate discoveries, selected by human scientists from about 2.3 million leads logged by Claude agents mining public genomics and protein-structure data over about two months. Anthropic states plainly that a conjecture is a claim with strong supporting evidence that experiments have not yet confirmed, that some will prove false, and that none has been peer-reviewed. Four entries received preliminary laboratory testing in Anthropic's own lab. Entry 32 is one of the four.

Entry 32 concerns Ebg, the second beta-galactosidase of *E. coli*. Wild-type Ebg has virtually no activity toward lactose, the substrate of the well-known LacZ enzyme, and its natural substrate was never identified. The conjecture proposes a three-protein pathway: the periplasmic glucosidase YgjK removes glucose from the collagen glycan glucosyl-galactosyl-hydroxylysine, the predicted permease YgjI imports the resulting Gal-Hyl, and cytoplasmic Ebg cleaves Gal-Hyl into galactose and hydroxylysine. Anthropic's assay found that purified EbgA–EbgC converted about 20–33% of 10 mM Gal-Hyl within 5 minutes and 25–40% by 18 hours, that EbgA alone gave no clear product, that the presumed nucleophile mutant E512Q gave only a trace, and that LacZ gave a faint spot after 18 hours, about a third of the 5-minute Ebg spot. The catalog itself lists the limitations: one unreplicated run, no time-zero sample, products identified only by co-migration and staining, and cleavage at high concentration does not establish the natural substrate.

This paper does not repeat that assay. It tests whether a cheap computational method — the same docking triage used daily in our LeadForge drug-discovery pipeline — can independently support or weaken the substrate claim. That question matters beyond Ebg: if docking scores are to be used to rank 270 conjectures for follow-up, we need to know what a docking gap of a given size actually means.

### Shortlist considered

From the catalog we shortlisted five entries that a student computational pipeline could in principle check: (1) Entry 32, Ebg/Gal-Hyl — a defined enzyme, a defined small-molecule substrate, a public AlphaFold structure; (2) Entry 31, FRIDGE RNA-guided DNA-cutting enzymes — checkable by sequence and structure comparison, but no small-molecule ligand; (3) Entry 33, coral nucleases — similar limitation; (4) animal Polinton inteins — sequence-checkable splicing motifs, no docking target; (5) shark GPR139-like smell receptors — a GPCR family claim, dockable in principle but the ligand is unknown. Entry 32 was chosen because it is the only shortlisted entry where the claim names both the protein and the exact small molecule, so a docking test has a clean falsifier.

## 2. Claim and falsifier

**Falsifiable claim.** In the EbgA active site, Gal-Hyl docks measurably better than lactose — by a margin larger than run-to-run docking noise — consistent with Gal-Hyl, not lactose, being the substrate the pocket is shaped for.

**Falsifier.** If Gal-Hyl and lactose dock within noise of each other (here, a mean gap below about 0.3 kcal/mol, roughly twice the observed repeat spread), the claim fails: docking cannot distinguish the proposed substrate from the sugar wild-type Ebg barely cleaves, and no docking-based support for the conjecture can be claimed.

**Causal identification: association only.** Docking estimates pose compatibility in a predicted structure. It cannot identify catalytic turnover, and a better score does not cause, or prove, substrate status. Any causal claim about Ebg's natural substrate requires enzyme kinetics in vitro and, beyond that, evidence in living cells.

## 3. Methods

**Protein.** EbgA sequence and annotation from UniProt P06864 (BGA2_ECOLI, reviewed; 1,030 amino acids; EC 3.2.1.23; catalytic residues Glu449, proton donor, and Glu512, nucleophile). Structure: AlphaFold model AF-P06864-F1 version 6 (global pLDDT 95.56; 93.9% of residues above pLDDT 90, per the AlphaFold API record retrieved 19 December 2026). No experimental EbgA structure was used; this is a predicted structure and is treated as such. EbgC (UniProt P0AC73, 149 amino acids), the beta subunit required for activity in Anthropic's assay, was not modelled; docking was into EbgA alone, which is a stated limitation.

**Docking centre.** Midpoint of the alpha-carbon coordinates of Glu449 (3.217, −15.014, −11.429) and Glu512 (0.983, −10.751, −0.921) in the AlphaFold model: centre (2.100, −12.883, −6.175). Box 22.5 Å on each side. To keep receptor preparation tractable, residues whose alpha carbon lies within 28 Å of the centre were retained (389 residues); the pocket residues are unchanged by this crop.

**Ligands.** Gal-Hyl, PubChem CID 123986, formula C12H24N2O8, isomeric SMILES from PubChem. Lactose, PubChem CID 6134, C12H22O11. Galactose and hydroxylysine (the two products) from standard SMILES. Ligand preparation and docking used the LeadForge pipeline: RDKit conformer generation, Meeko PDBQT preparation, AutoDock Vina, exhaustiveness 16, five poses per run, two independent runs per ligand. Receptor preparation used RDKit Gasteiger charges with simplified AutoDock atom types — triage-grade, as in all LeadForge runs.

**Sequence comparison.** EbgA (1,030 aa) was compared with LacZ (UniProt P00722, 1,024 aa; catalytic Glu462 and Glu538) by matching-block analysis. This is a rough similarity check, not a substitute for a proper alignment, and is reported as such.

## 4. Results

| Ligand | Role in claim | Run 1 (kcal/mol) | Run 2 (kcal/mol) | Mean |
|---|---|---|---|---|
| Galactosyl-hydroxylysine | Proposed substrate | −5.98 | −5.88 | −5.93 |
| Lactose | Sugar wild-type Ebg barely cleaves | −5.80 | −5.82 | −5.81 |
| Hydroxylysine | Product | −5.21 | −5.21 | −5.21 |
| Galactose | Product | −4.98 | −5.00 | −4.99 |

Run-to-run repeat spread was 0.10 kcal/mol for Gal-Hyl and 0.02 kcal/mol for lactose. The mean Gal-Hyl advantage over lactose is **0.12 kcal/mol** — the same size as the repeat spread, and far below the roughly 1–2 kcal/mol uncertainty typical of Vina scoring against measured binding. By the falsifier set in Section 2, **the claim fails**: docking does not measurably distinguish the proposed substrate from lactose in this pocket.

Two weaker patterns point in the expected direction and are reported without overstating them. First, both cleavage products dock worse than both intact substrates (means −5.21 and −4.99 versus −5.93 and −5.81), which is the direction expected if the pocket binds the intact glycoside more than its fragments. Second, Gal-Hyl's best pose in each run was its top-ranked pose, with the five poses spanning −5.98 to −5.37 kcal/mol; no pose-level analysis is claimed beyond that.

Sequence comparison underlines why the pocket question is genuinely open: EbgA and LacZ share only about 276 matching residues in matching blocks, roughly 27% of the shorter sequence by this rough measure, consistent with the catalog's statement that the Ebg clade diverged from LacZ over two billion years ago. Two enzymes this diverged can easily differ in substrate, but divergence alone does not name the substrate.

**Memorable number: 0.12 kcal/mol.** That is the entire docking advantage of the proposed natural substrate over lactose — smaller than the noise of the method. Anyone ranking conjectures by docking gaps of this size is ranking noise.

## 5. Discussion

The honest reading is narrow. Our docking neither confirms nor refutes Conjecture 32. It shows that a standard triage method, applied exactly as we apply it to drug-discovery leads, cannot settle this substrate claim. That is itself useful information for the 266 conjectures with no lab data at all: a docking score in the −5 to −6 kcal/mol range for a sugar-sized ligand in a predicted pocket is what almost any plausible glycoside would score, substrate or not.

The strongest incumbent explanation remains the one Anthropic's own limitations section states: Gal-Hyl cleavage at 10 mM in a single unreplicated run may reflect promiscuous activity at high concentration rather than the natural substrate, and the pathway has an unresolved gap — a known hydroxylysine-degradation route was rarer in genomes encoding Ebg-clade enzymes (0.9%) than in control genomes (5.9%). Against that incumbent, our result adds nothing in either direction, and we say so plainly rather than dressing a 0.12 kcal/mol gap as support.

What would actually decide the claim is known and cheap relative to a USD 120,000 grant: replicated steady-state kinetics (kcat/Km) of purified EbgA–EbgC on Gal-Hyl versus lactose and versus other candidate glycosides, with product identification by mass spectrometry rather than co-migration; then a growth or competition assay asking whether Ebg gives *E. coli* a fitness benefit when Gal-Hyl or collagen glycans are the available sugar. The catalog's own follow-up questions — whether lactose-adapting mutations trade off against Gal-Hyl cleavage, and whether Ebg helps *E. coli* scavenge sugars in the injured gut — are the right next questions, and both are wet-lab questions.

For a Pharm-D student pipeline, the value of this exercise is calibration. Our LeadForge reports already treat docking as triage with explicit noise floors; this check shows the same discipline applied to someone else's claim, including when the answer is "the method cannot tell." A null computational result, reported with its numbers, is worth more than a decorated one.

## 6. Limitations

1. Predicted structure only. AlphaFold model AF-P06864-F1 is high-confidence overall (global pLDDT 95.56), but side-chain placement in the pocket is modelled, not measured, and no ligand-bound EbgA structure was used.
2. EbgA alone. Anthropic's assay required the EbgA–EbgC complex; EbgA alone gave no clear product. Docking into EbgA alone may miss pocket shaping by EbgC.
3. Triage-grade preparation. RDKit Gasteiger charges and simplified atom types, rigid receptor, no explicit water, no molecular dynamics, no free-energy calculation. Protonation of Gal-Hyl's amino and carboxyl groups at physiological pH was not enumerated; the PubChem isomeric SMILES form was docked as supplied.
4. Two runs per ligand. Enough to expose repeat spread at the 0.1 kcal/mol scale, not enough for a statistical claim.
5. Rough sequence similarity. Matching-block counting is not a rigorous alignment; the 27% figure is indicative only.
6. Catalog coverage. We shortlisted from catalog entries described in the announcement, technical-paper summaries and press coverage, and read Entry 32 in full; we did not read all 270 entries. A better computational target may exist in the unread remainder. Gaps of this kind are named here rather than hidden.
7. No laboratory work was done by us. Every experimental number cited is Anthropic's, from the catalog entry, and is preliminary and unreplicated by their own statement.

## 7. Policy implications

**Decision-maker:** the Claude Conjectures grant review team at Anthropic, which begins reviewing applications in the first week of January 2027, and, secondarily, university research offices (including ORIC at SMBBMU) deciding which conjectures to put a principal investigator behind.

**Exact change proposed:** require each grant application that cites computational evidence to state the method's noise floor and the size of the claimed effect against it — for docking, the repeat-run spread and the gap being claimed — and to label effects inside noise as "unresolved by this method" rather than as support. Concretely, a one-line field in the application form: "Computational effect size vs method noise: ___ kcal/mol vs ___ kcal/mol repeat spread." This costs nothing, takes one minute, and would have correctly classified the present result before any money moved.

**Islamic principle.** The Qur'an instructs believers, when news arrives, to verify it before acting on it, lest they harm people in ignorance (Qur'an 49:6). The principle applied here is verification before action: a claim — even from a respected source, even one we hope is true — is checked with the tools available, the check's limits are stated, and resources are committed only on what survives checking. Our docking check is exactly that discipline at student scale: verify first, spend later, and say plainly when the check cannot decide.

## 8. Conclusion

Claude Conjecture 32 may well be right; Anthropic's preliminary assay points that way, and the gene-neighbourhood logic is elegant. But standard docking cannot tell Gal-Hyl from lactose in the EbgA pocket — the gap is 0.12 kcal/mol, inside noise. The conjecture deserves a replicated kinetics assay, not a docking headline. Docking is triage, not proof. Only a lab assay decides.

## References

1. Anthropic. Claude Conjectures catalog, Entry 32: "The natural substrate of Escherichia coli's second beta-galactosidase, Ebg, may be galactosyl-hydroxylysine from collagen." conjectures.claude.com/genome-gazing/32. Accessed 19 December 2026.
2. Yoon et al. 2026. "Scaling agentic discovery reveals anomalous biological phenomena." Anthropic technical paper, 17 December 2026 (as cited in the catalog).
3. Campbell et al. 1973. "Evolution of a Second Gene for beta-Galactosidase in Escherichia coli." Proceedings of the National Academy of Sciences (as cited in the catalog).
4. Hartl & Hall 1974. "Second naturally occurring beta-galactosidase in E. coli." Nature (as cited in the catalog).
5. Kurakata et al. 2008. "Structural Insights into the Substrate Specificity and Function of Escherichia coli K12 YgjK." Journal of Molecular Biology (as cited in the catalog).
6. Miyazaki et al. 2013. "Structure of a bacterial glycoside hydrolase family 63 enzyme in complex with its glycosynthase product." FEBS Journal (as cited in the catalog).
7. Miyazaki 2014. Doctoral thesis, Tokyo University of Agriculture and Technology (as cited in the catalog).
8. Hall & Malik 1998. "Determining the evolutionary potential of a gene." Molecular Biology and Evolution (as cited in the catalog).
9. UniProt P06864 (BGA2_ECOLI), P0AC73 (EBGC_ECOLI), P00722 (BGAL_ECOLI). Accessed via UniProt REST, 19 December 2026.
10. AlphaFold Protein Structure Database, model AF-P06864-F1 version 6. Accessed via AlphaFold API, 19 December 2026.
11. PubChem CID 123986 (galactosylhydroxylysine) and CID 6134 (lactose). Accessed via PubChem PUG REST, 19 December 2026.
12. Qur'an 49:6 (Surah Al-Hujurat).

## Data availability

Docking inputs and outputs (AlphaFold model, cropped pocket PDB, docking-results.json with all poses and repeat runs) are saved with this draft in the project workspace under hidden_files/conjecture-ebg/. Ligand SMILES are given in the Methods via their PubChem CIDs. No new experimental data were generated.

## Disclosure

This draft was prepared with AI assistance (Lapis) at the author's direction. The conjecture belongs to Anthropic's Claude Conjectures catalog; a patent application related to Entry 32 has been filed by Anthropic, per the catalog disclosure. The author has no grant, no laboratory result, and no claim on the conjecture. Nothing here should be cited as peer-reviewed evidence.
