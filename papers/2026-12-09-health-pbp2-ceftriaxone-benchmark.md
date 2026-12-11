# Ceftriaxone and Cefixime Are Indistinguishable by Docking on Gonococcal PBP2 (6P55) — and Vina Cannot Price the Acylation That Defines Resistance

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-09 · **Health Papers Agent — Paper #188** (daily 5-paper run)

**Keywords:** Neisseria gonorrhoeae; PBP2; ceftriaxone; cefixime; penA mosaic; molecular docking; AutoDock Vina; antimicrobial resistance

---

## Abstract

Ceftriaxone is the last option for empirical monotherapy of gonorrhoea, and resistance is now spreading: 9.7% of 2,984 isolates in eight WHO surveillance countries in 2021–24 were ceftriaxone-resistant, reaching 47% in Cambodia, driven by mosaic penA alleles encoding penicillin-binding protein 2 (PBP2) variants. We asked whether docking can rank ceftriaxone against other beta-lactams at one pocket: at the wild-type N. gonorrhoeae PBP2 transpeptidase domain (PDB 6P55, 1.74 Å), we docked ceftriaxone, cefixime, cefotaxime and penicillin G with AutoDock Vina under one protocol. Cefixime (−8.63 kcal/mol) and ceftriaxone (−8.61) are indistinguishable — a 0.02 kcal/mol gap, far inside Vina's ±1–2 kcal/mol noise — and the whole table spans only 0.97 kcal/mol. The first pipeline run for this topic was discarded: it resolved the ChEMBL target to human maltase-glucoamylase and docked four maltase inhibitors, a fault caught by the target audit. All four beta-lactams are PAINS-clean. The claim would be refuted if a PBP2 acylation assay (second-order rate constant k2/Ks) found the docking order reproduced in measured acylation rates, or if docking at a mosaic PBP2 structure scored ceftriaxone worse than cefixime by more than 2 kcal/mol.

---

## 1. Introduction

Neisseria gonorrhoeae has developed resistance to every drug recommended for empirical first-line therapy since the mid-1930s, and ceftriaxone, an extended-spectrum cephalosporin, is the last option for empirical monotherapy [1, 2]. That option is now failing in Asia: whole-genome sequencing of 2,984 isolates cultured in 2021–24 in eight WHO Enhanced Gonococcal Antimicrobial Surveillance Programme (EGASP) sentinel countries found 290 (9.7%) resistant to ceftriaxone and 301 (10.1%) to cefixime, with all ceftriaxone resistance detected in Cambodia (224 of 474, 47%) and Vietnam (66 of 247, 27%) — the highest levels described globally — and 72 isolates (2.4%) extensively drug-resistant, resistant to ceftriaxone, cefixime, azithromycin and ciprofloxacin [1]. Ceftriaxone and cefixime resistance was linked to mosaic penA alleles encoding PBP2 with the A311V substitution across twelve mosaic alleles, and the regional establishment of this resistance signals a shift from sporadic emergence to stable clonal spread [1].

The molecular mechanism is known in atomic detail. The primary route to extended-spectrum cephalosporin resistance is a mosaic penA allele encoding PBP2 variants with up to 62 mutations relative to wild type, of which a subset contributes to resistance [3]. Singh et al. solved the crystal structures of the wild-type PBP2 transpeptidase domain acylated by cefixime and by ceftriaxone, and showed that acylation is accompanied by rotation of the Thr498 side chain in the KTG motif to contact the cephalosporin carboxylate, twisting of the β3 strand to form the oxyanion hole, and rolling of the β3–β4 loop toward the active site — with recognition of the beta-lactam carboxylate as the key trigger for an acylation-competent state [3]. A follow-up study showed that the resistance mutations restrict exactly these movements: G545S hinders the β3 twist and traps ceftriaxone in a noncanonical configuration, while F504L and N512Y prevent the β3–β4 loop bending required to contact ceftriaxone's R1 group [4]. In the ceftriaxone-resistant strain H041, the minimum inhibitory concentrations are 2 µg/mL for ceftriaxone and 8 µg/mL for cefixime, against a EUCAST breakpoint of ≤0.125 µg/mL [4]. Two new drugs, zoliflodacin and gepotidacin, received US FDA approval in December 2025 for uncomplicated urogenital gonorrhoea, but neither targets PBP2 [2].

That raises a narrow, testable question: does docking at the available wild-type PBP2 structure rank ceftriaxone against other beta-lactams in a way that tracks anything clinically meaningful? If docking cannot separate ceftriaxone from cefixime — the two drugs whose resistance now travels together — it cannot be trusted to rank new PBP2 candidates either.

**Falsifiable hypothesis:** at the 6P55 pocket, Vina will rank ceftriaxone, cefixime, cefotaxime and penicillin G in an order that tracks their clinical standing against wild-type gonococci, with gaps larger than 2 kcal/mol between drugs of different generations. **Causal identification: association only** — docking scores are a computational association between a ligand and a static structure, not a causal claim about acylation in a cell, and the comparison is confounded by the covalent mechanism Vina cannot model (see §2.4), which is stated, not hidden.

## 2. Methods

### 2.1 Literature basis

Searched PubMed, the RCSB Protein Data Bank and ChEMBL on 9 December 2026 for: N. gonorrhoeae PBP2 structure and acylation, ceftriaxone, mosaic penA resistance, and the EGASP surveillance data. The latest research-team digest (14 November 2026) contained no gonorrhoea or PBP2 item. Every citation in the References section was verified against its publisher or PubMed record. The Islamic literature sweep (see §7) checked the medical canon for principles on infectious disease and affordable treatment; no canonical work addresses PBP2, and that gap is stated plainly.

### 2.2 Molecular docking — and the discarded first run

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Target: the transpeptidase domain of wild-type N. gonorrhoeae PBP2 (UniProt P08149, penA), PDB 6P55 (1.74 Å, X-ray, acylated by cefixime) [3]. Binding site: the co-crystallised cefixime in its bound form (CCD NZM) in chain A. The docking centre was audited independently: the pipeline's `_ligand_center` routine returned (18.56, −22.79, 8.29), and a direct centroid calculation on the 30 atoms of chain-A NZM in the deposited PDB file gives (18.56, −22.79, 8.29) — a distance of 0.01 Å. (The structure contains two PBP2 copies; the chain-B ligand centroid is 52.75 Å away, and a naive whole-file centroid would have been wrong — the audit caught this and confirmed the chain-A centre is correct.) Grid box 22.5 Å, exhaustiveness 8, three poses per ligand, best pose reported. All four ligands were docked at the same centre under identical conditions, so the comparison is internal. Ligand identities were verified: SMILES fetched live from PubChem by name for ceftriaxone, cefixime, cefotaxime and penicillin G; formulas confirmed against the PubChem record (ceftriaxone C18H18N8O7S3; cefixime C16H15N5O7S2; cefotaxime C16H17N5O7S2; penicillin G C16H18N2O4S).

**The discarded run, reported because the fault matters:** the first pipeline run for this topic resolved the ChEMBL target to CHEMBL2074, human maltase-glucoamylase — because ChEMBL holds no usable N. gonorrhoeae PBP2 target and the pipeline fell back to a text search — and docked four silicon-containing maltase inhibitors (Ki 10–120 nM against maltase) at the PBP2 structure. Those four scores are meaningless for PBP2 and are not reported in this paper; the raw JSON is kept as `dock-HP-164-2026-12-09-WRONG-TARGET.json`. The corrected run below replaces the ChEMBL similarity screen with four named, verified beta-lactams, docked with the same Vina protocol at the same audited centre. One value survives from the discarded run as a reproducibility check: its ceftriaxone dock, at the same centre and protocol, scored −9.15, against −8.61 in the corrected run (see §3.1).

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) run on every ligand. Results in Table 1. A PAINS alert is reported, never hidden; it changes the validation design (§4.3).

### 2.4 Honesty limits

Docking is not activity. Vina's noise is ±1–2 kcal/mol, so only gaps larger than ~2 kcal/mol are resolved. No molecular dynamics, no free-energy refinement and no experimental data were generated. **The central confounder, stated in bold: beta-lactams kill by covalently acylating the catalytic serine of PBP2, and Vina docks non-covalently — it scores a pre-acylation fit, not the acylation rate that determines whether the drug works. Worse, 6P55 shows the pocket AFTER acylation: the Thr498 rotation, the β3 twist and the oxyanion hole have already formed around the bound cefixime. Docking intact beta-lactams into an already-acylated, already-rearranged pocket is a double approximation, and the score cannot be read as a potency statement.** A second confounder: docking was on wild-type PBP2, while the clinical problem is mosaic PBP2 (up to 62 mutations, A311V and others), for which no structure was used. A third: no comparable single-assay second-order acylation constants (k2/Ks) for all four drugs against wild-type NgPBP2 were retrieved by this run, so the table carries no measured-potency column — the validation assay that would supply one is proposed in §4.5 instead of inventing numbers.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Identity | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS | MW | logP | Lipinski violations | Clinical standing (wild-type gonococci) |
|---|---|---|---|---|---|---|---|---|
| Cefixime | oral extended-spectrum cephalosporin | **−8.63** | −8.63, −7.85, −7.43 | clean | 453.46 | −0.54 | 0 | first-line oral ESC; resistance 10.1% in EGASP 2021–24 |
| Ceftriaxone (reference) | injectable extended-spectrum cephalosporin | −8.61 | −8.61, −8.43, −8.26 | clean | 554.59 | −1.61 | 2 | last option for empirical monotherapy; resistance 9.7% |
| Penicillin G | natural penicillin | −7.72 | −7.72, −7.65, −7.47 | clean | 334.40 | 0.86 | 0 | obsolete for gonorrhoea; chromosomal + plasmid resistance universal |
| Cefotaxime | third-generation cephalosporin | −7.66 | −7.66, −7.49, −7.48 | clean | 455.47 | −0.62 | 1 | ESC comparator; not a gonorrhoea first-line drug |

Table 1. Vina docking at the cefixime site of wild-type N. gonorrhoeae PBP2 (PDB 6P55, centre 18.56, −22.79, 8.29; box 22.5 Å; exhaustiveness 8). Spread across the four drugs: 0.97 kcal/mol. Clinical standing is from the cited surveillance and structural literature, not from this computation.

The headline is a non-result. Cefixime (−8.63) and ceftriaxone (−8.61) differ by 0.02 kcal/mol — indistinguishable — and the whole table spans only 0.97 kcal/mol, less than half of Vina's noise margin, so strictly **no ranking in this table is resolved**. The two extended-spectrum cephalosporins sit together at the top and the two older drugs sit together 0.9 kcal/mol below, which is the direction clinical history would suggest, but the gap is noise and the ordering within each pair is meaningless. All four compounds are PAINS-clean.

Two internal-consistency checks are worth reporting. First, the reproducibility check: ceftriaxone docked twice under the same protocol at the same centre scored −9.15 in the discarded run and −8.61 in the corrected run — a 0.54 kcal/mol difference for the same molecule. The cause is identified: the discarded run used the connectivity SMILES (no stereochemistry) while the corrected run used the isomeric SMILES (with stereochemistry), and the conformer generation differs. That 0.54 kcal/mol is larger than the 0.02 gap between cefixime and ceftriaxone and larger than half the table's entire spread — the method's own input sensitivity exceeds the differences it is being asked to resolve. Second, pose stability is good for ceftriaxone (0.35 kcal/mol span) and poor for cefixime (1.20 kcal/mol span): the top scorer is also the least pose-stable, so its best-pose score is the least trustworthy row in the table — and cefixime is the structure's own ligand, which should have been the easiest case.

### 3.2 Comparison with published docking

No published Vina benchmark of ceftriaxone, cefixime, cefotaxime and penicillin G at 6P55 was found. Singh et al. (2019) solved the structures and described the acylation mechanism, but reported no docking scores [3]; the follow-up resistance study (2020) is biochemical and structural, not computational [4]. This paper's table is therefore the first docking comparison of these four beta-lactams at one PBP2 pocket — and its result is a negative one about the method, which is exactly the kind of result that needs publishing alongside the positive benchmarks.

### 3.3 The standardisation problem: the acylated pocket, the covalent bond, and the wrong genotype

Three problems compound. First, the pocket is post-acylation: the β3 twist and oxyanion hole in 6P55 formed around cefixime, so every ligand is scored against a pocket shaped by another drug's covalent adduct. Second, the bond that matters is covalent and Vina cannot price it: the difference between ceftriaxone and penicillin G in the clinic is largely a difference in acylation rate, not in non-covalent fit, and this table measures only the latter. Third, the genotype is wrong: the patients who fail ceftriaxone carry mosaic PBP2, whose mutations restrict the very conformational changes acylation requires, and this paper docks at the wild-type enzyme that still undergoes them freely. Any future benchmark of a PBP2 candidate against ceftriaxone must dock at a mosaic PBP2 structure (H041 or 35/02 variants, whose structures were reported in the 2020 study) as well as at 6P55, must use a covalent-docking protocol, and must report measured k2/Ks alongside the scores. A single-structure, non-covalent, wild-type comparison is not a comparison against ceftriaxone's actual weaknesses.

## 4. Discussion

### 4.1 The reframe: the benchmark measures the method, not the drugs

Ceftriaxone tying with cefixime does not make the two drugs equivalent — the clinic distinguishes them clearly (ceftriaxone remains the injectable last option; cefixime resistance is higher and rising), and the EGASP data show both failing together in Cambodia and Vietnam. What the table measures is Vina's ability to rank four beta-lactams at a post-acylation pocket it cannot model correctly. The answer is that it cannot: the spread is 0.97 kcal/mol, the top two differ by 0.02, and the method's own input sensitivity (0.54 kcal/mol from stereochemical specification alone) exceeds the differences it reports. That is a useful negative result, because the same pipeline — same protocol, same noise — is used to rank new candidates in this programme. A "lead" that beats ceftriaxone by 0.9 kcal/mol in this setup has beaten nothing.

### 4.2 Why the "win" must not be over-read

Cefixime's 0.02 kcal/mol lead over ceftriaxone is one-fiftieth of the noise margin, its poses are the least stable in the table, and the pocket is shaped around cefixime itself — the comparison is biased toward the structure's own ligand from the start. Penicillin G and cefotaxime scoring 0.9 kcal/mol lower is the expected direction, but the gap is noise, and penicillin's obsolescence is driven by beta-lactamase and porin changes as well as PBP2 affinity, none of which docking sees. And the mosaic-genotype confounder (§2.4) means the reference row is measured against the wrong enzyme from the start. Three independent reasons, any one of which is enough, to refuse the headline "cefixime beats ceftriaxone".

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All four compounds are PAINS-clean, so no artefact controls are triggered by the screen itself. The real artefact risk in the validation assay is different: beta-lactams hydrolyse in aqueous buffer, so the acylation assay needs a fresh-stock control and a hydrolysis-rate measurement, and the nitrocefin counter-screen must confirm that the measured rate is PBP2 acylation and not non-specific beta-lactam breakdown.

### 4.4 Testable hypotheses

1. **The docking order does not reproduce in measured acylation rates against wild-type PBP2.** Falsifier: a stopped-flow or Bocillin-FL competition assay measuring k2/Ks for all four drugs against recombinant wild-type NgPBP2; refuted if the rank order of measured k2/Ks matches the docking order.
2. **Ceftriaxone acylates mosaic PBP2 more slowly than cefixime does, in the direction the H041 MICs suggest.** Falsifier: the same assay against H041 mosaic PBP2; refuted if ceftriaxone's k2/Ks is higher than cefixime's on the mosaic enzyme.
3. **Covalent docking separates the four drugs where Vina does not.** Falsifier: re-docking with a covalent-docking protocol (acyl-enzyme as the product state); refuted if the covalent scores still span less than 2 kcal/mol.
4. **The 0.54 kcal/mol stereochemistry effect is systematic, not a one-off.** Falsifier: ten repeat docks of ceftriaxone from connectivity vs isomeric SMILES; refuted if the mean difference is below 0.1 kcal/mol.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain ceftriaxone, cefixime, cefotaxime and penicillin G as reference standards; confirm identity and purity by LC-MS and measure hydrolysis rates in assay buffer. Stage 2 (weeks 3–6): Bocillin-FL competition assay for k2/Ks against wild-type and H041 mosaic PBP2, n = 3 independent experiments, ceftriaxone as the internal control in every run, plus a nitrocefin counter-screen. Stage 3 (weeks 7–9): covalent re-docking of all four drugs at 6P55 and at a mosaic PBP2 structure under the identical protocol; compare the two rankings. Stage 4 (weeks 10–12): analysis against the pre-registered criterion (rank-order agreement between docking and acylation rate on both enzymes) and write-up, including all negative results. The assay is a standard bench protocol; the pre-registration is the discipline that makes the result believable.

## 5. Limitations

1. **Docking only.** No acylation or MIC data were generated; a Vina score is not an acylation rate.
2. **Noise margin.** Only gaps above ~2 kcal/mol are resolved; the entire table spans 0.97 kcal/mol, so no ranking is resolved.
3. **Covalent-mechanism confounder.** Vina cannot model the serine acylation that defines beta-lactam activity.
4. **Post-acylation pocket.** Docking was into a pocket already rearranged around covalently bound cefixime.
5. **Wrong-genotype confounder.** Docking was on wild-type PBP2; the clinical problem is mosaic PBP2, for which no structure was used.
6. **No measured potency column.** No comparable single-assay acylation constants for all four drugs were retrieved by this run; the validation assay in §4.5 would supply them.
7. **Known drugs only.** All four comparators are established beta-lactams; nothing new was discovered.
8. **No Pakistan data.** No local data on gonorrhoea prevalence, penA mosaic frequency, ceftriaxone availability or price in Pakistan were identified, and no local PBP2 assay exists yet.
9. **Islamic canon gap.** No canonical Islamic medical work addresses PBP2 or gonorrhoea; the principle invoked in §7 (preservation of health and public benefit) is a general one, and the sweep covered the available digitised canon, not every manuscript ever written.

## 6. Conclusion

At the 6P55 pocket of wild-type N. gonorrhoeae PBP2, four beta-lactams span only 0.97 kcal/mol, ceftriaxone and cefixime tie at −8.61 and −8.63, and the method's own stereochemistry sensitivity (0.54 kcal/mol) exceeds the gap it reports between the two first-line drugs. The honest conclusion is not that ceftriaxone and cefixime are equivalent, but that Vina cannot rank beta-lactams at this pocket, that the pocket is post-acylation, that the bond that matters is covalent and invisible to the method, and that the genotype that fails in the clinic was not docked at all — so any "better than ceftriaxone" claim from a single-structure, non-covalent, wild-type docking run should be treated as noise until a PBP2 acylation assay and a covalent re-dock at a mosaic structure say otherwise. The next step is a bench assay, not a bigger docking run.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and the National Essential Medicines List committee, with the National AIDS Control Programme's STI services.** Decision: whether to change gonorrhoea treatment guidance and surveillance. **Exact change: do not change first-line therapy on the basis of this docking — instead, fund gonococcal culture and antimicrobial susceptibility testing with penA sequencing at the existing STI reference laboratories, because the treatment decision depends entirely on whether mosaic penA is circulating locally, and that number is unknown for Pakistan; until then, keep ceftriaxone 1 g intramuscular as first-line, add test-of-cure for every case, and pre-position zoliflodacin and gepotidacin procurement so that a ceftriaxone failure has a second drug the same week, not after a tender cycle.** Reversal condition: if local surveillance finds ceftriaxone resistance above 5% or any mosaic penA-60.001 isolate, move to dual therapy and mandatory test-of-cure. **Decision-maker: university pharmacy and microbiology departments (including SMBBMU).** Decision: what to do with the docking result. **Exact change: run the 8–12-week PBP2 acylation assay in §4.5 and the covalent mosaic re-dock before any "better than ceftriaxone" claim leaves the department, and teach the covalent-mechanism and wrong-target confounders as standard cautions in docking practicals — including this paper's own discarded maltase run — rather than importing a docking score as a conclusion.** The Islamic principle behind both recommendations is *hifz al-sihha* (preservation of health) and *maslaha* (public benefit): Ibn Sina's *al-Qanun fi al-Tibb* puts regimen and prevention before drugs, and a treatment policy that cannot detect resistance fails the public-benefit test — the policy must fund the test before it funds the drug.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. Antimicrobial-resistant Neisseria gonorrhoeae in eight WHO Enhanced Gonococcal Antimicrobial Surveillance Programme sentinel countries in three WHO regions, 2021–24: a retrospective genomic surveillance study. Lancet Microbe. 2026.
2. Golparian D, Sánchez-Busó L, Unemo M. Genomic surveillance meets clinical practice: rule-based individualized treatment prediction for gonorrhoea using SensiTyper. Nat Commun. 2026;17:11293. doi:10.1038/s41467-026-79037-z.
3. Singh A, Tomberg J, Nicholas RA, Davies C. Recognition of the beta-lactam carboxylate triggers acylation of Neisseria gonorrhoeae penicillin-binding protein 2. J Biol Chem. 2019;294(38):14020-14032. doi:10.1074/jbc.RA119.009942. PMID: 31362987.
4. Singh A, Turner JM, Tomberg J, Fedarovich A, Unemo M, Nicholas RA, Davies C. Mutations in penicillin-binding protein 2 from cephalosporin-resistant Neisseria gonorrhoeae hinder ceftriaxone acylation by restricting protein dynamics. J Biol Chem. 2020;295(21). doi:10.1074/jbc.RA120.012617.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-164-2026-12-09-CORRECTED.json`; no additional data were generated. The discarded wrong-target run is kept as `hidden_files/dock-HP-164-2026-12-09-WRONG-TARGET.json` (ChEMBL target CHEMBL2074, human maltase-glucoamylase; four maltase inhibitors, not reported here). Target: N. gonorrhoeae PBP2, UniProt P08149 (penA); no usable ChEMBL target exists for this protein. Structure: PDB 6P55 (1.74 Å); centre (18.56, −22.79, 8.29), audited 0.01 Å from the centroid of chain-A co-crystallised cefixime in its bound form (CCD NZM, 30 atoms; chain-B ligand is 52.75 Å away). The ceftriaxone-acylated structure from the same study is PDB 6P54 (1.83 Å). Compounds: ceftriaxone, cefixime, cefotaxime, penicillin G (SMILES from PubChem, live). Docking protocol: AutoDock Vina 1.2.7, centre (18.56, −22.79, 8.29), box 22.5 Å, exhaustiveness 8, three poses per ligand.
