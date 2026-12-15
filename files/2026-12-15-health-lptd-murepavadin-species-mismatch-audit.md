# Murepavadin Does Not Dock to Escherichia coli LptD: A Species, Site and Structure Audit of a Pseudomonas-Specific Antibiotic

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-15 · **Health Papers Agent — Topic HP-161** (daily 5-paper run)

**Keywords:** LptD; murepavadin; POL7080; Escherichia coli; Pseudomonas aeruginosa; lipopolysaccharide transport; molecular docking; target audit

---

## Abstract

Lipopolysaccharide (LPS) transport is essential in most Gram-negative bacteria, and LptD is the outer-membrane insertase that completes LPS assembly, so pairing Escherichia coli LptD with murepavadin looks like a routine docking topic. It is not. Murepavadin (POL7080) is a Pseudomonas-specific macrocyclic peptidomimetic, largely inactive against other Gram-negative bacteria, and its binding site is the periplasmic beta-jellyroll region of Pseudomonas LptD, including a Pseudomonas-characteristic N-terminal insert — not the beta-barrel pore that most E. coli structures show. We ran the standard LeadForge pipeline for E. coli LptD against murepavadin and audited every identifier it returned. UniProt resolved correctly to E. coli K-12 LptD (P31554, 784 residues) and PubChem verified murepavadin (CID 91824766, C73H112N22O16, MW 1553.84), but the ChEMBL target was human maltase-glucoamylase (CHEMBL2074, 0 bioactivities), and the structure selected for docking, PDB 9Y0P, is Escherichia coli DsbA in complex with a short LptD-derived peptide, not LptD itself. Docking was therefore skipped (no_ligand_site) and no score was generated. Manual audit confirms no rescue: the classic E. coli LptD-LptE structure 4RHB is truncated (residues 203-784), lacks the periplasmic region where this drug class binds, and contains only chloride and sodium ions; murepavadin itself, at 1.55 kDa with 22 hydrogen-bond donors and a polar surface area of 618 square angstroms, is far outside the small-molecule regime AutoDock Vina was built for, inside a noise margin of plus or minus 1-2 kcal/mol in any case. Intravenous murepavadin is also investigational and unapproved: its phase 3 PRISM pneumonia trials were closed in 2019 for excess acute kidney injury. The next step is a species-controlled MIC and LptA-competition assay, not a docking run. This claim would be refuted if murepavadin showed reproducible, LptD-dependent activity against E. coli at concentrations comparable to its anti-Pseudomonas activity, with binding localised to E. coli LptD by an orthogonal method.

---

## 1. Introduction

The Gram-negative outer membrane is an asymmetric bilayer: phospholipid inside, lipopolysaccharide outside. That LPS leaflet is a permeability barrier against detergents and many antibiotics, and building it requires moving LPS from the inner membrane, across the periplasm, and into the outer leaflet of the outer membrane [2]. Seven essential Lpt proteins do this work. LptB2FG extracts LPS at the inner membrane, LptC and LptA form a periplasmic bridge, and the LptD-LptE complex in the outer membrane inserts LPS at the surface [2, 9]. Because the pathway is essential in most Gram-negative bacteria and has no human equivalent, it is an attractive antibiotic target class [2]. The need is real: the WHO Bacterial Priority Pathogens List 2024 places carbapenem-resistant and third-generation-cephalosporin-resistant Enterobacterales — the order that includes *Escherichia coli* — in the critical tier, and carbapenem-resistant *Pseudomonas aeruginosa* in the high tier [1].

Murepavadin, also known as POL7080, is the best-known drug to reach clinical testing against this machinery. It is a backbone-cyclised, 14-residue peptidomimetic derived from the host-defence peptide protegrin I, and it was the first member of the outer-membrane-protein-targeting antibiotic class [3, 5]. The discovery paper is explicit about its spectrum: nanomolar activity against *Pseudomonas* spp., and largely inactive against other Gram-negative and Gram-positive bacteria [3]. Genetic and biochemical work identified LptD as its target [3], and later photolabelling showed the compound cross-links to the periplasmic segment of *P. aeruginosa* LptD — the beta-jellyroll domain plus an N-terminal insert domain characteristic of *Pseudomonas* spp. [4]. A December 2025 preprint reporting five cryo-EM structures of *E. coli* and *P. aeruginosa* LptDEM complexes with murepavadin and the broader-spectrum peptide thanatin reaches the same conclusion from structure: both compounds target the distal beta-jellyroll edge of LptD and block the interaction with the bridge protein LptA, but murepavadin engages through side-chain interactions that explain its species specificity, whereas thanatin binds by beta-sheet augmentation and is broader [10]. That preprint is not peer-reviewed and is cited here as a preprint, not as settled fact.

So the topic as posed — *E. coli* LptD, reference drug murepavadin, dock leads and compare — contains its own confounder. The reference drug does not act on the named species, does not bind the domain most *E. coli* structures display, and is not a small molecule. This paper asks whether the standard pipeline notices.

**Falsifiable hypothesis:** the standard LeadForge protocol (UniProtKB, ChEMBL, PubChem, RDKit PAINS/ADMET, AutoDock Vina at an experimental structure) can rank murepavadin at an *E. coli* LptD structure whose bound-ligand centroid defines a defensible centre. **Causal identification: association only** — and, as shown below, no association could even be computed, because the pipeline's ChEMBL and PDB resolutions were both wrong and the correct structures do not contain the drug's site in a dockable form.

## 2. Methods

### 2.1 Literature basis

Searched PubMed-indexed sources, RCSB Protein Data Bank records, ChEMBL and PubChem on 15 December 2026 for: murepavadin spectrum, target and clinical status; LptD structure and domain architecture in *E. coli*, *P. aeruginosa*, *Shigella flexneri* and *Salmonella*; the murepavadin and thanatin binding site; and any ligand-bound LptD structure. Every citation was verified against its publisher, PubMed or deposited-structure record. The Islamic literature sweep (see §7) checked the canon for the principle behind the policy recommendation; the primary text was read in a translated excerpt, and that gap is stated in §5.

### 2.2 Computation and structure audit

The standard pipeline was run exactly as specified: `run_docking.py --target "LPS-assembly protein LptD" --ref "murepavadin"`, with the LeadForge stack (UniProtKB, ChEMBL, PubChem, RDKit, Vina). Every returned identifier was then audited by hand: UniProt accession, gene, organism and length; ChEMBL target identity and organism; PubChem verification of murepavadin; and the PDB entry the docking step selected — its title, molecule composition, organism and heterogens. Because the pipeline skipped docking, the deposited LptD structures that a forced run would most likely have used were also audited directly: 4RHB (*E. coli* LptD-LptE), 4N4R (*Salmonella* Typhimurium LptD-LptE), 4Q35 (*S. flexneri* LptD-LptE), 8H1S (*P. aeruginosa* apo-LptDE) and the 2025 *E. coli* LptDEM cryo-EM entries (for example 9IA5) [7-9, 12].

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) was run on murepavadin by the pipeline: clean, no alerts. Pipeline descriptors: MW 1553.84, logP -6.83, formula C73H112N22O16, 22 hydrogen-bond donors, 22 acceptors, TPSA 617.98 Å², 21 rotatable bonds, three Lipinski violations, Veber fail. These numbers describe a large, highly polar, multiply aminated macrocycle — a peptide-like antibiotic, not a Vina ligand. A PAINS-clean result for such a molecule carries almost no information; the artefact risks in this class are aggregation, membrane perturbation and non-specific binding to LPS itself, none of which a PAINS filter sees.

### 2.4 Honesty limits

Docking is not activity; Vina noise is ±1–2 kcal/mol even for well-behaved small molecules in a defined pocket. **The central confounder, stated in bold: murepavadin is Pseudomonas-specific, its site is the periplasmic beta-jellyroll edge of Pseudomonas LptD, and the topic names E. coli — docking it into an E. coli beta-barrel measures the wrong species, the wrong domain and the wrong site at once.** Three further confounders compound it. First, database resolution: a target-name search can return a wholly unrelated ChEMBL target, and a structure search can return a complex in which LptD appears only as a short peptide. Second, construct truncation: the classic *E. coli* structure lacks the periplasmic region entirely. Third, ligand class: Vina's scoring function and search were built for drug-like small molecules; a 1.55 kDa macrocycle with 22 donors, several protonated amines and a pre-organised beta-hairpin conformation is outside that regime, and any score would be dominated by size and contact count rather than by the specific side-chain interactions that make the drug species-specific [10].

## 3. Results

### 3.1 Pipeline outcome: right protein, wrong ChEMBL target, wrong structure, no score

| Step | Result | Audit |
|---|---|---|
| UniProtKB | P31554, LPS-assembly protein LptD, *E. coli* K-12, 784 residues, gene *lptD* | Correct |
| ChEMBL target | CHEMBL2074, maltase-glucoamylase, *Homo sapiens* | **Wrong protein, wrong organism** |
| ChEMBL bioactivities | 0 — known-ligand retrieval: no_data | Meaningless: counted against a human digestive enzyme |
| PubChem verification | murepavadin CID 91824766, C73H112N22O16 | Correct |
| Similarity screen | skipped (no known actives) | Follows from the ChEMBL error |
| Leads ranked | 1 (murepavadin itself, QUERY) | No comparators exist in this run |
| Docking | skipped — no_ligand_site, PDB 9Y0P | See §3.2 |

Table 1. Pipeline audit trail for HP-161. No docking score was generated, and none is reported.

The ChEMBL failure deserves emphasis because it is silent. The target list returned for "LPS-assembly protein LptD" was headed by human maltase-glucoamylase and continued with other unrelated human and nematode proteins; the pipeline took the first entry, found zero bioactivities, and reported no_data. Read uncritically, that looks like "no known LptD ligands in ChEMBL". It is nothing of the kind — it is a count against the wrong protein. Any paper that reported the zero without naming CHEMBL2074 would be laundering a search error into a biological claim.

### 3.2 Structure audit: 9Y0P is DsbA, and 4RHB does not contain the site

PDB 9Y0P, the entry the docking step selected, is titled "Crystal structure of *Escherichia coli* DsbA C33A mutant in complex with a peptide derived from LptD — Binding mode I" [13]. Its molecules are the thiol:disulfide interchange protein DsbA, a short LptD-derived peptide, glycerol, nitrate and sulfate. LptD is present only as a peptide fragment bound to a folding enzyme. There is no LptD barrel, no jellyroll, no murepavadin site, and no drug-like heterogen whose centroid could define a centre — glycerol, nitrate and sulfate are crystallisation additives, and centring a grid on any of them would be the detergent-and-ion centre error this series has flagged before. The pipeline's no_ligand_site skip was the right outcome reached through a wrong structure: it refused to dock, but only because the wrong protein happened to have no usable ligand.

Forcing the run onto the best-known *E. coli* structure would not rescue it. PDB 4RHB is the *E. coli* K-12 LptD-LptE complex at 3.35 Å, but the LptD construct covers residues 203-784 of the 784-residue protein [12]. The first 202 residues — the periplasmic beta-jellyroll region where this drug class binds [4, 10] — are absent by design, because the construct was built to show the 26-stranded beta-barrel with LptE plugged inside it, the architecture first reported for *Salmonella* (4N4R, 2.8 Å) and *Shigella* (4Q35, 2.4 Å) LptD-LptE [7, 8]. Its only heterogens are chloride and sodium ions [12]. The 2025 cryo-EM work on the *E. coli* LptDEM holo-complex (for example 9IA5, 2.63 Å) shows the fuller assembly, including LptM at the lateral gate and a contracted-to-extended switch at the beta-taco/beta-barrel interface [9] — valuable mechanistic structures, but still *E. coli*, still without murepavadin bound in a form Vina could use, and still the wrong species for this reference drug. The *P. aeruginosa* apo-LptDE structure 8H1S (3.28 Å) at least has the right organism and a 924-residue LptD, reflecting the Pseudomonas insert [4]; it has no bound murepavadin in the deposited record audited here. The December 2025 preprint's cryo-EM complexes are, if they hold up in peer review, the first structures that actually show where murepavadin sits [10] — and what they show is a protein-protein-interaction edge, the distal beta-jellyroll surface that normally engages LptA, not a small-molecule pocket.

The hypothesis therefore fails on every clause. There is no *E. coli* LptD structure with a bound murepavadin-like ligand, no defensible centre, and no ligand in this pairing that Vina can meaningfully score. A number produced by forcing murepavadin into the 4RHB barrel, or onto a sulfate ion in 9Y0P, would be a fabrication with decimal places.

### 3.3 The reference drug's own status: investigational, and its trials were closed

Murepavadin must be described as investigational and unapproved, not as an established antibiotic. Intravenous murepavadin reached phase 3 in hospital-acquired and ventilator-associated *P. aeruginosa* pneumonia (the PRISM-MDR and PRISM-UDR studies). Enrolment was put on voluntary hold in May 2019 after a higher-than-expected frequency of acute kidney injury, signalled by rising serum creatinine, and on 17 July 2019 Polyphor closed both studies; 28-day mortality in PRISM-MDR was 30.0% in the murepavadin arm against 37.5% in the control arm [6]. No efficacy readout from either trial has been published in a peer-reviewed journal, and no regulator has approved the drug. Any "better than murepavadin" claim therefore benchmarks against a compound whose clinical benefit was never demonstrated and whose development was stopped for kidney toxicity — a second reason, independent of the species mismatch, to refuse the framing.

### 3.4 What the negative does and does not mean

It does not mean LptD is undruggable. Murepavadin itself proves the Pseudomonas protein can be engaged with nanomolar, species-specific potency [3, 5], thanatin engages the *E. coli* Lpt machinery at the LptA-LptD interface [11], and the 2025 holo-complex structures expose conformational states and accessory subunits (LptM, LptY) that were invisible in the truncated barrel constructs [9]. It means the cheap computational shortcut does not exist for this pairing: ranking candidate LptD ligands requires species-matched structures of the periplasmic jellyroll edge, peptide-aware methods, and functional assays — not a small-molecule docking run against whichever PDB entry a name search returns first.

## 4. Discussion

### 4.1 The reframe: three mismatches, each sufficient alone

This run failed three independent audits. Species: the drug is Pseudomonas-specific and largely inactive against other Gram-negative bacteria, including by implication *E. coli* [3]. Site: the drug binds the periplasmic beta-jellyroll edge and blocks LptA engagement [4, 10], while the available *E. coli* crystal construct shows the beta-barrel and deletes the jellyroll [12]. Identity: the pipeline's ChEMBL target was a human enzyme and its PDB entry was a DsbA complex, so even the bookkeeping layer was describing different molecules from the ones in the title. Any one mismatch invalidates a docking comparison; together they show why target auditing — organism, construct boundaries, heterogen identity, ligand class — has to precede scoring, not follow it. A pipeline that reports a score before these checks is not fast; it is unguarded.

### 4.2 Why a forced "win" would be meaningless

Had murepavadin been forced into the 4RHB barrel and scored, say, -11 kcal/mol, that number would mostly record that a 1.55 kDa molecule makes many contacts inside a 26-stranded barrel lumen that in life is plugged by LptE [7, 8]. It would not record binding to the jellyroll edge, would not explain Pseudomonas specificity, and would not predict an MIC in any species. Worse, its size would make it "beat" almost any genuine small-molecule comparator in the same grid, manufacturing a lead ranking out of molecular weight. Refusing to generate the number is the correct result, and reporting why — wrong species, wrong domain, wrong ChEMBL target, wrong PDB entry — is the paper.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

Murepavadin is PAINS-clean, and that fact should not be over-read. For cationic peptide-like antibiotics the artefact risks are different: binding to LPS itself rather than to LptD, membrane perturbation at high concentration, aggregation, and apparent activity that tracks with outer-membrane permeabilisation rather than target engagement. Thanatin's literature carries exactly this tension — Lpt-complex targeting in one set of experiments [11], outer-membrane disruption and LPS release in another. A credible validation therefore needs species controls (*P. aeruginosa* as the positive-control organism, *E. coli* as the test organism), an LPS-binding counter-screen, a membrane-permeability readout, and a target-engagement assay such as competition with LptA for the jellyroll edge [10], not a viability assay alone.

### 4.4 Testable hypotheses

1. **Murepavadin has no LptD-dependent activity against *E. coli* at concentrations near its anti-Pseudomonas potency.** Falsifier: reproducible MICs against wild-type *E. coli* within, say, fourfold of *P. aeruginosa* MICs in the same assay, abolished or shifted by *lptD* mutations at the jellyroll edge.
2. **Name-based target resolution in this pipeline silently returns wrong ChEMBL targets and wrong PDB entries for membrane-protein complexes.** Falsifier: re-running the audit across other Lpt and outer-membrane targets; refuted if organism, protein identity and construct coverage are routinely correct without manual checking.
3. **The beta-jellyroll edge, not the barrel lumen, is the tractable site for peptide-class LptD inhibitors.** Falsifier: a peer-reviewed ligand-bound structure, or resistance mutations mapping to the barrel lumen rather than the jellyroll edge, for murepavadin-class compounds.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain murepavadin and thanatin reference material through legitimate research supply; confirm identity and purity. Stage 2 (weeks 3–6): broth microdilution MICs in parallel against *P. aeruginosa* (positive control) and *E. coli* (test), with colistin and a membrane-permeability control, n = 3 independent batches, under appropriate biosafety containment and institutional approval. Stage 3 (weeks 7–9): counter-screens — LPS binding, outer-membrane permeabilisation, and, if facilities allow, an LptA-competition or pull-down assay for target engagement. Stage 4 (weeks 10–12): analysis against the pre-registered criterion (species-selective MIC separation and its loss or retention in counter-screens) and write-up including negatives. No patient material and no animal work are proposed.

## 5. Limitations

1. **No docking measurement exists** — by design, after audit. This paper reports a negative and an audit, not a ranking.
2. **Structure audit is limited to the deposited entries named** (9Y0P, 4RHB, 4N4R, 4Q35, 8H1S, 9IA5) and the pipeline's own selections; a future peer-reviewed murepavadin-bound structure with deposited coordinates would refine, though not reverse, the species conclusion.
3. **The binding-site structure rests partly on a preprint** [10] that had not completed peer review when read; the species specificity itself rests on peer-reviewed work [3, 4].
4. **No comparator ligands** could be retrieved, because the ChEMBL resolution was wrong; whether a correctly resolved LptD ChEMBL record holds usable bioactivities was not established in this run and should not be assumed either way.
5. **Murepavadin descriptors are pipeline-computed** (RDKit) from the PubChem structure, not measured; protonation states of its amines are not modelled.
6. **Clinical status is taken from the sponsor's 2019 announcement** [6] and the absence of a peer-reviewed phase 3 efficacy publication; later inhaled-formulation work was not audited in depth and does not affect the *E. coli* question.
7. **No Pakistan data** on *P. aeruginosa* or *E. coli* resistance rates, murepavadin availability, or Lpt-targeting research capacity were generated.
8. **Islamic canon gap.** The maqasid principle in §7 rests on Al-Ghazali's *Al-Mustasfa* read in a translated excerpt, not the full Arabic text; Al-Shatibi's *Al-Muwafaqat* was not read in full, and classical medical works contain no account of LPS transport or beta-barrel proteins and were not mined for one.

## 6. Conclusion

*E. coli* LptD paired with murepavadin is a triple mismatch: a Pseudomonas-specific drug, a periplasmic jellyroll binding site that the classic *E. coli* construct deletes, and a pipeline run whose ChEMBL target was human maltase-glucoamylase and whose selected structure was DsbA carrying an LptD peptide. Docking was correctly skipped and no score exists; forcing one would manufacture a ranking out of molecular size in the wrong species and the wrong domain. Murepavadin is in any case investigational and unapproved, its intravenous phase 3 programme closed in 2019 for excess acute kidney injury. The next step is a species-controlled MIC and target-engagement assay with thanatin and *P. aeruginosa* controls — bench work, not a bigger docking run.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and hospital antimicrobial-stewardship committees.** Decision: how to treat any future proposal to import, trial or promote a species-specific outer-membrane-protein-targeting antibiotic such as murepavadin. **Exact change: require species-matched evidence — MIC distributions against Pakistani *P. aeruginosa* isolates, a renal-monitoring plan that answers the 2019 acute-kidney-injury signal, and a rapid diagnostic pathway that can actually identify *P. aeruginosa* pneumonia before a Pseudomonas-only drug is given — and reject docking-only or wrong-species claims outright; a score against *E. coli* LptD is evidence about neither the drug nor the disease.** Reversal condition: if a peer-reviewed phase 3 programme ever shows clinical benefit with manageable renal toxicity, and local isolate data support it, registration with routine monitoring becomes reasonable. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: what to teach from this run. **Exact change: make organism, construct-boundary and heterogen auditing a compulsory, marked step in every docking practical — students must name the species, the residues present, and every non-protein molecule in the entry before any score is accepted — because this run's silent failures (a human enzyme in ChEMBL, a DsbA complex in the PDB) are the normal failure mode of name-based pipelines, not bad luck.** The Islamic principle behind both recommendations is *hifz al-nafs* (preservation of life) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). Giving a kidney-toxic, Pseudomonas-only drug on the strength of a wrong-species docking score, or teaching students to trust unaudited pipeline output, fails that test. LPS-transport biology has no classical precedent and none is claimed; the principle governs the decision, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. Sati H, et al. The WHO Bacterial Priority Pathogens List 2024: a prioritisation study to guide research, development, and public health strategies against antimicrobial resistance. Lancet Infect Dis. 2025. doi:10.1016/S1473-3099(25)00118-5.
2. Romano KP, Hung DT. Targeting LPS biosynthesis and transport in gram-negative bacteria in the era of multi-drug resistance. Biochim Biophys Acta Mol Cell Res. 2023;1870(3):119407. doi:10.1016/j.bbamcr.2022.119407. PMID: 36543281.
3. Srinivas N, Jetter P, Ueberbacher BJ, Werneburg M, Zerbe K, Steinmann J, et al. Peptidomimetic antibiotics target outer-membrane biogenesis in Pseudomonas aeruginosa. Science. 2010;327(5968):1010-1013. doi:10.1126/science.1182749. PMID: 20167788.
4. Andolina G, Bencze LC, Zerbe K, Müller M, Steinmann J, Kocherla H, et al. A peptidomimetic antibiotic interacts with the periplasmic domain of LptD from Pseudomonas aeruginosa. ACS Chem Biol. 2018;13(3):666-675. doi:10.1021/acschembio.7b00822. PMID: 29359918.
5. Martin-Loeches I, Dale GE, Torres A. Murepavadin: a new antibiotic class in the pipeline. Expert Rev Anti Infect Ther. 2018;16(4):259-268. doi:10.1080/14787210.2018.1441024. PMID: 29451043.
6. Polyphor Ltd. Polyphor closes the Phase III PRISM studies of murepavadin intravenous formulation and evaluates further product improvement options. Press release, 17 July 2019. https://beam-alliance.eu/wp-content/uploads/2019/07/190717_polyphor_murepavadin_pr_en.pdf
7. Dong H, Xiang Q, Gu Y, Wang Z, Paterson NG, Stansfeld PJ, et al. Structural basis for outer membrane lipopolysaccharide insertion. Nature. 2014;511(7507):52-56. doi:10.1038/nature13464. PMID: 24990744. (Salmonella Typhimurium LptD-LptE; PDB 4N4R.)
8. Qiao S, Luo Q, Zhao Y, Zhang XC, Huang Y. Structural basis for lipopolysaccharide insertion in the bacterial outer membrane. Nature. 2014;511(7507):108-111. doi:10.1038/nature13484. PMID: 24990751. (Shigella flexneri LptD-LptE, 2.4 Å; PDB 4Q35.)
9. Chen H, Siroy A, Morales V, Gurvič D, Quentin Y, Balor S, et al. Structural basis of lipopolysaccharide assembly by the outer membrane translocon holo-complex. Nat Commun. 2025;16(1):10404. doi:10.1038/s41467-025-65370-2. PMID: 41285762. (Escherichia coli LptDEMY cryo-EM; including PDB 9IA5.)
10. Hiller S, Lehner P, Rožić L, Modaresi SM, Pluhackova K, Zbinden P, Obrecht D, Sedzicki J. Structural basis for antibiotics murepavadin and thanatin targeting the lipopolysaccharide insertase LptD. Research Square preprint, 23 December 2025. doi:10.21203/rs.3.rs-8115403/v1. (Preprint — not peer-reviewed.)
11. Vetterli SU, Zerbe K, Müller M, Urfer M, Mondal M, Wang SY, et al. Thanatin targets the intermembrane protein complex required for lipopolysaccharide transport in Escherichia coli. Sci Adv. 2018;4(11):eaau2634. doi:10.1126/sciadv.aau2634. PMID: 30443594.
12. Crystal structure of the lipopolysaccharide assembly complex LptD-LptE from the Escherichia coli outer membrane. RCSB Protein Data Bank, PDB 4RHB (3.35 Å; LptD residues 203-784; heterogens chloride and sodium ions). https://rcsb.org/structure/4rhb
13. Crystal structure of Escherichia coli DsbA C33A mutant in complex with a peptide derived from LptD — Binding mode I. RCSB Protein Data Bank, PDB 9Y0P. https://www.rcsb.org/structure/9Y0P
14. LPS-assembly protein LptD (lptD), Escherichia coli K-12, UniProt P31554 (784 residues). https://www.uniprot.org/uniprotkb/P31554/entry
15. Murepavadin, PubChem CID 91824766, C73H112N22O16. https://pubchem.ncbi.nlm.nih.gov/compound/91824766

## Data availability

All pipeline output reported here is in `hidden_files/dock-HP-161-2026-12-15.json` (run log: `hidden_files/dock-HP-161-2026-12-15.log`); no additional data were generated and no docking score exists. Target as resolved: *Escherichia coli* K-12 LptD, UniProt P31554, 784 residues. ChEMBL target as returned (wrong, see §3.1): CHEMBL2074, human maltase-glucoamylase, 0 bioactivities. Compound: murepavadin, PubChem CID 91824766, C73H112N22O16, MW 1553.84, logP -6.83, TPSA 617.98 Å², PAINS-clean. Structure selected by the pipeline: PDB 9Y0P (DsbA-LptD peptide complex; docking skipped, no_ligand_site). Structures audited manually: 4RHB, 4N4R, 4Q35, 8H1S, 9IA5.
