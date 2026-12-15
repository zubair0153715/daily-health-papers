# The Amiloride Site Has No Pore Structure to Dock Into: ENaC, a Gamma-Subunit Dead End, and an Honest Negative

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-14 · **Health Papers Agent — Paper #211** (daily 5-paper run)

**Keywords:** ENaC; amiloride; epithelial sodium channel; SCNN1G; molecular docking; cryo-EM; hypertension; target audit

---

## Abstract

The epithelial sodium channel (ENaC) is the rate-limiting step for sodium reabsorption in the distal nephron, colon and airways, and amiloride blocks it at submicromolar concentrations — yet amiloride remains a modest, decades-old potassium-sparing diuretic, and no modern ENaC blocker has displaced it. We asked whether a standard computational pipeline could rank amiloride against known ENaC ligands at an experimental structure of the amiloride site. It could not. The pipeline resolved ENaC to the gamma subunit alone (UniProt P51170, SCNN1G), found no ChEMBL bioactivities for that subunit target (CHEMBL1628484, 0 records), verified amiloride in PubChem (CID 16231), and found no ligand-bound X-ray structure to dock into, so docking was skipped and no score was generated. Manual audit explains why: human ENaC is an alpha-beta-gamma heterotrimer, the amiloride site lies in the transmembrane pore formed by all three subunits, and the deposited cryo-EM structures do not resolve that pore — in 6BQN the transmembrane helices are built as poly-UNK because the density was not good enough to model them accurately, and 6WTH is the extracellular domain. Docking amiloride into an extracellular-domain structure, or into poly-UNK helices, would produce a number with no physical meaning, inside Vina's ±1–2 kcal/mol noise in any case. The next step is electrophysiology — two-electrode voltage clamp or patch clamp of alpha-beta-gamma ENaC with amiloride controls — not a docking run. This claim would be refuted if a pore-resolved ENaC structure with bound amiloride or a close analogue were deposited and re-docking at its audited centre separated blockers from inactive analogues by more than 2 kcal/mol.

---

## 1. Introduction

ENaC sits in the apical membrane of sodium-reabsorbing epithelia — distal nephron, distal colon and airways — and mediates electrogenic sodium reabsorption, with water following osmotically [1]. It is a heterotrimer of alpha, beta and gamma subunits in 1:1:1 stoichiometry, each with two transmembrane helices and a large extracellular domain, and it is activated by proteolytic cleavage that releases inhibitory peptides from the extracellular domain [2]. Gain-of-function mutations cause Liddle syndrome hypertension; loss of function causes salt wasting. Pharmacologically, ENaC is blocked by amiloride, a potassium-sparing diuretic used for decades, typically in combination products.

The amiloride site is known genetically, not structurally. Site-directed mutagenesis showed that residues in the pre-M2 segment of each subunit — the segment preceding the second transmembrane helix — determine amiloride block: cysteine substitution of beta-G525 or gamma-G537 increased the apparent inhibitory constant for amiloride more than 1,000-fold, and the corresponding alpha mutation increased it about 20-fold [3]. The model that follows is that amiloride binds within the channel lumen, at the extracellular face of the pore, interacting with the sodium permeation pathway [3]. Later modelling combined with terahertz spectroscopy placed amiloride in the transmembrane pore region, consistent with mutagenesis, but the ENaC models used were homology models built from acid-sensing ion channel templates, because the available ENaC structures covered the extracellular domain [4].

That gap is the subject of this paper. The question: can the standard LeadForge protocol — UniProtKB, ChEMBL, PubChem, RDKit PAINS/ADMET, AutoDock Vina at an experimental structure — rank amiloride against known ENaC ligands at the amiloride site?

**Falsifiable hypothesis:** a ligand-bound experimental ENaC structure exists whose bound-ligand centroid defines the amiloride-site centre, and Vina at that centre will rank amiloride ahead of comparator ligands by more than 2 kcal/mol. **Causal identification: association only** — and, as shown below, no association could even be computed, because no pore-resolved receptor exists in the deposited record.

## 2. Methods

### 2.1 Literature basis

Searched PubMed-indexed sources, the RCSB Protein Data Bank records as deposited (6BQN and 6WTH files inspected directly), ChEMBL and PubChem on 14 December 2026 for: ENaC structure and stoichiometry, amiloride binding-site mutagenesis, ENaC modelling studies, and any ligand-bound ENaC structure. The latest research-team digest (14 November 2026) contained no ENaC item. Every citation was verified against its publisher, PubMed or deposited-structure record. The Islamic literature sweep (see §7) checked the canon for the principle behind the policy recommendation; the primary text was read in a translated excerpt, and that gap is stated in §5.

### 2.2 Computation and structure audit

The standard pipeline was run exactly as specified: `run_docking.py --target "Epithelial sodium channel (ENaC)" --ref "amiloride"`. Every returned identifier was then audited: UniProt accession, gene and protein name; ChEMBL target and bioactivity count; PubChem verification of amiloride. Because the pipeline found no PDB structure, the two deposited human ENaC cryo-EM entries, 6BQN and 6WTH, were downloaded and inspected directly — title, molecule and chain composition, engineered-construct notes, heterogen records, and whether transmembrane pore residues are modelled as amino acids or as poly-UNK.

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) was run on amiloride by the pipeline: clean. Amiloride descriptors from the pipeline: MW 229.63, logP -1.29, formula C6H8ClN7O, zero Lipinski violations, Veber fail on polar surface area (TPSA 159.29 Å²) — a small, polar, charged-at-physiological-pH blocker, exactly the chemotype Vina handles worst.

### 2.4 Honesty limits

Docking is not activity; Vina noise is ±1–2 kcal/mol. **The central confounder, stated in bold: the amiloride site is a three-subunit transmembrane pore, and no deposited structure resolves it — docking into the extracellular domain measures the wrong site, and docking into poly-UNK helices measures a placeholder.** A second confounder is subunit resolution in databases: "ENaC" as a query resolves to one subunit (here gamma, SCNN1G), whose ChEMBL record has no bioactivities, because ENaC pharmacology belongs to the heterotrimer, not to any single chain. A third is protonation: amiloride's guanidinium-like group is charged, and standard Vina preparation does not model the pore's electrostatics, sodium occupancy, or the membrane potential that drives block.

## 3. Results

### 3.1 Pipeline outcome: one compound, no comparators, no receptor

| Step | Result |
|---|---|
| UniProtKB | P51170, epithelial sodium channel subunit gamma (SCNN1G), *Homo sapiens*, 649 residues |
| ChEMBL target | CHEMBL1628484, epithelial sodium channel subunit gamma |
| ChEMBL bioactivities | 0 — known-ligand retrieval: no_data |
| PubChem verification | amiloride CID 16231, formula C6H8ClN7O |
| Similarity screen | skipped (no known actives) |
| Leads ranked | 1 (amiloride itself, QUERY) |
| Docking | skipped — no_pdb_found |

Table 1. Pipeline audit trail for HP-195. No docking score was generated, and none is reported.

### 3.2 Structure audit: why there is nothing to dock into

PDB 6BQN, "Cryo-EM structure of ENaC", contains SCNN1A (chain A), SCNN1B (chain B) and an EGFP-SCNN1G chimera (chain C), all engineered. The deposited construct notes state plainly that the transmembrane helices have been built with poly-UNK since the density for the transmembrane domain is not good enough to accurately build a model. The amiloride site — pre-M2 segments of all three subunits at the pore [3] — is therefore not present as amino-acid coordinates. PDB 6WTH, "Full-length human ENaC ECD", contains the alpha, beta and gamma extracellular domains with Fab fragments; its heterogens are a sodium ion and N-acetylglucosamine glycans. It is an extracellular-domain structure: the pore is absent by design. This matches the published record — the 2018 human ENaC cryo-EM structure is the uncleaved channel dominated by its large extracellular domain, with a narrow transmembrane domain [2], and modelling studies since have had to borrow the transmembrane region from acid-sensing ion channel templates [4].

The hypothesis therefore fails on its first clause. There is no ligand-bound, pore-resolved ENaC structure, no bound-ligand centroid, and no defensible centre. Any score produced by forcing a centre into 6BQN poly-UNK helices or the 6WTH extracellular domain would be a fabrication with decimal places.

### 3.3 What the negative does and does not mean

It does not mean ENaC is undruggable — amiloride itself proves the pore is druggable, and mutagenesis maps the site to single residues [3]. It means the cheap computational shortcut does not exist for this target today: ranking new ENaC blockers requires either a pore-resolved structure or functional electrophysiology, and published docking on ENaC is homology-model docking whose scores inherit the template's uncertainty [4].

## 4. Discussion

### 4.1 The reframe: a database subunit is not a channel

The pipeline's gamma-subunit resolution is not a bug in the narrow sense — SCNN1G is a real ENaC subunit — but pharmacology lives in the heterotrimer. ChEMBL's empty gamma record and the absent PDB structure are the same fact seen twice: ENaC drug action is a property of an assembled, membrane-embedded, proteolytically regulated pore, and single-chain database records cannot represent it. Target audits for ion channels must check stoichiometry and domain coverage before any score is discussed.

### 4.2 Why a forced "win" would be meaningless

Had amiloride been docked into the 6WTH extracellular domain and scored, say, -7 kcal/mol, that number would describe a polar molecule in an extracellular cleft that mutagenesis says is not the blocking site [3]. The extracellular domain does contain regulatory sites — sodium self-inhibition and protease cleavage among them [2] — so an extracellular score could even look "interesting" while answering the wrong question. Refusing to generate the number is the correct result.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

Amiloride is PAINS-clean. The artefact risks in ENaC validation are functional: apparent block from cytotoxicity, from collapsing the sodium gradient, or from inhibiting Na+/K+-ATPase or Na+/H+ exchange (amiloride analogues are known Na+/H+ exchange inhibitors at higher concentrations). A credible assay therefore needs amiloride-sensitive current as the readout, washout recovery, and counter-screens — not a viability assay.

### 4.4 Testable hypotheses

1. **No deposited ENaC structure resolves the amiloride pore site with amino-acid coordinates and a bound blocker.** Falsifier: a PDB entry meeting that description.
2. **Functional potency ranks ENaC blockers; extracellular-domain docking does not.** Falsifier: voltage-clamp IC50 values for amiloride and analogues in alpha-beta-gamma ENaC, compared with any published extracellular-domain docking order; refuted if the docking order matches the functional order with resolved margins.
3. **Single-subunit database records systematically under-represent heteromeric channel pharmacology.** Falsifier: auditing other heteromeric channels in the same pipeline; refuted if ChEMBL bioactivities and ligand-bound structures are routinely found under single-subunit records.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain amiloride reference standard; confirm identity and purity. Stage 2 (weeks 3–6): establish alpha-beta-gamma ENaC expression (oocyte two-electrode voltage clamp or mammalian patch clamp, through collaboration if needed) and reproduce amiloride block as the internal control in every run. Stage 3 (weeks 7–9): concentration-response for amiloride and any candidate analogues, with washout and cytotoxicity counter-screen, n = 3 independent batches. Stage 4 (weeks 10–12): analysis against the pre-registered criterion (amiloride-sensitive IC50) and write-up including negatives. No patient material is proposed.

## 5. Limitations

1. **No docking measurement exists** — by design, after audit. This paper reports a negative, not a ranking.
2. **Structure audit is limited to deposited entries** 6BQN and 6WTH inspected directly, plus the pipeline's X-ray search; a future cryo-EM pore structure would change the conclusion.
3. **No comparator ligands** could be retrieved, because the gamma-subunit ChEMBL record is empty.
4. **Amiloride descriptors are pipeline-computed** (RDKit), not measured.
5. **No Pakistan data** on ENaC-blocker use, Liddle syndrome, or resistant hypertension were generated.
6. **Islamic canon gap.** The maqasid principle in §7 rests on Al-Ghazali's *Al-Mustasfa* read in a translated excerpt, not the full Arabic text; Al-Shatibi's *Al-Muwafaqat* was not read in full, and classical medical works contain no account of ion channels and were not mined for one.

## 6. Conclusion

ENaC is a validated, amiloride-sensitive target whose blocking site is mapped by mutagenesis to the three-subunit transmembrane pore — and that pore is not resolved in any deposited structure: 6BQN models its transmembrane helices as poly-UNK and 6WTH is extracellular domain only. The pipeline correctly generated no score. Any "better than amiloride by docking" claim should be rejected unless it names a pore-resolved structure and an audited centre. The next step is electrophysiology with amiloride controls.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP).** Decision: what evidence to require for any future ENaC-blocker claim in hypertension or cystic-fibrosis-adjacent indications. **Exact change: require functional channel data (amiloride-sensitive current, concentration-response, washout) and reject docking-only claims for ENaC, because no pore-resolved structure exists to dock into; a score against the extracellular domain is evidence about the wrong site.** Reversal condition: if a pore-resolved, blocker-bound ENaC structure is deposited and a docking protocol is validated against functional IC50 values, computational evidence can be admitted as supporting, not primary, evidence. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: what to teach from this run. **Exact change: teach domain-coverage auditing — reading the deposited construct notes for poly-UNK helices and extracellular-domain-only entries — as a compulsory step before docking any ion channel.** The Islamic principle behind both recommendations is *hifz al-nafs* (preservation of life) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). Registering or teaching a claim built on a structure that does not contain the drug site fails that test. Ion-channel biophysics has no classical precedent and none is claimed; the principle governs the decision, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. Epithelial sodium channel subunit gamma (SCNN1G), UniProt P51170. https://www.uniprot.org/uniprotkb/P51170/entry
2. Noreng S, et al. Structure of the human epithelial sodium channel by cryo-electron microscopy. eLife. 2018;7:e39340. doi:10.7554/eLife.39340. PMID: 30251954.
3. Schild L, et al. Identification of amino acid residues in the alpha, beta, and gamma subunits of the epithelial sodium channel (ENaC) involved in amiloride block and ion permeation. J Gen Physiol. 1997;109(1):15–26. doi:10.1085/jgp.109.1.15. PMID: 8997662.
4. Mernea M, et al. Epithelial Sodium Channel Inhibition by Amiloride Addressed with THz Spectroscopy and Molecular Modeling. Molecules. 2022;27(10):3271. doi:10.3390/molecules27103271. PMID: 35630748.

## Data availability

All pipeline output reported here is in `hidden_files/dock-HP-195-2026-12-14.json` (UniProt P51170; ChEMBL CHEMBL1628484, 0 bioactivities; amiloride PubChem CID 16231; docking skipped, no_pdb_found). Deposited files `hidden_files/6BQN.pdb` and `hidden_files/6WTH.pdb` were inspected directly. No additional data were generated.
