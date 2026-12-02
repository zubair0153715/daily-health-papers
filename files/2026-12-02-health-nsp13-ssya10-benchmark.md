# Docking at the Wrong Pocket: A Vina Benchmark of Five NSP13 Helicase Inhibitors on the ATP-Bound Structure (9I53) in Which the Most Potent Compound Scores Worst

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-02 · **Health Papers Agent — Paper #152** (daily 5-paper run)

**Keywords:** SARS-CoV-2; NSP13 helicase; molecular docking; AutoDock Vina; SSYA10-001; myricetin; allosteric inhibition; PAINS

---

## Abstract

SARS-CoV-2 NSP13 helicase is essential for viral replication, highly conserved across coronaviruses, and has no approved inhibitor — yet every docking campaign against it faces the same question: which pocket? We benchmarked AutoDock Vina against the one clean dataset available: five inhibitors whose IC50s were all measured in a single FRET dsRNA-unwinding assay (Inniss et al. 2024), docked on the 1.92 Å ATP-bound structure PDB 9I53, grid centred on the catalytic ATPase site. The result is a negative correlation: the most potent compound, SSYA10-001 (IC50 0.64 μM), scored worst (−6.29 kcal/mol), while myricetin (IC50 11.0 μM) scored best (−7.27 kcal/mol). Spearman ρ = −0.5 (n = 5) across a spread of only 0.98 kcal/mol — inside Vina's noise. The mechanism for the failure is published, not speculative: the flavonoids in this set are non-competitive with ATP (Corona et al. 2022), and myricetin's real binding site is a conserved allosteric pocket solved in 2025 (PDB 9I1S), not the ATPase site we docked into. Docking at the ATPase site therefore tests a pocket these inhibitors do not use, and the ranking it returns is meaningless. The most potent compound in the assay, punicalagin (0.097 μM), could not be docked at all — Vina returned no pose within the 30-minute timeout, and it carries a PAINS alert. Three of the five docked compounds also carry PAINS alerts. The falsifier is a single experiment: dock the same five compounds at the myricetin allosteric site (9I1S) and re-measure their unwinding IC50s under one set of conditions — if the allosteric-site rank matches the measured rank, the pocket was the problem; if the ATPase-site rank matches after re-measurement, the assay was the problem.

---

## 1. Introduction

As of February 2025, more than 777.4 million confirmed COVID-19 cases and over 7 million deaths had been reported globally (WHO). The approved direct-acting antivirals — remdesivir and molnupiravir against the polymerase, nirmatrelvir against the main protease — all target two proteins. A third validated target sits in the same replication–transcription complex and has no approved drug at all: NSP13, the viral helicase. NSP13 unwinds double-stranded RNA ahead of the polymerase, in the 5′–3′ direction, powered by ATP hydrolysis, and it also carries the 5′-triphosphatase activity that starts viral RNA capping. It is 601 amino acids, five domains (zinc-binding, stalk, 1B, and two RecA-like ATPase domains), and 99.8% identical between SARS-CoV and SARS-CoV-2 — a conservation that makes it, in principle, a pan-coronavirus target that variants cannot easily escape. The Omicron R392C mutation, the most prominent NSP13 variant of the pandemic, leaves the enzyme's activity and its sensitivity to inhibitors unchanged.

The practical problem is that nobody knows where the inhibitors bind. SSYA10-001, the field's standard positive control, was first reported against SARS-CoV NSP13 more than a decade ago, and its binding site is still unresolved. The flavonoids that inhibit NSP13 in the nanomolar-to-micromolar range — myricetin, quercetin, baicalein, scutellarein — are non-competitive with ATP, which means they do not sit in the nucleotide pocket. In 2025 the first myricetin-bound structure (PDB 9I1S, 2.09 Å) revealed a conserved allosteric site, and a 2026 virtual-screening campaign found a tetrahydroisoquinoline series binding a different allosteric site at the RecA1–stalk interface. The ATPase site, meanwhile, is the one pocket every structure defines precisely, because every nucleotide-bound structure shows ATP sitting in it. So the natural docking experiment — put the inhibitors in the ATPase site — is also the experiment most likely to be wrong.

**Falsifiable hypothesis:** AutoDock Vina scores at the ATPase site of PDB 9I53 rank five NSP13 inhibitors in the same order as their IC50s measured in a single FRET unwinding assay (Spearman ρ > 0.5). The hypothesis is refuted below (ρ = −0.5), and the literature explains why.

## 2. Methods

### 2.1 Literature basis

Targeted searches (PubMed, PMC, ChEMBL, RCSB PDB) on 2 December 2026 for: NSP13 structures and inhibitor potencies; the Inniss et al. (2024) same-assay IC50 dataset; flavonoid mechanism-of-action studies; the myricetin-bound structure; and the ChEMBL record for NSP13. The literature basis is the same-assay dataset (Inniss et al. 2024), the ATP-bound structure (Kloskowski et al. 2025, Acta Crystallogr F), the myricetin-bound allosteric structure (Kloskowski et al. 2025, Acta Crystallogr D), the flavonoid mechanism study (Corona et al. 2022), the fragment-screening structure paper (Newman et al. 2021), and the tetrahydroisoquinoline campaign (J Chem Inf Model 2026). Potency values are the FRET dsRNA-unwinding IC50s from Inniss et al. (2024), Table 1 — one assay, one enzyme preparation, one readout — chosen precisely so that assay variation cannot explain the ranking. The Islamic-thought sweep covered the available digitised canon relevant to the question — Ibn Sina's *Canon of Medicine* on the communal management of transmissible wasting disease — and names the limit in §5: no canonical work addresses helicase inhibition, so the canon contributes the policy principle (§7), not the mechanism.

### 2.2 Molecular docking

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Target: SARS-CoV-2 NSP13 helicase (UniProt P0DTD1, replicase polyprotein 1ab). **ChEMBL has no NSP13-specific target.** The only ChEMBL target covering NSP13 is CHEMBL4523582 (replicase polyprotein 1ab), which holds 4,689 bioactivities with pChEMBL ≥ 5 — but they are dominated by 3CL-Pro (Mpro) protease assays, so a standard pipeline run would have docked Mpro inhibitors on an NSP13 structure. The pipeline route was therefore not run; this paper is a manual benchmark instead. Structure: PDB 9I53, SARS-CoV-2 NSP13 in complex with ATP, X-ray, 1.92 Å (Kloskowski et al. 2025). **Centre audit:** 9I53 contains three ATP molecules, and averaging them lands the grid in empty space — the first version of this script did exactly that and was killed before any ligand finished. The grid is centred on ATP chain A residue 704 only, centroid (−11.60, 3.85, −77.20): the catalytic P-loop ATPase site, verified by the residues within 5 Å (Walker A Gly285–Thr286–Gly287–Lys288–Ser289, Lys320, Arg442/443, Glu540). The other two ATPs are a secondary site (chain A residue 707) and chain B's copy of the P-loop site. Box 22.5 Å, exhaustiveness 8, best of 3 poses. Five compounds were docked — SSYA10-001 (IC50 0.64 μM), scutellarein (3.0 μM), cepharanthine (4.5 μM), myricetin (11.0 μM), baicalein (15.6 μM) — with SMILES fetched live from PubChem by name (SSYA10-001: CID 2807230, synonym-verified; scutellarein: CID 5281697; cepharanthine: CID 10206; myricetin: CID 5281672; baicalein: CID 5281605). No structure was hand-drawn. Two runs were needed: the first lost all five PubChem lookups to a transient PubChem/proxy flap and was then killed by a runtime service restart mid-docking; the second, with retry logic, completed all five. Reproducibility across runs: SSYA10-001 scored −6.42 in the killed run and −6.29 in the completed run (0.13 apart); scutellarein −7.04 and −7.05 (0.01 apart). **Causal identification: association only.** Docking scores versus measured IC50 is a correlation benchmark; the falsifier is the allosteric-site docking plus re-measurement proposed in §4.5.

### 2.3 PAINS screen

RDKit PAINS filter applied to every docked compound. Three of the five — scutellarein, myricetin and baicalein — carry PAINS alerts (the flavonoid catechol/pyrogallol motifs). SSYA10-001 and cepharanthine are PAINS-clean. Punicalagin, excluded from docking (see §3.1), also carries a PAINS alert. A PAINS alert is reported, never hidden; it changes the validation design (§4.3).

### 2.4 Honesty limits

Docking is not activity. Vina's scoring function carries ±1–2 kcal/mol noise and is evaluated here on a single static crystal conformation; Kloskowski et al. (2025) warn explicitly that crystal packing influences the nucleotide-binding site in 9I53, so the ATPase pocket as deposited may not match its solution conformation. No molecular dynamics and no free-energy refinement were run. The ATPase site is the nucleotide site, not a proven inhibitor pocket. No experimental data were generated.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | IC50, FRET unwinding (μM) | Vina affinity (kcal/mol) | PAINS |
|---|---|---|---|
| Myricetin | 11.0 ± 4.7 | −7.27 | alert |
| Scutellarein | 3.0 ± 1.4 | −7.05 | alert |
| Baicalein | 15.6 ± 1.1 | −6.93 | alert |
| Cepharanthine | 4.5 ± 3.2 | −6.49 | clean |
| SSYA10-001 | 0.64 ± 0.03 | −6.29 | clean |

All five docks completed (ok = True). Ranked by measured IC50, the order is SSYA10-001 > scutellarein > cepharanthine > myricetin > baicalein. Ranked by Vina, the order is myricetin > scutellarein > baicalein > cepharanthine > SSYA10-001. Spearman ρ = −0.5 (n = 5). The most potent compound scores worst; the second-weakest scores best. The total spread is 0.98 kcal/mol — half of Vina's noise margin — across a 24-fold IC50 range. The score cannot resolve the potency differences, and the ranking it does produce points the wrong way.

Two exclusions and failures belong in the table's shadow. First, punicalagin — the most potent compound in the assay at 0.097 μM — is not in the table: Vina returned no pose within the 30-minute timeout (the ligand is ~1084 Da with ~25 rotatable bonds), and RDKit flags it PAINS. Its potency is therefore not benchmarked here, and any claim about NSP13 docking that ignores the most potent compound is incomplete by construction. Second, the three best Vina scores all belong to PAINS-positive flavonoids. If the top of a docking rank is occupied by assay-interference compounds, the rank is not a hit list.

### 3.2 Comparison with published docking

The only published docking on the same target is Corona et al. (2022), who docked ten polyphenols at two sites — the nucleotide site and the 5′-RNA site — and found the flavonoids bound the 5′-RNA site more strongly than the nucleotide site (myricetin: medium at the nucleotide site, high at the 5′-RNA site). Our ATPase-site scores (−6.29 to −7.27 kcal/mol) are in the same range as the published in-silico docking energies for the control inhibitors on this target (SSYA10-001 −7.44, SSYA10-002 −8.16, myricetin −6.91, scutellarin −7.05 kcal/mol in a 2021 virtual-screening study) — but those numbers were produced at the NTPase pocket of a homology model, and the comparison is instructive only in showing how stable the score range is across methods: everyone gets −6 to −8 kcal/mol, and nobody's ranking matches the assay.

### 3.3 The standardisation problem: the same compound, two different IC50s

The ranking has a second, independent problem. Myricetin's unwinding IC50 is 11.0 ± 4.7 μM in the Inniss et al. (2024) FRET assay — and 0.41 ± 0.11 μM in the Corona et al. (2022) assay, which measures the same activity. SSYA10-001 is 0.64 μM in Inniss et al. and 0.046 μM in Corona et al. The same compound, the same nominal activity, 14- to 27-fold apart, because the assays differ in substrate, enzyme preparation and ATP concentration. A benchmark that mixes IC50s from different assays is benchmarking assay variation, not compounds — which is why this paper uses one assay's numbers throughout. But the discrepancy also means the falsifier in §4.5 must re-measure, not just re-dock: if the IC50s themselves move 27-fold between labs, no docking score can be validated against them.

## 4. Discussion

### 4.1 The reframe

The negative correlation in §3.1 is not a failure of Vina. It is the expected result of docking at the wrong pocket. The literature says so twice over: the flavonoids are non-competitive with ATP, so they do not bind the ATPase site; and myricetin's actual site is a conserved allosteric pocket, solved at 2.09 Å in 2025, on the other side of the protein from the nucleotide site. A docking campaign that puts these compounds in the ATPase site is testing a hypothesis the biochemistry has already rejected. The reframe is: for NSP13, the ATPase site is the wrong grid. The right grids are the myricetin allosteric site (9I1S) and the RecA1–stalk interface site where the tetrahydroisoquinoline series binds — and the falsifier in §4.5 docks there first.

### 4.2 Why the "win" must not be over-read

Myricetin's −7.27 kcal/mol is the best score in the table, and it must not be read as myricetin being the best NSP13 inhibitor. It is the fourth-most potent compound in the assay, it carries a PAINS alert, and its real binding site is elsewhere. The score is an artefact of putting a flat polyphenol into a nucleotide-shaped pocket: flavonoids are promiscuous binders, and a docking score rewards the promiscuity. The same caution applies in reverse to SSYA10-001's worst score: it does not mean SSYA10-001 is a poor inhibitor — it is the most potent compound in the assay, and its binding site is unresolved. The honest statement is: ATPase-site Vina scores carry no information about NSP13 inhibitory potency for these five compounds.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

Three of five compounds carry PAINS alerts, and the excluded punicalagin does too. Flavonoid PAINS alerts (catechol redox cycling, metal chelation) are the classic source of false positives in helicase unwinding assays, which are themselves fluorescence-based and vulnerable to quenching artefacts. The validation assay therefore needs the controls that expose them: a detergent control for aggregation, a redox control (DTT/catalase) for catechol cycling, a counter-screen against an unrelated helicase, and an orthogonal readout (gel-based unwinding alongside FRET). The clean compounds — SSYA10-001 and cepharanthine — need fewer controls, which is itself a reason to prioritise them for follow-up despite their worse docking scores.

### 4.4 Testable hypotheses

1. **The pocket is the problem.** Docking the same five compounds at the myricetin allosteric site (PDB 9I1S) will produce a rank that correlates positively with the Inniss IC50s (ρ > 0.5), while the ATPase-site rank stays negative. Falsifier: an equally negative rank at the allosteric site, which would suggest the compounds' potencies are assay artefacts rather than pocket effects.
2. **The assay is the problem.** Re-measuring all five unwinding IC50s under one set of conditions (single substrate, single ATP concentration, n = 3) will reproduce the Inniss rank within experimental error. Falsifier: a re-measured rank that matches the Vina order.
3. **Myricetin's score is a PAINS artefact.** In the validation assay with redox and detergent controls, myricetin's apparent IC50 will shift ≥4-fold (weaker), while SSYA10-001's will not. Falsifier: no shift for myricetin, which would support genuine allosteric inhibition.
4. **Punicalagin is developable despite the timeout.** A fragment-based or constrained docking of punicalagin at the allosteric site, or a direct unwinding assay with PAINS controls, will confirm sub-micromolar activity. Falsifier: activity that disappears under PAINS controls, which would remove the most potent compound from the series.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): re-dock all five compounds at the myricetin allosteric site (9I1S) and the RecA1–stalk interface site, same Vina protocol, and compare ranks with the ATPase-site rank (hypothesis 1). Stage 2 (weeks 3–6): FRET dsRNA-unwinding assay for all five compounds plus punicalagin, single substrate and ATP concentration, n = 3, with detergent, redox and counter-screen controls (hypotheses 2 and 3). Stage 3 (weeks 7–9): gel-based unwinding as an orthogonal readout for the top two compounds, and an ATPase-activity assay to confirm the non-competitive mechanism for the flavonoids. Stage 4 (weeks 10–12): write-up with the decision rule stated before the experiment: if the allosteric-site rank matches the re-measured IC50 rank, all future NSP13 docking in this lab uses the allosteric site; if neither site's rank matches, docking is retired as a gate for NSP13 and the programme proceeds on assay data alone. No synthesis is required; all six compounds are commercially available.

## 5. Limitations

1. **Docking only.** No experimental data were generated; every claim about activity is a claim about a score, and the score is shown here to carry no information for this set.
2. **Noise margin.** The 0.98 kcal/mol spread is inside Vina's ±1–2 kcal/mol error. With n = 5, ρ = −0.5 is a qualitative finding, not a precise effect size.
3. **Wrong pocket, by design.** The ATPase site was chosen because it is the one pocket the structure defines precisely — not because the inhibitors bind there. The paper tests the standard docking choice, and the standard choice is wrong.
4. **Assay heterogeneity.** IC50s for the same compound differ 14- to 27-fold between published assays; the single-assay dataset used here is internally consistent but may not generalise.
5. **Missing compound.** Punicalagin, the most potent compound in the assay, was not docked (Vina timeout, PAINS alert). Its exclusion weakens the benchmark at the top end.
6. **Single static structure.** One crystal conformation at 1.92 Å, one pocket, no induced fit, no explicit water, no MD — and the structure's own authors warn that crystal packing influences the nucleotide site.
7. **PAINS.** Three of five docked compounds carry PAINS alerts; their assay potencies may partly reflect interference, which the proposed validation must test.
8. **Islamic-canon limit.** The literature sweep covered the available digitised canon relevant to the question; no canonical work addresses helicase inhibition, and no untranslated manuscript was consulted. The canon contributes the policy principle in §7, not evidence for the docking claim.

## 6. Conclusion

On the ATP-bound NSP13 structure, AutoDock Vina ranks five inhibitors in the opposite order to their single-assay IC50s (ρ = −0.5, n = 5, spread 0.98 kcal/mol), with the most potent compound scoring worst. The failure is mechanistically explained: these inhibitors are non-competitive with ATP and bind allosteric sites, so the ATPase site is the wrong pocket. The most potent compound in the assay could not be docked at all. For NSP13, docking must move to the allosteric sites — and no compound should advance on an ATPase-site score.

## 7. Policy implications

**Decision-maker:** the Higher Education Commission (HEC) research-funding panels and the Drug Regulatory Authority of Pakistan (DRAP), with university virology and pharmacology departments as the executing labs. **Decision:** whether to fund a domestic coronavirus antiviral screening programme — an NSP13 unwinding-assay platform — or to spend the same funds on importing polymerase and protease inhibitors whose supply chains Pakistan does not control. **Exact change:** fund one 8–12-week programme first — re-docking at the myricetin allosteric site plus a single-condition FRET unwinding assay of the six compounds reported here, run at a Pakistani university lab, with the pre-registered decision rule in §4.5 — instead of funding any screening campaign that ranks compounds by ATPase-site docking scores. **Reversal condition:** if the allosteric-site rank fails to match the re-measured IC50 rank and the ATPase-site rank matches instead, stop and re-examine the assay conditions before spending further; if no compound survives PAINS controls with sub-micromolar activity, stop the NSP13 line and redirect the funds to the polymerase and protease targets where approved drugs already exist. The principle is maslaha — public interest — under the higher objective of preserving life (hifz al-nafs): a conserved viral target that variants cannot easily escape is exactly the kind of insurance a country with limited drug-manufacturing capacity should test cheaply before it needs it, and the classical precedent is Ibn Sina's treatment of transmissible wasting disease as a communal problem in the *Canon*, which made its control a matter of public action and public money spent where it can be verified, rather than private remedy bought on trust. The alternative — screening by ATPase-site docking — spends public money ranking compounds by a score this paper shows carries no information.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. World Health Organization. COVID-19 Epidemiological Update, Edition 177. 12 March 2025. (Over 777.4 million confirmed cases and over 7 million deaths reported globally, as of 2 February 2025.)
2. Inniss NL, Rzhetskaya M, Ling-Hu T, Lorenzo-Redondo R, Bachta KE, Satchell KJF, Hultquist JF. Activity and inhibition of the SARS-CoV-2 Omicron nsp13 R392C variant using RNA duplex unwinding assays. *SLAS Discov.* 2024;29(3):100145. doi:10.1016/j.slasd.2024.01.006. PMID: 38301954. (FRET dsRNA-unwinding IC50s used here: punicalagin 0.097, SSYA10-001 0.64, scutellarein 3.0, cepharanthine 4.5, myricetin 11.0, baicalein 15.6 μM.)
3. Kloskowski P, Neumann P, Berndt A, Ficner R. Nucleotide-bound crystal structures of the SARS-CoV-2 helicase NSP13. *Acta Crystallogr F Struct Biol Commun.* 2025;81:338-347. doi:10.1107/S2053230X25005266. PMID: 40638074. (PDB 9I53, ATP-bound, 1.92 Å; crystal packing influences the nucleotide-binding site.)
4. Kloskowski P, Neumann P, Kumar P, Berndt A, Dobbelstein M, Ficner R. Myricetin-bound crystal structure of the SARS-CoV-2 helicase NSP13 facilitates the discovery of novel natural inhibitors. *Acta Crystallogr D Struct Biol.* 2025;81(6):310-326. doi:10.1107/S2059798325004498. PMID: 40421686. (PDB 9I1S, myricetin-bound, 2.09 Å; conserved allosteric site; rosmarinic and chlorogenic acids validated.)
5. Corona A, Wycisk K, Talarico C, et al. Natural compounds inhibit SARS-CoV-2 nsp13 unwinding and ATPase enzyme activities. *ACS Pharmacol Transl Sci.* 2022;5(4):226-239. doi:10.1021/acsptsci.1c00253. (Flavonoids non-competitive versus ATP; myricetin unwinding IC50 0.41 μM, SSYA10-001 0.046 μM in this assay.)
6. Newman JA, Douangamath A, Yadzani S, et al. Structure, mechanism and crystallographic fragment screening of the SARS-CoV-2 NSP13 helicase. *Nat Commun.* 2021;12:4848. doi:10.1038/s41467-021-25166-6. PMID: 34381037.
7. Discovery of tetrahydroisoquinoline-based SARS-CoV-2 helicase inhibitors with iterative, deep learning enhanced virtual screening. *J Chem Inf Model.* 2026;66(1):541-553. doi:10.1021/acs.jcim.5c02059. (MWAC-3429, cell-based EC50 5.4 μM; allosteric site at the RecA1–stalk interface.)
8. Therapeutic potential of compounds targeting SARS-CoV-2 helicase. *Front Chem.* 2022. doi:10.3389/fchem.2022.1062352. (No approved NSP13 medication; NSP13 99.8% identical to SARS-CoV-1; bananin, SSYA10-001, ranitidine bismuth citrate and flavonoid scaffolds reviewed.)
9. Mendez D, Gaulton A, Bento AP, et al. ChEMBL: towards direct deposition of bioassay data. *Nucleic Acids Res.* 2019;47(D1):D930-D940. doi:10.1093/nar/gky1075. PMID: 30398656.
10. Trott O, Olson AJ. AutoDock Vina: improving the speed and accuracy of docking with a new scoring function, efficient optimization, and multithreading. *J Comput Chem.* 2010;31(2):455-461. doi:10.1002/jcc.21334. PMID: 19499576.
11. UniProtKB. P0DTD1: Replicase polyprotein 1ab, *Severe acute respiratory syndrome coronavirus 2*. https://www.uniprot.org/uniprotkb/P0DTD1/entry
12. RCSB Protein Data Bank. PDB ID 9I53: Crystal structure of the SARS-CoV-2 helicase NSP13 in complex with ATP, 1.92 Å, deposited 27 January 2025.
13. Ibn Sina. *Al-Qanun fi al-Tibb* (The Canon of Medicine), Book 3: on pulmonary consumption (al-sill) as a transmissible wasting disease of the chest. (Historical source; cited for the policy framing in §7, not as evidence for the docking claim.)

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-134-2026-12-02.json` (structure, centre, per-compound affinity and PAINS flags), with the ChEMBL audit and centre audit in the same file. Target: SARS-CoV-2 NSP13, UniProt P0DTD1, ChEMBL CHEMBL4523582 (polyprotein 1ab — Mpro-dominated, unusable as an NSP13 target). Structure: PDB 9I53. No additional data were generated.
