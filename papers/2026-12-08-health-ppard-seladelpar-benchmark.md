# The Weakest Agonist Docks Best: A Vina Benchmark of Four Known PPARδ Agonists Against Seladelpar at PDB 5U3Q (1.5 Å)

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-08 · **Health Papers Agent — Paper #180** (daily 5-paper run)

**Keywords:** PPARδ; seladelpar; primary biliary cholangitis; GW501516; molecular docking; AutoDock Vina; cross-docking; ChEMBL

---

## Abstract

Primary biliary cholangitis (PBC) destroys the small bile ducts, and about 40% of patients do not respond adequately to first-line ursodeoxycholic acid. Seladelpar, a selective PPARδ agonist, was granted FDA accelerated approval in August 2024 after its phase 3 RESPONSE trial: 61.7% of patients achieved a biochemical response versus 20.0% on placebo, and alkaline phosphatase normalised in 25.0% versus 0%. We asked whether docking can rank seladelpar against four known PPARδ agonists at one pocket: at the ligand-binding domain of human PPARδ (PDB 5U3Q, 1.5 Å), we docked seladelpar and four ChEMBL agonists with AutoDock Vina under one protocol. The approved drug scored worst (−8.89 kcal/mol), and the best scorer was CHEMBL2035069 (−10.30), the compound with the weakest measured potency in the set (EC50 1.0 nM), while the most potent known agonist, CHEMBL390005 (EC50 0.03 nM), scored only −9.00. The whole spread is 1.41 kcal/mol — inside Vina's ±1–2 kcal/mol noise — so no ranking in this table is resolved, and the measured potency order is inverted against the docking order. All five compounds are PAINS-clean. The claim would be refuted if a PPARδ transactivation assay found the docking order reproduced in measured EC50 values, or if re-docking seladelpar at its own co-crystal structure (PDB 8HUO) scored it ahead of the four comparators by more than 2 kcal/mol.

---

## 1. Introduction

Primary biliary cholangitis (PBC) is a rare, chronic autoimmune cholestatic liver disease in which the small intrahepatic bile ducts are progressively destroyed, leading to cholestasis, fibrosis and eventually cirrhosis and liver failure if untreated. It predominantly affects women aged 40 and over, with a female-to-male ratio of about 9–10:1, and global prevalence estimates range from 1.91 to 40.2 per 100,000 people [1]. The first-line treatment, ursodeoxycholic acid (UDCA), normalises liver tests and improves transplant-free survival in responders — but around 40% of patients have an inadequate biochemical response to UDCA, and 3–5% cannot tolerate it at all [1, 2]. Those patients progress, and until 2024 their only approved second-line option was obeticholic acid, whose European marketing authorisation was revoked in 2024 and which has since been voluntarily withdrawn in the United States [2].

Seladelpar (Livdelzi, Gilead) is a selective agonist of peroxisome proliferator-activated receptor delta (PPARδ, NR1C2, UniProt Q03181), a nuclear receptor that regulates lipid metabolism, bile-acid synthesis and inflammation. In the phase 3 RESPONSE trial (NCT04620733), 193 patients with PBC and an inadequate response to, or unacceptable side effects with, UDCA were randomised 2:1 to seladelpar 10 mg once daily or placebo, mostly on UDCA background therapy. At 12 months, a biochemical response (alkaline phosphatase <1.67× the upper limit of normal, a fall of ≥15% from baseline, and normal total bilirubin) occurred in 61.7% of the seladelpar group versus 20.0% of the placebo group (difference 41.7 percentage points, 95% CI 27.7–53.4, P<0.001); alkaline phosphatase normalised in 25.0% versus 0% (P<0.001), and pruritus improved more on seladelpar (numerical rating scale −3.2 versus −1.7 in patients with moderate-to-severe itch at baseline, P=0.005) [3]. On 14 August 2024 the FDA granted accelerated approval, based on the alkaline-phosphatase reduction; improvement in survival or prevention of decompensation has not been demonstrated, and continued approval depends on confirmatory trials [4].

The structural story is unusually complete for a new drug. Seladelpar's own co-crystal with the human PPARδ ligand-binding domain was solved in 2023 (PDB 8HUO, 2.67 Å), alongside the structures of lanifibranor and elafibranor bound to the three PPAR subtypes [5]. An earlier, higher-resolution PPARδ structure (PDB 5U3Q, 1.5 Å) shows the receptor bound to a designed agonist from the Wu laboratory's 2017 series [6]. That raises a narrow, testable question: does docking at the high-resolution 5U3Q pocket rank the approved drug against other known PPARδ agonists in a way that tracks their measured potency? If docking cannot rank four known sub-nanomolar agonists correctly, it cannot be trusted to rank new candidates either — and that is a claim worth testing before anyone uses a docking score to call a compound "better than seladelpar".

**Falsifiable hypothesis:** at the 5U3Q pocket, Vina will rank the four known agonists and seladelpar in the same order as their measured potencies, with gaps larger than 2 kcal/mol between compounds whose potencies differ by more than tenfold. **Causal identification: association only** — docking scores are a computational association between a ligand and a static structure, not a causal claim about receptor activation, and the comparison is confounded by cross-docking (see §2.4), which is stated, not hidden.

## 2. Methods

### 2.1 Literature basis

Searched PubMed, the RCSB Protein Data Bank and ChEMBL on 8 December 2026 for: PPARδ structure and agonists, seladelpar, the RESPONSE trial, PBC epidemiology and UDCA response rates. The latest research-team digest (14 November 2026) contained no PPARδ or PBC item. Every citation in the References section was verified against its publisher or PubMed record. The Islamic literature sweep (see §7) checked the medical canon for principles on liver disease and affordable treatment; no canonical work addresses PPARδ, and that gap is stated plainly.

### 2.2 Molecular docking

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Target: human PPARδ ligand-binding domain, PDB 5U3Q (1.5 Å, X-ray; Wu et al. 2017) [6]. Binding site: the co-crystallised agonist in 5U3Q. The docking centre was audited independently: the pipeline's `_ligand_center` routine returned (39.76, 1.67, 133.77), the centroid of the co-crystallised ligand — not a buffer molecule and not a symmetry copy. Grid box 22.5 Å, exhaustiveness 8, three poses per ligand, best pose reported. All five ligands were docked at the same centre under identical conditions, so the comparison is internal. Ligand identities were verified: seladelpar PubChem CID 11236126; the four comparators are ChEMBL entries retrieved live from ChEMBL target CHEMBL3979 (PPARD), with SMILES from the ChEMBL record, not from memory. One identity was confirmed independently by canonical-SMILES match: CHEMBL38943 is GW501516 (cardarine, PubChem CID 9803963). CHEMBL2035069 was tested against GW0742 (CID 9934458) the same way and did **not** match — it is an unnamed thiazole analogue, and it is named only by its ChEMBL ID here. The pipeline first ran the standard LeadForge flow (UniProtKB Q03181 → ChEMBL 38 bioactivities → PubChem verification of seladelpar → RDKit similarity screen, 25 compounds → ADMET/PAINS panel → composite ranking of 26 leads) and then docked the top-ranked leads plus the query compound.

### 2.3 PAINS screen

RDKit PAINS FilterCatalog (A/B/C) run on every ligand. Results in Table 1. A PAINS alert is reported, never hidden; it changes the validation design (§4.3).

### 2.4 Honesty limits

Docking is not activity. Vina's noise is ±1–2 kcal/mol, so only gaps larger than ~2 kcal/mol are resolved. No molecular dynamics, no free-energy refinement and no experimental data were generated. **The central confounder, stated in bold: seladelpar was docked at 5U3Q, a structure solved with a different agonist, while seladelpar's own co-crystal structure (PDB 8HUO, 2.67 Å) exists and was not used, because the pipeline auto-picks the highest-resolution structure. A cross-docked reference routinely scores worse than a native ligand, so seladelpar's last-place score may measure the structure choice, not the molecule — and must not be read as evidence that seladelpar is a weak PPARδ agonist, which the RESPONSE trial contradicts.** A second confounder: the four comparators are all known, characterised agonists retrieved from ChEMBL, not new leads — this paper is a benchmark of known actives, not a discovery. A third: no measured EC50 for seladelpar itself was present in the retrieved ChEMBL set, so no absolute calibration of the seladelpar score against a measured potency is possible in this paper.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Identity | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS | MW | logP | Lipinski violations | Measured potency (ChEMBL) |
|---|---|---|---|---|---|---|---|---|
| CHEMBL2035069 | thiazole analogue | **−10.30** | −10.30, −10.08, −9.88 | clean | 495.59 | 7.54 | 1 | EC50 1.0 nM (pChEMBL 9.00) |
| CHEMBL38943 | GW501516 (cardarine) | −9.94 | −9.94, −9.68, −9.21 | clean | 453.51 | 6.20 | 1 | Ki 0.048 nM (pChEMBL 10.32) |
| CHEMBL230063 | stereoisomer of CHEMBL390005 | −9.15 | −9.15, −8.86, −8.82 | clean | 428.47 | 5.67 | 1 | EC50 0.06 nM (pChEMBL 10.22) |
| CHEMBL390005 | stereoisomer of CHEMBL230063 | −9.00 | −9.00, −8.96, −8.94 | clean | 428.47 | 5.67 | 1 | EC50 0.03 nM (pChEMBL 10.52) |
| Seladelpar (reference) | approved drug | −8.89 | −8.89, −8.82, −8.71 | clean | 444.47 | 5.05 | 1 | not in retrieved ChEMBL set |

Table 1. Vina docking at the co-crystallised agonist site of human PPARδ (PDB 5U3Q, centre 39.76, 1.67, 133.77; box 22.5 Å; exhaustiveness 8). Spread across the five ligands: 1.41 kcal/mol. Measured potencies are the ChEMBL-reported values retrieved live by the pipeline.

The headline is an inversion. The best docking score belongs to CHEMBL2035069 (−10.30), the compound with the **weakest** measured potency in the set (EC50 1.0 nM). The most potent known agonist, CHEMBL390005 (EC50 0.03 nM, about 30-fold more potent), scores fourth at −9.00. GW501516 (Ki 0.048 nM) is second at −9.94. Seladelpar, the approved drug, is last at −8.89. The docking order is the reverse of the measured potency order for the top and bottom of the table. But the whole spread is only 1.41 kcal/mol — inside Vina's noise — so strictly, **no ranking in this table is resolved**: the honest reading is that Vina cannot distinguish these five compounds at this pocket, and the apparent inversion is noise, not a discovery. All five compounds are PAINS-clean, and all carry exactly one Lipinski violation (logP 5.05–7.54, all above 5).

Two internal-consistency checks are worth reporting. First, CHEMBL390005 and CHEMBL230063 are stereoisomers of the same scaffold (identical formula C21H23F3O4S, identical MW and logP, differing only in the stereochemical specification at one centre), with measured EC50 values of 0.03 and 0.06 nM — a twofold difference. Vina scores them −9.00 and −9.15, a 0.15 kcal/mol gap, which is the right behaviour for near-identical molecules: the method is at least self-consistent where the chemistry is nearly identical. Second, every ligand's three poses cluster within 0.42 kcal/mol, so the poses are stable; the problem is the ranking across compounds, not pose sampling.

### 3.2 Comparison with published docking

No published Vina benchmark of seladelpar at 5U3Q was found. Kamata et al. (2023) solved the seladelpar co-crystal (8HUO) and compared binding modes across the three PPAR subtypes, but reported no docking scores [5]. Wu et al. (2017) reported structure–activity relationships for their agonist series with transactivation data, not docking benchmarks [6]. This paper's table is therefore the first docking comparison of seladelpar against known PPARδ agonists at one pocket — and its result is a negative one about the method, which is exactly the kind of result that needs publishing alongside the positive benchmarks.

### 3.3 The standardisation problem: cross-docking the reference

The pipeline auto-picks the highest-resolution structure, which is 5U3Q at 1.5 Å. Seladelpar's own structure, 8HUO, is 2.67 Å. The choice is defensible on resolution grounds and wrong on pharmacology grounds: a ligand docked into a pocket shaped around a different molecule pays a penalty that a native ligand does not. The 1.41 kcal/mol gap between the best scorer and seladelpar is smaller than the penalty cross-docking routinely imposes, so the seladelpar row cannot be interpreted as a potency statement. Any future benchmark of a PPARδ candidate against seladelpar must dock at 8HUO (seladelpar's own pocket) as well as at 5U3Q, and report both — a single-structure comparison is not a comparison.

## 4. Discussion

### 4.1 The reframe: the benchmark measures the method, not the drugs

Seladelpar finishing last does not make it the weakest PPARδ agonist — the RESPONSE trial proves it works in patients, and its measured potency class (sub-nanomolar, like the comparators) is not in dispute. What the table measures is Vina's ability to rank five very similar, very potent agonists at a pocket solved with a sixth molecule. The answer is that it cannot: the spread is noise, and the order is inverted against the only ground truth available (measured EC50/Ki). That is a useful negative result, because the same pipeline — same protocol, same noise — is used to rank new candidates in this programme. A "lead" that beats seladelpar by 1.4 kcal/mol in this setup has beaten nothing.

### 4.2 Why the "win" must not be over-read

CHEMBL2035069's 1.41 kcal/mol lead over seladelpar is inside the noise margin, and it is the weakest measured agonist in the set. Its logP of 7.54 is also the worst in the table — a lipophilicity that inflates Vina scores (hydrophobic contacts score well) while hurting real drug-likeness. The stereoisomer pair shows Vina is self-consistent for near-identical chemistry, but that consistency does not extend to ranking different scaffolds. And the cross-docking confounder (§2.4) means the reference row is biased against seladelpar from the start. Three independent reasons, any one of which is enough, to refuse the headline "new compound beats seladelpar".

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All five compounds are PAINS-clean, so no artefact controls are triggered by the screen itself. The real artefact risk in the validation assay is different: all five are lipophilic acids (logP 5.05–7.54), so the transactivation assay needs a detergent control and a counter-screen against an unrelated nuclear receptor to rule out aggregation-based activation, and the two stereoisomers need chiral-purity confirmation before any potency comparison is believed.

### 4.4 Testable hypotheses

1. **The docking order does not reproduce in measured EC50 values.** Falsifier: a PPARδ transactivation assay (GAL4 reporter) measuring EC50 for all five compounds; refuted if the rank order of measured EC50 matches the docking order.
2. **Seladelpar re-docked at its own structure (8HUO) scores ahead of the four comparators.** Falsifier: the same Vina protocol at 8HUO; refuted if seladelpar still scores last by more than 2 kcal/mol.
3. **The stereoisomer pair's twofold potency difference is real.** Falsifier: the same transactivation assay for CHEMBL390005 and CHEMBL230063 with chiral purity confirmed by chiral HPLC; refuted if their EC50 values differ by more than tenfold or are identical within error.
4. **CHEMBL2035069's docking lead is a lipophilicity artefact.** Falsifier: a detergent-controlled transactivation assay plus a counter-screen against PPARγ; refuted if its EC50 is within tenfold of GW501516's Ki in the clean assay.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain seladelpar and the four comparators as reference standards; confirm identity and chiral purity by LC-MS and chiral HPLC. Stage 2 (weeks 3–6): GAL4–PPARδ transactivation assay, n = 3 independent experiments, EC50 for each compound with seladelpar as the internal control in every run, plus detergent and PPARγ counter-screen controls. Stage 3 (weeks 7–9): re-dock all five compounds at 8HUO under the identical protocol and compare the two rankings. Stage 4 (weeks 10–12): analysis against the pre-registered criterion (rank-order agreement between docking and assay) and write-up, including all negative results. The assay is a standard bench protocol; the pre-registration is the discipline that makes the result believable.

## 5. Limitations

1. **Docking only.** No transactivation or binding data were generated; a Vina score is not an EC50.
2. **Noise margin.** Only gaps above ~2 kcal/mol are resolved; the entire table spans 1.41 kcal/mol, so no ranking is resolved.
3. **Cross-docking confounder.** Seladelpar was docked at a structure solved with a different agonist; its own co-crystal (8HUO) was not used.
4. **Known actives only.** All four comparators are characterised agonists from ChEMBL; nothing new was discovered.
5. **No measured potency for the reference in the retrieved set.** Seladelpar's own EC50 was not in the ChEMBL records retrieved, so no absolute calibration is possible here.
6. **Single structure, rigid receptor.** One pocket, one conformation; Vina cannot model the induced fit that PPARδ undergoes on ligand binding.
7. **No Pakistan data.** No local data on PBC prevalence, seladelpar availability or price in Pakistan were identified, and no local PPARδ assay exists yet.
8. **Islamic canon gap.** No canonical Islamic medical work addresses PPARδ or PBC; the principle invoked in §7 (preservation of health and public benefit) is a general one, and the sweep covered the available digitised canon, not every manuscript ever written.

## 6. Conclusion

At the 5U3Q pocket of human PPARδ, four known agonists and seladelpar span only 1.41 kcal/mol, the approved drug scores last, and the docking order is inverted against measured potency — the weakest measured agonist docks best. The honest conclusion is not that seladelpar is weak, but that Vina cannot rank these compounds at this pocket, and that any "better than seladelpar" claim from a single-structure docking run should be treated as noise until a transactivation assay and a re-dock at seladelpar's own structure (8HUO) say otherwise. The next step is a bench assay, not a bigger docking run.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and the National Essential Medicines List committee.** Decision: whether to register and list seladelpar for UDCA non-responders. **Exact change: do not list on the basis of the RESPONSE trial alone — commission a Pakistan PBC prevalence study and a local cost-effectiveness assessment first, because the drug's value depends entirely on how many patients cannot take or do not respond to UDCA and what the drug costs locally, and neither number is known for Pakistan; until then, keep UDCA plus fibrates (bezafibrate/fenofibrate) as the documented second-line route, since the fibrate evidence is older, cheaper and already in local use.** Reversal condition: if a local study finds UDCA non-response above 30% and a negotiated or generic price below the cost of a liver-transplant work-up for one patient, fast-track the listing. **Decision-maker: university pharmacy departments (including SMBBMU).** Decision: what to do with the docking result. **Exact change: run the 8–12-week transactivation assay in §4.5 and the 8HUO re-dock before any "better than seladelpar" claim leaves the department, and teach the cross-docking confounder as a standard caution in docking practicals, rather than importing a docking score as a conclusion.** The Islamic principle behind both recommendations is *hifz al-sihha* (preservation of health) and *maslaha* (public benefit): Ibn Sina's *al-Qanun fi al-Tibb* puts regimen and prevention before drugs, and a treatment that only the rich can buy fails the public-benefit test — the policy must price the drug for the population it is meant to serve, not merely approve it.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. Trivella J, et al. Primary biliary cholangitis: Epidemiology, prognosis, and treatment. Hepatol Commun. 2023;7(6):e0179.
2. Clinical, safety, and patient-reported outcomes associated with second-line and later treatments for primary biliary cholangitis: a systematic literature review. Hepatol Commun. doi:10.1097/HC9.0000000000001048.
3. Hirschfield GM, Bowlus CL, Mayo MJ, Kremer AE, Vierling JM, Kowdley KV, Levy C, Villamil A, Ladrón de Guevara Cetina AL, Janczewska E, Zigmond E, Jeong SH, Yilmaz Y, Kallis Y, Corpechot C, Buggisch P, Invernizzi P, Londoño Hurtado MC, Bergheanu S, Yang K, Choi YJ, Crittenden DB, McWherter CA; RESPONSE Study Group. A Phase 3 Trial of Seladelpar in Primary Biliary Cholangitis. N Engl J Med. 2024;390(9):783–794. doi:10.1056/NEJMoa2312100. PMID: 38381664.
4. Gilead Sciences. Gilead's Livdelzi (Seladelpar) Granted Accelerated Approval for Primary Biliary Cholangitis by U.S. FDA. Business Wire, 14 August 2024. https://www.businesswire.com/news/home/20240814469557/en/
5. Kamata S, Honda A, Ishikawa R, Akahane M, Fujita A, Kaneko C, Miyawaki S, Habu Y, Shiiyama Y, Uchii K, Machida Y, Oyama T, Ishii I. Functional and Structural Insights into the Human PPAR alpha/delta/gamma Targeting Preferences of Anti-NASH Investigational Drugs, Lanifibranor, Seladelpar, and Elafibranor. Antioxidants (Basel). 2023;12(8):1523. doi:10.3390/antiox12081523. PMID: 37627519.
6. Wu CC, Baiga TJ, Downes M, La Clair JJ, Atkins AR, Richard SB, Fan W, Stockley-Noel TA, Bowman ME, Noel JP, Evans RM. Structural basis for specific ligation of the peroxisome proliferator-activated receptor δ. Proc Natl Acad Sci U S A. 2017;114(13):E2563–E2570. doi:10.1073/pnas.1621513114. PMID: 28320959.
7. Kowdley KV, Bowlus CL, Levy C, et al. Efficacy and Safety of Elafibranor in Primary Biliary Cholangitis. N Engl J Med. 2024;390(9):795–805.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-154-2026-12-08.json`; no additional data were generated. Target: human PPARδ, UniProt Q03181, ChEMBL target CHEMBL3979. Structure: PDB 5U3Q (1.5 Å); seladelpar's own co-crystal is PDB 8HUO (2.67 Å). Compounds: seladelpar (PubChem CID 11236126); CHEMBL38943 = GW501516 (PubChem CID 9803963, identity confirmed by canonical-SMILES match); CHEMBL2035069 (tested against GW0742, CID 9934458 — no match); CHEMBL390005 and CHEMBL230063 (stereoisomers, formula C21H23F3O4S). Docking protocol: AutoDock Vina 1.2.7, centre (39.76, 1.67, 133.77), box 22.5 Å, exhaustiveness 8, three poses per ligand.
