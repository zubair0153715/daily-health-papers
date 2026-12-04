# The Weakest Drug Scores Best: A Vina Benchmark of Seven Nucleoside Antivirals on the HSV-1 Thymidine Kinase Structure 1KI2

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-04 · **Health Papers Agent — Paper #162** (daily 5-paper run)

**Keywords:** herpes simplex virus type 1; thymidine kinase; acyclovir; brivudin; nucleoside analogue; molecular docking; AutoDock Vina

---

## Abstract

Herpes simplex virus type 1 infects an estimated 3.8 billion people under the age of 50 — 64% of the world's population — and its treatment still rests on one enzyme: the viral thymidine kinase (TK), which activates nucleoside prodrugs that the host cell cannot activate. Seven nucleoside analogues have measured potencies in a single assay that span 2,000-fold, from brivudin at 0.1 µg/ml to BVaraU at 200 µg/ml, so the question of which analogue to advance next is a ranking question, and docking is the tool most labs reach for first. We asked a falsifiable question: does AutoDock Vina rank seven nucleoside analogues by their measured antiviral potency on the 2.37 Å HSV-1 TK structure 1KI2, bound to ganciclovir? We docked brivudin, cytarabine, FIAC, idoxuridine, acyclovir, vidarabine and BVaraU at the co-crystallised ganciclovir site, box 22.5 Å, Vina 1.2.7. The answer is a clean failure of ranking: the weakest measured drug in the active range, vidarabine (70 µg/ml, 700-fold weaker than brivudin), scored best at −7.97 kcal/mol, while the most potent measured drug, brivudin (0.1 µg/ml), scored fourth at −7.41 kcal/mol, and the reference drug acyclovir (0.9 µg/ml) scored sixth at −6.87 kcal/mol. Spearman ρ = +0.14 (n = 7), and the whole spread is 1.14 kcal/mol — inside Vina's ±1–2 kcal/mol noise, so the seven compounds cannot be separated at all. All seven were PAINS-clean. The honest limit is mechanistic: these are TK substrates, not TK inhibitors, and the cell potency that was benchmarked against measures kinases and enzymes downstream of TK — vidarabine is deactivated by adenosine deaminase before TK ever sees it, and cytarabine is phosphorylated mainly by cellular kinases. The claim that Vina can triage HSV-1 TK nucleosides on 1KI2 is refuted for this series. The falsifier is a single 8-week biochemical TK assay of the same seven compounds under one set of conditions: if the measured phosphorylation rank matches the published cell values, docking is the outlier and must not gate TK analogue selection; if it matches Vina, the published potency records need re-examination.

---

## 1. Introduction

Herpes simplex virus type 1 is the most widespread human virus. The World Health Organization estimates that 3.8 billion people under the age of 50 — 64% of the world's population — carry HSV-1, and about 376 million people aged 15–49 have genital HSV-1 infection. Most infections are oral and lifelong, with the virus hiding in sensory nerve ganglia and reactivating as cold sores; in the eye it is a leading infectious cause of blindness, and in newborns and the immunocompromised it can be fatal. There is no vaccine and no cure: the virus is managed, not cleared.

The management rests on one enzyme. Acyclovir, the reference drug for HSV-1, is a nucleoside analogue that is harmless until the viral thymidine kinase phosphorylates it — the viral enzyme does this several hundred times more efficiently than the host's own thymidine kinase, which is the whole basis of the drug's selectivity. The monophosphate is then converted by cellular kinases to the triphosphate, which the viral DNA polymerase mistakes for a substrate and which terminates the growing chain. The same activation logic applies to the whole first generation of anti-herpes nucleosides, and it is why the viral TK — not the polymerase — is the enzyme whose binding a docking study tests.

De Clercq (1982) tested seven such analogues against HSV-1 strain KOS in a single assay — 50% inhibitory dose (ID50) against virus-induced cytopathogenicity in Vero cells — and reported a 2,000-fold range: brivudin (BVDU) 0.1 µg/ml, cytarabine (AraC) 0.15, FIAC 0.2, idoxuridine (IDU) 0.7, acyclovir (ACV) 0.9, vidarabine (AraA) 70 and BVaraU 200 µg/ml. That single-assay range is the cleanest test available of whether docking can rank HSV-1 TK nucleosides. The structure that makes the test possible is 1KI2 (HSV-1 thymidine kinase in complex with ganciclovir, X-ray, 2.37 Å; Champness et al. 1998). This paper is the first benchmark of Vina against measured HSV-1 antiviral potency on that structure, and it returns a negative answer.

**Falsifiable hypothesis:** AutoDock Vina scores on PDB 1KI2 rank seven nucleoside analogues in the same order as their measured ID50 values in Vero cells (Spearman ρ > 0.5). The hypothesis is refuted below (ρ = +0.14).

## 2. Methods

### 2.1 Literature basis

Targeted searches on 4 December 2026 (PubMed, WHO, RCSB PDB, UniProt) for: HSV-1 burden (WHO fact sheet, 2025 — 3.8 billion people under 50, 64%, in 2020; James et al. 2020, Bulletin of the World Health Organization 98:315–329); the seven analogues' measured potencies (De Clercq 1982, Antimicrobial Agents and Chemotherapy 21:661–663, Table 1 — the single-assay source for all seven ID50 values, Vero-cell column, HSV-1 strain KOS; the table was read from the scanned page image of the original paper, and the paper's own text confirms the rank order BVDU > FIAC > ACV in most cell lines including Vero); the TK structure (Champness et al. 1998, Proteins 32:350–361, PDB 1KI2, X-ray, 2.37 Å); and the acyclovir selectivity mechanism (Elion et al. 1977, Proceedings of the National Academy of Sciences USA 74:5716–5720). HSV-1 thymidine kinase was verified as UniProt P0DTH5 (gene UL23) via the UniProt REST API on the same day. The Islamic-thought sweep for this paper covered the available digitised canon relevant to the question and names the limit in §5: no canonical work addresses viral thymidine kinase, so the canon contributes the policy principle (§7), not the mechanism.

### 2.2 Molecular docking

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. Target: HSV-1 thymidine kinase, UniProt P0DTH5. Structure: PDB 1KI2, X-ray, 2.37 Å, HSV-1 TK in complex with ganciclovir. The grid was centred on the co-crystallised ganciclovir via the pipeline's audited `_ligand_center` routine, centre (47.17, 85.41, 55.64), box 22.5 Å, exhaustiveness 8, best of 3 poses reported. The seven analogues were docked from PubChem canonical SMILES (CIDs: brivudin 446727, cytarabine 6253, FIAC 50312, idoxuridine 5905, acyclovir 135398513, vidarabine 21704, BVaraU 5282192); no structure was hand-drawn. **Causal identification: association only.** Docking scores versus measured ID50 is a correlation benchmark; the validated control is the co-crystallised ligand (ganciclovir, a TK substrate of the same class), and the falsifier is the biochemical assay proposed in §4.5.

### 2.3 PAINS screen

RDKit PAINS filter applied to every docked compound through the pipeline's chemistry module. All seven compounds were PAINS-clean.

### 2.4 Honesty limits

Docking is not activity. Vina's scoring function carries ±1–2 kcal/mol noise, is evaluated on a single static crystal conformation treated as rigid, and has no explicit treatment of ordered water. The measured values are cell-based ID50s in µg/ml, not binding constants, so the docking score and the ID50 describe different quantities — and, as §3.3 explains, the cell ID50 measures several enzymes at once, of which TK is only the first. No molecular dynamics and no free-energy refinement were run. No experimental data were generated.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Measured ID50, Vero (µg/ml) | µM equivalent | Vina affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|---|
| Vidarabine (AraA) | 70 | 262 | −7.97 | −7.97, −7.36, −6.86 | clean |
| Idoxuridine (IDU) | 0.7 | 1.98 | −7.70 | −7.70, −7.38, −6.41 | clean |
| FIAC | 0.2 | 0.54 | −7.52 | −7.52, −5.65, −5.51 | clean |
| Brivudin (BVDU) | 0.1 | 0.30 | −7.41 | −7.41, −7.04, −6.80 | clean |
| Cytarabine (AraC) | 0.15 | 0.62 | −7.38 | −7.38, −6.85, −6.79 | clean |
| Acyclovir (ACV) | 0.9 | 4.00 | −6.87 | −6.87, −6.63, −6.50 | clean |
| BVaraU | 200 | 576 | −6.83 | −6.83, −6.80, −6.59 | clean |

All seven docks completed (ok = True). Ranked by measured potency, the order is brivudin (0.1 µg/ml) > cytarabine (0.15) > FIAC (0.2) > idoxuridine (0.7) > acyclovir (0.9) > vidarabine (70) > BVaraU (200). Ranked by Vina, the order is vidarabine (−7.97) > idoxuridine (−7.70) > FIAC (−7.52) > brivudin (−7.41) > cytarabine (−7.38) > acyclovir (−6.87) > BVaraU (−6.83). Spearman ρ = +0.14 (n = 7): docking rank is unrelated to measured potency. The most potent measured drug scores fourth; the reference drug, acyclovir, scores sixth; the compound that scores best is 700-fold weaker than the most potent drug. The entire spread across all seven compounds is 1.14 kcal/mol — inside Vina's ±1–2 kcal/mol noise, so the seven scores are statistically indistinguishable. The headline result is a clean failure: Vina cannot rank HSV-1 TK nucleosides on 1KI2, and the one extreme it gets right is the near-inactive control, BVaraU, which is correctly last.

Two details sharpen the conclusion. First, the top five measured compounds span only 9-fold in potency (0.1 to 0.9 µg/ml) and 0.83 kcal/mol in score — a potency range that Vina cannot resolve even in principle, because the score spread is less than half its noise. Second, the two compounds that break the ranking, vidarabine and cytarabine, break it for known mechanistic reasons (§3.3), not at random — which means the failure is informative about what the benchmark is actually measuring, rather than a pure scoring failure.

### 3.2 Comparison with published docking

No published Vina benchmark against measured HSV-1 antiviral potency on 1KI2 exists to compare against, because the benchmark question had not been asked on this structure. The closest published work is the Champness et al. 1998 structural study itself, which reports that acyclovir is "a relatively poor substrate for thymidine kinase" — a fact the docking result reproduces in its own way: acyclovir scores sixth of seven, and its weakness as a TK substrate is precisely why its selectivity depends on the polymerase step rather than on TK binding. The De Clercq 1982 paper also reports the same seven compounds in other cell lines, and the rank order BVDU > FIAC > ACV holds in most of them, so the experimental rank is stable across cell lines and the docking failure cannot be blamed on the choice of Vero cells.

### 3.3 The standardisation problem: the cell ID50 measures several enzymes, not TK

Three features of the data limit what any single docking run can claim. First, these are TK substrates, not TK inhibitors. The docked quantity (binding to the TK active site) is only the first step of a chain: TK phosphorylation, then cellular kinase phosphorylation, then DNA-polymerase inhibition. A compound can bind TK well and still be a weak antiviral if it fails at any later step — and that is exactly what happens to vidarabine, which is rapidly deaminated by adenosine deaminase to inactive ara-hypoxanthine before TK can act on it, so its 70 µg/ml cell ID50 says nothing about its TK binding. Second, cytarabine is phosphorylated mainly by cellular deoxycytidine kinase, not by viral TK, so its 0.15 µg/ml cell potency is largely a cellular-kinase number, not a TK number — docking it against TK tests the wrong enzyme. Third, the ID50 values are in µg/ml, and the µM equivalents in the table show the real potency gaps: brivudin 0.30 µM against vidarabine 262 µM is an 873-fold gap in molar terms, larger than the 700-fold gap the µg/ml numbers suggest. Any of these three could, in principle, explain part of the mis-ranking — which is why the falsifier in §4.5 measures TK phosphorylation directly instead of trusting either the cell assay or the dock.

## 4. Discussion

### 4.1 The reframe

The question this paper set out to answer — can Vina triage HSV-1 TK nucleosides on the 2.37 Å structure? — has a negative answer, and the negative answer points to a design error rather than a scoring failure alone. A positive result would have licensed a screening campaign: dock a library of nucleosides, order the top scorers, test them. The negative result says the campaign would order vidarabine first — a drug whose clinical use is limited by exactly the deamination the dock cannot see — and acyclovir sixth, the drug that has treated HSV-1 for four decades. The reframe is: for TK nucleosides, the screening unit is the phosphorylation rate, not the binding score, and the assay unit is the enzyme, not the cell. Docking substrates into TK and ranking them against cell ID50s tests neither the binding nor the activation step cleanly. The structure's value is in showing where ganciclovir sits and which contacts the TK active site makes — not in ranking prodrugs by a single number.

### 4.2 Why the "win" must not be over-read

There is one correct extreme to guard against over-reading: BVaraU, the near-inactive control at 200 µg/ml, is correctly last. Two misreadings must be guarded against. The first is to conclude that Vina "works" for HSV-1 TK because the control is last: with n = 7, a 1.14 kcal/mol spread inside the noise, and the most potent drug in fourth place, one correct extreme is what chance gives you. The second is to conclude that brivudin is a mediocre TK binder or that acyclovir is a poor drug: brivudin is the most potent compound in the series by the cell assay, acyclovir is the reference drug whose selectivity was proven in patients, and their fourth- and sixth-place scores are properties of docking substrates against a cell readout, not of the drugs. The honest statement is narrower: on 1KI2, with seven nucleosides spanning 0.1–200 µg/ml, Vina's ranking is unrelated to measured potency.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All seven compounds are PAINS-clean, so the validation assay does not need redox controls for pan-assay interference. The design constraint here is the activation chain: the validation assay must measure TK phosphorylation directly (using purified enzyme and radiolabelled or fluorescent substrate), with a deaminase inhibitor arm for vidarabine and a cellular-kinase control for cytarabine, so that each compound's TK step is isolated from the steps that follow it. Idoxuridine's cytotoxicity is a clinical fact, not an assay artefact, so any analogue that advances needs a cytotoxicity arm alongside the TK arm. The PAINS result simplifies the design for all seven compounds; the prodrug chemistry constrains it.

### 4.4 Testable hypotheses

1. **TK rank matches the published values, not Vina.** In a single biochemical HSV-1 TK phosphorylation assay (fixed substrate concentration, n = 3), the phosphorylation-rate order of the seven compounds will match the published cell order (ρ > 0.5) and not the Vina order (ρ < 0.5). Falsifier: a TK order matching Vina.
2. **Vidarabine's gap is deamination, not TK binding.** Adding an adenosine deaminase inhibitor to the cell assay will improve vidarabine's ID50 by more than 10-fold while leaving brivudin's unchanged. Falsifier: no improvement, which would mean vidarabine's weakness is at TK after all.
3. **Cytarabine's potency is a cellular-kinase number.** In a TK-deficient HSV-1 strain, cytarabine will retain most of its antiviral activity while brivudin and acyclovir lose theirs. Falsifier: cytarabine loses its activity in the TK-deficient strain, which would mean its potency is TK-dependent.
4. **The polymerase step sets the final rank.** A viral DNA-polymerase inhibition assay of the seven triphosphates will rank the compounds differently from the TK assay, with acyclovir gaining the most ground — because its selectivity lives at the polymerase, not at TK. Falsifier: an identical rank at the polymerase, which would remove the mechanism excuse for the docking failure.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–3): biochemical HSV-1 TK phosphorylation assay on purified enzyme. Seven compounds plus a ganciclovir control, single substrate concentration, three independent replicates, phosphorylation rate with 95% confidence intervals; a deaminase-inhibitor arm for vidarabine and a cellular-kinase control for cytarabine. Stage 2 (weeks 4–6): viral DNA-polymerase inhibition assay of the seven triphosphates, testing hypothesis 4. Stage 3 (weeks 7–8): TK-deficient HSV-1 strain assay for cytarabine, testing hypothesis 3. Stage 4 (weeks 9–12): write-up and pre-registration of the next analogue round, with the rule that no compound advances on a Vina score alone. Total compound cost is seven commercial nucleosides plus controls; no synthesis is required. Decision rule, stated before the experiment: if the TK rank matches the published cell order, Vina is retired as a gate for TK nucleoside selection in this lab; if it matches Vina, the published potency records for these seven drugs are re-examined assay by assay.

## 5. Limitations

1. **Docking only, and of substrates.** No experimental data were generated; every claim about activity is a claim about a score, and the score is of a TK substrate, not a TK inhibitor.
2. **Noise margin and n = 7.** The 1.14 kcal/mol spread is inside Vina's ±1–2 kcal/mol error, and with n = 7, ρ = +0.14 is a qualitative finding, not a precise effect size; the mis-ordering of the most potent compound is the finding, not the exact value of ρ.
3. **Cell-based potency values.** The measured ID50s conflate cell entry, TK phosphorylation, cellular-kinase phosphorylation, polymerase inhibition, deamination and stability; they are not binding constants.
4. **Single static structure.** One crystal conformation at 2.37 Å, one pocket, no induced fit, no explicit water, no MD. The clinically relevant TK mutants (notably the acyclovir-resistance mutations in the TK gene) were not docked.
5. **No local data.** No Pakistani HSV-1 prevalence or acyclovir-resistance data were used; the policy section (§7) therefore proposes a local measurement before any spending.
6. **Islamic-canon limit.** The literature sweep covered the available digitised canon relevant to the question; no canonical work addresses viral thymidine kinase, and no untranslated manuscript was consulted. The canon contributes the policy principle in §7, not evidence for the docking claim.

## 6. Conclusion

On the 2.37 Å HSV-1 thymidine kinase structure 1KI2, AutoDock Vina ranks seven nucleoside analogues with a Spearman ρ of +0.14 (n = 7, spread 1.14 kcal/mol, inside the noise). The most potent measured drug, brivudin, scores fourth; the reference drug, acyclovir, scores sixth; the compound that scores best, vidarabine, is 700-fold weaker than brivudin in cells. For this series, Vina cannot triage HSV-1 TK nucleosides — and the deeper problem is that the cell ID50 measures several enzymes at once, of which TK is only the first. The next step is not more docking: it is one 8-week biochemical TK phosphorylation assay of the same seven compounds under one set of conditions, which will settle whether the literature or the dock is the outlier.

## 7. Policy implications

**Decision-maker:** the Drug Regulatory Authority of Pakistan (DRAP) and the Higher Education Commission (HEC) research-funding panels, with university pharmacology and virology departments as the executing labs. **Decision:** whether to fund a domestic HSV-1 programme for Pakistan — an in-vitro TK phosphorylation assay platform plus a local survey of acyclovir-resistant HSV-1 in immunocompromised patients — or to spend the same funds on importing candidate antivirals for investigator-led use. **Exact change:** fund one 8–12-week programme first — the TK assay of the seven nucleosides reported here, run at a Pakistani university lab, with the pre-registered decision rule in §4.5, plus resistance testing on HSV-1 isolates from two Pakistani hospitals to establish the local prevalence of TK-mutant, acyclovir-resistant virus — instead of committing import or trial funds to any analogue selected by docking alone. **Reversal condition:** if the TK assay ranks the analogues in the Vina order, stop and re-examine the published potency records before spending further; if no analogue beats brivudin in the assay, stop the analogue line and redirect the funds to the resistance question, where the clinical need is already established. The principle is maslaha — public interest — under the higher objective of preserving life (hifz al-nafs): HSV-1 infects 3.8 billion people worldwide, and the cheapest way to serve Pakistani patients is to test before buying — a single assay programme plus a resistance survey costs a fraction of one imported antiviral course, and the classical precedent is the communal management of disease as a matter of public action and public money spent where it can be verified, rather than private remedy bought on trust. The alternative — advancing a docking-picked analogue into trials — spends public money on the compound this paper shows is most likely not the best drug, and possibly on a drug whose weakness is a deaminase the dock cannot see.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. World Health Organization. Herpes simplex virus: fact sheet. Geneva: WHO; 2025. https://www.who.int/news-room/fact-sheets/detail/Herpes-simplex-virus (3.8 billion people under age 50, 64%, with HSV-1 infection in 2020; 376 million with genital HSV-1 infection aged 15–49.)
2. James C, Harfouche M, Welton NJ, Turner KME, Abu-Raddad LJ, Gottlieb SL, Looker KJ. Herpes simplex virus: global infection prevalence and incidence estimates, 2016. *Bull World Health Organ.* 2020;98(5):315–329. doi:10.2471/BLT.19.237149. PMID: 32514197. (3,752 million people with HSV-1 infection, 66.6% of 0–49-year-olds, in 2016.)
3. De Clercq E. Comparative efficacy of antiherpes drugs in different cell lines. *Antimicrob Agents Chemother.* 1982;21(4):661–663. (Single-assay source for all seven ID50 values: Table 1, Vero-cell column, HSV-1 strain KOS — brivudin 0.1, cytarabine 0.15, FIAC 0.2, idoxuridine 0.7, acyclovir 0.9, vidarabine 70, BVaraU 200 µg/ml; the paper's text confirms the rank order BVDU > FIAC > ACV in most cell lines including Vero.)
4. Champness JN, Bennett MS, Wien F, et al. Exploring the active site of herpes simplex virus type-1 thymidine kinase by X-ray crystallography of complexes with acyclovir and other ligands. *Proteins.* 1998;32(3):350–361. (PDB 1KI2: HSV-1 TK with ganciclovir, X-ray, 2.37 Å; acyclovir described as "a relatively poor substrate for thymidine kinase".)
5. Elion GB, Furman PA, Fyfe JA, de Miranda P, Beauchamp L, Schaeffer HJ. Selectivity of action of an antiherpetic agent, 9-(2-hydroxyethoxymethyl)guanine. *Proc Natl Acad Sci USA.* 1977;74(12):5716–5720. (Acyclovir's selectivity: phosphorylation by viral TK several hundred times more efficiently than by cellular TK.)
6. Trott O, Olson AJ. AutoDock Vina: improving the speed and accuracy of docking with a new scoring function, efficient optimization, and multithreading. *J Comput Chem.* 2010;31(2):455–461. doi:10.1002/jcc.21334. PMID: 19499576.
7. Mendez D, Gaulton A, Bento AP, et al. ChEMBL: towards direct deposition of bioassay data. *Nucleic Acids Res.* 2019;47(D1):D930–D940. doi:10.1093/nar/gky1075. PMID: 30398656.
8. UniProtKB. P0DTH5: Thymidine kinase (gene UL23), herpes simplex virus type 1. https://www.uniprot.org/uniprotkb/P0DTH5/entry
9. RCSB Protein Data Bank. PDB ID 1KI2: herpes simplex virus type 1 thymidine kinase with ganciclovir, X-ray, 2.37 Å. https://www.rcsb.org/structure/1KI2

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-192-2026-12-04.json` (structure, audited centre, per-compound affinity, poses, PubChem CIDs and HSV-1 ID50 values). Target: HSV-1 thymidine kinase, UniProt P0DTH5. Structure: PDB 1KI2. No additional data were generated.
