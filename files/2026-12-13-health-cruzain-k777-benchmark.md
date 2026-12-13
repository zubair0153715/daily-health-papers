# K777 Docks Second to Itself: A Vina Benchmark at Trypanosoma cruzi Cruzain (3I06) and the Covalent-Bond Confounder Docking Cannot See

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-13 · **Health Papers Agent — Paper #206** (daily 5-paper run)

**Keywords:** cruzain; cruzipain; Trypanosoma cruzi; Chagas disease; K777; K11777; vinyl sulfone; cysteine protease; molecular docking; AutoDock Vina

---

## Abstract

Chagas disease infects an estimated 6 to 7 million people, yet treatment still rests on benznidazole and nifurtimox, two old nitroheterocyclic drugs with frequent toxicity and poor performance once chronic cardiomyopathy is established. Cruzain (cruzipain), the major cysteine protease of Trypanosoma cruzi, is a validated preclinical target, and the vinyl sulfone K777 (K11777) is its best-known investigational inhibitor — a reference compound here, not an approved medicine. We asked whether standard docking can rank K777 against known cruzain inhibitors: at the 1.10 Å T. cruzi cruzain structure bound to a purine nitrile (PDB 3I06), we docked K777 and four ChEMBL cruzain ligands with AutoDock Vina under one protocol. The best scorer was CHEMBL91704 (−7.97 kcal/mol), ahead of K777 itself (−7.96) by 0.01 kcal/mol — but CHEMBL91704 is K777, retrieved by the pipeline as its own comparator, so the top of the table is a duplicate, not a discovery. The best distinct comparator, an aldehyde (CHEMBL5079418, ChEMBL Ki 0.5 nM), scored −7.40, and the full table spans 1.79 kcal/mol, inside Vina's ±1–2 kcal/mol noise. **K777 is an irreversible covalent vinyl sulfone that bonds to the catalytic Cys25, and standard Vina does not model covalent bond formation, so its score prices only the non-covalent encounter complex and cannot be compared like-for-like with reversible ligands.** No compound here carries a PAINS alert, but every comparator is itself a reactive warhead compound. The claim would be refuted if a time-dependent cruzain inactivation assay (kinact/KI) reproduced the docking order, or if covalent docking at a second cruzain structure separated K777 from the distinct comparators by more than 2 kcal/mol.

---

## 1. Introduction

Chagas disease (American trypanosomiasis), caused by the protozoan parasite *Trypanosoma cruzi*, infects an estimated 6 to 7 million people worldwide, with about 75 million at risk of infection [1]. It is endemic across Latin America and increasingly seen elsewhere through migration. Pakistan is not an endemic country, and this paper makes no claim about local transmission; the relevance for a Pakistani pharmacy reader is different. Chagas is the clearest worked example in parasitology of a validated enzyme target, a potent inhibitor series, and a treatment gap that has persisted for decades — exactly the situation in which cheap computational claims are most likely to be oversold, and therefore the situation where a benchmark that states its own limits has value.

Treatment has not moved. The World Health Organization lists two antiparasitic medicines, benznidazole and nifurtimox, both nearly 100% effective if given soon after infection but much less useful later, and neither to be taken in pregnancy or in kidney or liver failure [1]. The BENEFIT trial randomised 2,854 patients with established Chagas cardiomyopathy to benznidazole or placebo for up to 80 days and followed them for a mean of 5.4 years: parasite detection fell, but the primary cardiac outcome did not significantly improve (27.5% versus 29.1%) [6]. That result is the clinical backdrop to every cruzain paper: killing the parasite late does not reverse established heart damage, so a new drug must be safer, earlier, or both — properties no docking score measures.

Cruzain, also called cruzipain, is the major cysteine protease of *T. cruzi*, a papain/cathepsin-L family enzyme present across life stages and implicated in host-cell entry and immune evasion [4, 5]. Its catalytic residues are Cys25 and His162 [4]. The target is not speculative. Engel and colleagues showed in 1998 that cysteine protease inhibitors designed against cruzain rescued mice from lethal *T. cruzi* infection, and that the vinyl sulfone N-methyl piperazine-Phe-homoPhe-vinyl sulfone phenyl — the compound later named K777 or K11777 — produced parasitological cure by repeated negative hemaculture in most treated animals [2]. Doyle and colleagues later showed the same inhibitor cured infection even in immunodeficient Rag1-knockout mice [11]. K777 went through extensive preclinical testing and was reported safe in rodents, dogs and non-human primates, with a proposed rodent dose of 50 mg/kg twice daily for 20 days [5]. It has never become an approved human medicine. In this paper K777 is a benchmark reference only, and nothing here should be read as describing an available treatment.

The mechanism matters more than the potency. K777 is a peptidomimetic vinyl sulfone (C32H38N4O4S, molecular weight about 574.7) that inhibits cruzain irreversibly by covalent addition of the catalytic Cys25 thiol across its vinyl sulfone double bond [4, 5]. Its measured potency is therefore a rate — inactivation kinetics, conventionally kinact/KI — not an equilibrium affinity. Kerr and colleagues reported the crystal structure of cruzain bound to K11777 (PDB 2OZ2, 1.95 Å) together with inhibition kinetics for cruzain, rhodesain and falcipain-3 [3]. Any method that scores only non-covalent contacts is, for this compound, scoring the encounter complex before the chemistry that makes it work.

That is the gap this paper attacks. Docking screens against cruzain are common, and they routinely place a reference inhibitor in the table and declare hits that "beat" it. Before anyone runs such a screen, two questions need a direct answer. First, under one standard protocol at a solved *T. cruzi* cruzain structure, where does K777 actually rank against known cruzain ligands? Second, what does that ranking mean when the reference drug's mechanism is covalent and the comparators carry reactive warheads of their own?

**Falsifiable hypothesis:** at the 3I06 cruzain pocket, Vina will rank K777 first among known cruzain ligands, with a gap larger than 2 kcal/mol over the worst comparator. **Causal identification: association only** — docking scores are a computational association between a ligand and a static structure, not a causal claim about cruzain inhibition in a parasite, and the comparison is confounded by the covalent mechanism of K777, which standard Vina does not model (see §2.4). The hypothesis is stated so it can fail, and §3 reports that it does.

## 2. Methods

### 2.1 Literature basis

Sources were checked on 2026-12-13 against PubMed, RCSB PDB and WHO records, plus the research-team digest of 2026-11-14, which contained no cruzain or Chagas item; the sweep therefore rests on the targeted records cited. Every reference below was verified by PMID or DOI in a retrieved record. No citation was taken from memory. ChEMBL target CHEMBL3563 (cruzipain, *T. cruzi*) supplied the comparator ligands and their recorded activities through the LeadForge pipeline; those activity values are reported as recorded, with their limits discussed in §3.3, and are not treated as independently verified measurements.

### 2.2 Molecular docking

The LeadForge pipeline resolved the target to UniProt P25779, cruzipain, organism *Trypanosoma cruzi* — audited and correct; no human cathepsin was substituted. ChEMBL target CHEMBL3563 (cruzipain, *T. cruzi*) returned 52 bioactivities. K777 identity was verified against PubChem (CID 9851116 in the pipeline record) and by formula: the query compound is C32H38N4O4S, molecular weight 574.75, matching K777/K11777. Docking used AutoDock Vina [9] under the standard protocol of this series: one receptor, one grid centre, a 22.5 Å cubic box, exhaustiveness 8, three poses per ligand, best pose reported.

The receptor is PDB 3I06, cruzain covalently bound to a purine nitrile, 6-[(3,5-difluorophenyl)amino]-9-ethyl-9H-purine-2-carbonitrile (ligand QL2), at 1.10 Å resolution, source organism *Trypanosoma cruzi* [7]. The grid centre was set by the pipeline's ligand-centroid routine (`dock._ligand_center`), never hand-picked, and was verified numerically for this paper: the routine returned (−5.53, −36.07, 2.34), and the independently computed centroid of the 23 QL2 atoms in the deposited file is (−5.53, −36.07, 2.34) — identical. The centre is therefore the co-crystallised ligand site, the cruzain active-site pocket, not a buffer molecule or a surface site. Five compounds were docked: K777 (labelled QUERY) and the four highest-ranked ChEMBL ligands. Raw output is in `hidden_files/dock-HP-173-2026-12-13.json`.

One audit finding belongs in Methods because it changes how Results must be read. The top-ranked ChEMBL ligand, CHEMBL91704, has Tanimoto similarity 1.0 to K777, the same formula C32H38N4O4S, the same molecular weight and the same descriptors; its SMILES is K777 with defined stereochemistry where the query SMILES left stereocentres undefined. CHEMBL91704 is K777 itself, retrieved from ChEMBL as a known cruzain ligand. It was kept in the table, labelled as the duplicate it is, rather than silently removed — a benchmark that hides its own duplicate would be worthless.

### 2.3 PAINS screen

Every docked compound was screened with the RDKit implementation of the PAINS filters of Baell and Holloway [10]. A PAINS alert, had one appeared, would have been reported and would have changed the validation design. In the event, no compound in the table carries a PAINS alert. That clean result must not be over-read: PAINS filters catch promiscuous assay interference, not intended covalent reactivity, and every compound here is a designed reactive-warhead inhibitor (§3.3).

### 2.4 Honesty limits

**K777 is an irreversible covalent vinyl sulfone, and standard AutoDock Vina does not model covalent bond formation to the catalytic Cys25.** Its docking score therefore estimates only the non-covalent encounter complex. The same applies, in varying degree, to the aldehyde and nitroalkene comparators. Docking is not activity; Vina's typical error is ±1–2 kcal/mol, so gaps below 2 kcal/mol are noise in this series' convention. One static structure was used; no molecular dynamics, no free-energy refinement and no covalent docking were run. No experimental data were generated. Nothing in this paper is a clinical recommendation, and K777 is investigational and unapproved.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Target (PDB) | Best affinity (kcal/mol) | Poses (kcal/mol) | ChEMBL activity as recorded | PAINS |
|---|---|---|---|---|---|
| CHEMBL91704 (= K777, duplicate) | Cruzain, *T. cruzi* (3I06) | −7.97 | −7.97, −7.79, −7.78 | IC50 0.2 nM | none |
| K777 (QUERY, reference) | Cruzain, *T. cruzi* (3I06) | −7.96 | −7.96, −7.91, −7.68 | — (reference) | none |
| CHEMBL5079418 (aldehyde) | Cruzain, *T. cruzi* (3I06) | −7.40 | −7.40, −7.22, −7.10 | Ki 0.5 nM | none |
| CHEMBL128135 (aldehyde) | Cruzain, *T. cruzi* (3I06) | −6.72 | −6.72, −6.68, −6.61 | Ki 0.44 nM | none |
| CHEMBL3907022 (nitroalkene) | Cruzain, *T. cruzi* (3I06) | −6.18 | −6.18, −6.09, −6.07 | Ki 0.44 nM | none |

K777 ranks second of five, beaten only by itself. The 0.01 kcal/mol gap between the two K777 entries is the entire effect of defined versus undefined stereochemistry in the input SMILES under this protocol — a useful internal control, and a direct measure of how meaningless small gaps are: the same molecule, docked twice, does not score identically. The best distinct comparator, the aldehyde CHEMBL5079418, scores −7.40, which is 0.56 kcal/mol behind K777 — well inside noise. The remaining two comparators score −6.72 and −6.18. The full table spans 1.79 kcal/mol, from −7.97 to −6.18, so even the best-to-worst gap does not clear the 2 kcal/mol bar this series requires before calling a ranking resolved. The falsifiable hypothesis in §1 therefore fails on both clauses: K777 is not first (its duplicate is), and no gap in the table exceeds 2 kcal/mol.

Pose consistency is good in the narrow sense: each compound's three poses span 0.11 to 0.28 kcal/mol, so the search is converging to one pocket rather than scattering. That says the protocol is stable. It says nothing about whether the scores track potency, and §3.3 shows they do not.

### 3.2 Comparison with published docking

No published Vina score for K777 at 3I06 was found in the verified sweep, so no direct numerical comparison is claimed. What the literature does provide is the experimental anchor docking cannot reproduce: the cruzain–K11777 crystal structure at 1.95 Å (2OZ2) showing the covalent complex [3], and NMR chemical-shift mapping of the cruzain–K777 covalent complex confirming active-site binding at Cys25/His162 [4]. The 3I06 receptor used here is itself a covalent complex, with a purine nitrile [7], and the earlier cruzain structures were likewise covalent-inhibitor complexes [8]. There is no apo structure of active cruzain in routine use, because the enzyme self-proteolyses [4]; every docking receptor for this target is a pocket already shaped by a covalent ligand, which is a further reason scores are not neutral measurements.

### 3.3 The standardisation / quality problem

Three confounders decide what this table can mean. First, the duplicate: a similarity-ranked pipeline will always retrieve the reference drug itself from ChEMBL when the reference is a known ligand of the target, and any "hit beats reference" claim that does not deduplicate by structure is at risk of reporting the reference against itself. Here the duplicate was caught by audit; in an unaudited screen it would have been reported as the top hit.

Second, the recorded activities. ChEMBL lists IC50 0.2 nM for CHEMBL91704 and Ki values of 0.44–0.5 nM for the comparators. For irreversible and reversible-covalent inhibitors, a single IC50 or Ki number without incubation time, substrate concentration and enzyme concentration is not a comparable quantity: apparent potency grows with pre-incubation because inactivation accumulates. The docking order also runs against these recorded values — CHEMBL128135 and CHEMBL3907022 carry the same recorded Ki (0.44 nM) yet dock 0.54 kcal/mol apart, and both dock behind an aldehyde recorded as less potent. With four distinct compounds no correlation statistic is worth computing; the honest statement is that the table shows no usable tracking between score and recorded activity.

Third, warhead reactivity and selectivity. K777 was originally developed against human cathepsin S and inhibits mammalian cysteine proteases as well as cruzain [5]; later work found its major cellular target can be host cathepsin B, and it irreversibly inhibits CYP3A4 and is a P-glycoprotein substrate, with oral bioavailability around 5–20% [12]. Reversible nitrile inhibitors were pursued precisely to escape some of these liabilities, and showed promise in mouse models [13], while other nitrile series killed parasites more potently than they inhibited cruzain, questioning whether cruzain potency alone predicts anti-trypanosomal activity [14]. A docking score at cruzain alone is silent on every one of these deciding properties.

## 4. Discussion

### 4.1 The reframe

The result reframes the usual screen. The question is not "which compound beats K777 by docking?" — under this protocol the only compound that beats K777 is K777, by 0.01 kcal/mol, and the best distinct compound is within noise. The useful question is "what would a docking table have to look like before it meant anything for a covalent target?" The answer from this benchmark: deduplication by structure first, gaps above 2 kcal/mol, a covalent-aware method, and a time-dependent enzyme assay as the arbiter. A table that lacks those is decoration.

### 4.2 Why the "win" must not be over-read

K777's −7.96 looks like a strong score, and it is tempting to read the 0.56–1.78 kcal/mol margins over distinct comparators as superiority. They are not. All margins sit inside Vina's ±1–2 kcal/mol noise, the duplicate entry proves the same molecule can move by 0.01 kcal/mol on stereochemistry notation alone, and the score omits the covalent step that is K777's actual mechanism. Equally, the comparators' weaker scores do not make them weaker drugs: two carry recorded sub-nanomolar Ki values, and reversible inhibitors may be preferable in vivo for reasons docking cannot see [13, 14].

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

No PAINS alerts were found, so classic assay-interference controls are not the binding constraint here. The binding constraint is reactivity control: in any follow-up assay, time-dependence, jump-dilution recovery, and a Cys25-to-Ala mutant or active-site-blocked enzyme control are what separate genuine covalent inactivation from nonspecific thiol reactivity. The validation design below builds those in from the start rather than adding them after a surprising result.

### 4.4 Testable hypotheses

1. **Deduplication hypothesis:** in similarity-ranked cruzain screens, the reference compound appears among retrieved ChEMBL ligands whenever it is a known ligand. Falsifier: a screen of this design in which K777 is absent from the retrieved set despite CHEMBL91704 being present in ChEMBL.
2. **Noise hypothesis:** re-docking the same five compounds at a second cruzain structure (for example 2OZ2, the K777 complex [3]) will reorder at least one pair separated here by less than 2 kcal/mol. Falsifier: identical ordering with all gaps preserved above 2 kcal/mol.
3. **Mechanism hypothesis:** measured kinact/KI for K777 will rank it ahead of the reversible comparators by a margin far larger than the 0.56 kcal/mol docking gap, because the covalent step dominates. Falsifier: kinact/KI values that reproduce the docking order and spacing.
4. **Selectivity hypothesis:** K777 will inactivate human cathepsin L or S at rates within an order of magnitude of cruzain, as its history predicts [5]. Falsifier: a selectivity window above 100-fold in matched kinact/KI assays.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Weeks 1–2: obtain or express recombinant cruzain catalytic domain by published routes [4]; confirm activity with a fluorogenic substrate and active-site titration. Weeks 3–6: time-dependent inhibition assays for K777 and the three distinct comparators — progress curves at several inhibitor concentrations, kinact/KI from kobs plots, jump-dilution to test reversibility, and a thiol-reactivity counter-screen (glutathione adduct check) to exclude nonspecific reactivity. Weeks 7–9: matched assays against human cathepsin L and S for the selectivity window. Weeks 10–12: parasite-stage testing only if enzyme and selectivity data justify it, through a collaborating parasitology laboratory, since *T. cruzi* culture is not a routine pharmacy-department activity in Larkana. Decision rule stated in advance: a comparator advances only if its kinact/KI or Ki is within 3-fold of K777 **and** its cathepsin selectivity window is at least 10-fold better; otherwise the docking table is retired as noise.

## 5. Limitations

1. **Covalent confounder (decisive).** Standard Vina does not model covalent bond formation to Cys25; K777's score is an encounter-complex estimate and is not like-for-like with reversible ligands.
2. **Noise.** The full table spans 1.79 kcal/mol, inside the ±1–2 kcal/mol error; no pairwise ranking is resolved.
3. **Duplicate comparator.** The top scorer is K777 itself (CHEMBL91704); only three distinct comparators were docked.
4. **Single structure.** One receptor (3I06), itself a covalent purine-nitrile complex [7]; no apo structure, no dynamics, no covalent docking, no free-energy method.
5. **Recorded activities not comparable.** ChEMBL IC50/Ki values for covalent inhibitors lack the time and concentration context needed for comparison, and were not independently verified.
6. **No experimental data.** No enzyme, parasite, selectivity or toxicity measurement was made; PAINS-clean does not mean selective or safe.
7. **Literature limits.** The 2026-11-14 digest had no Chagas item; the sweep rests on targeted verified records, not a systematic review.
8. **Islamic canon gap.** The maqasid principle in §7 rests on Al-Ghazali's *Al-Mustasfa* read in a translated excerpt of the maslaha passage, not the full Arabic text; Al-Shatibi's *Al-Muwafaqat* was not read in full, and the classical medical works (Ibn Sina's *al-Qanun fi al-Tibb*, Al-Razi's *Kitab al-Hawi*) contain no account of *T. cruzi* or cruzain and were not mined for one — inventing a classical precedent for Chagas disease would be dishonest. The sweep covered the available digitised canon relevant to the policy principle, not every manuscript ever written.

## 6. Conclusion

At the 1.10 Å cruzain structure 3I06, K777 docks second of five at −7.96 kcal/mol, beaten only by its own ChEMBL duplicate at −7.97, with the best distinct comparator 0.56 kcal/mol behind and the whole table spanning 1.79 kcal/mol — inside docking noise, and silent on the covalent Cys25 chemistry that makes K777 work. The honest conclusion is not that K777 is weak or strong, but that a standard docking table cannot rank covalent cruzain inhibitors, and can actively mislead when the reference is retrieved as its own comparator. The next step is a time-dependent inactivation assay with selectivity counter-screens, not a bigger docking run.

## 7. Policy implications

**Decision-maker: university pharmacy departments and research funders in Pakistan (including SMBBMU).** Decision: what evidence to require before a computational "better than the reference drug" claim is presented, funded or sent for publication. **Exact change: require, as a condition of departmental sign-off, (i) structure-level deduplication of the reference compound against retrieved ligands, (ii) gaps above 2 kcal/mol before any ranking language is used, and (iii) for covalent targets, a time-dependent enzyme assay (kinact/KI) with a human off-target counter-screen before any superiority claim leaves the department — instead of accepting a single-structure docking table as a result.** Reversal condition: if a validated covalent-docking protocol is shown, on a blinded cruzain set, to reproduce kinact/KI ordering with gaps that survive a second structure, docking may be accepted as triage evidence without the assay-first rule. **Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP).** Decision: whether any cruzain inhibitor should be considered for import or trial activity in Pakistan. **Exact change: do not — Chagas disease is not endemic in Pakistan [1], K777 is unapproved everywhere, and no registration or compassionate-use pathway should be opened on preclinical docking or mouse data; resources belong to endemic-region trials and to diseases Pakistan actually carries.** Reversal condition: a cruzain inhibitor with regulatory approval in an endemic country and human safety data would reopen the question for traveller and migrant medicine. The Islamic principle behind both recommendations is *hifz al-nafs* (preservation of life) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). Spending scarce research money on an unrankable docking claim, or importing an unapproved covalent drug for a disease Pakistan does not have, fails the public-benefit test; requiring the assay that actually decides, and directing effort where the burden is, passes it. Cruzain biology has no classical precedent and none is claimed; the principle governs the decision, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. World Health Organization. Chagas disease (American trypanosomiasis) — fact sheet: an estimated 6 to 7 million people infected with *Trypanosoma cruzi*, 75 million at risk; treatment benznidazole and nifurtimox. WHO; accessed 2026-12-13.
2. Engel JC, Doyle PS, Hsieh I, McKerrow JH. Cysteine protease inhibitors cure an experimental *Trypanosoma cruzi* infection. J Exp Med. 1998;188(4):725–734. doi:10.1084/jem.188.4.725. PMID: 9705954.
3. Kerr ID, Lee JH, Farady CJ, Marion R, Rickert M, Sajid M, Pandey KC, Caffrey CR, Legac J, Hansell E, McKerrow JH, Craik CS, Rosenthal PJ, Brinen LS. Vinyl sulfones as antiparasitic agents and a structural basis for drug design. J Biol Chem. 2009;284:25697–25703. doi:10.1074/jbc.M109.014340. PMID: 19620707. (Cruzain–K11777 structure, PDB 2OZ2.)
4. Lee GM, Balouch E, Goetz DH, Lazic A, McKerrow JH, Craik CS. Mapping inhibitor binding modes on an active cysteine protease via nuclear magnetic resonance spectroscopy. Biochemistry. 2012;51(50):10087–10098. doi:10.1021/bi301305k. PMID: 23181936.
5. McKerrow JH. Update on drug development targeting parasite cysteine proteases. PLoS Negl Trop Dis. 2018;12(8):e0005850. doi:10.1371/journal.pntd.0005850. PMID: 30138309.
6. Morillo CA, Marin-Neto JA, Avezum A, Sosa-Estani S, Rassi A Jr, Rosas F, et al.; BENEFIT Investigators. Randomized trial of benznidazole for chronic Chagas' cardiomyopathy. N Engl J Med. 2015;373(14):1295–1306. doi:10.1056/NEJMoa1507574. PMID: 26323937.
7. Ferreira RS, Shoichet BK, McKerrow JH, et al. Identification and optimization of inhibitors of trypanosomal cysteine proteases: cruzain, rhodesain, and TbCatB. J Med Chem. 2010;53:52–60. doi:10.1021/jm901069a. PMID: 19908842. (Cruzain–purine nitrile structure, PDB 3I06, 1.10 Å.)
8. Gillmor SA, Craik CS, Fletterick RJ. Structural determinants of specificity in the cysteine protease cruzain. Protein Sci. 1997;6:1603–1611. doi:10.1002/pro.5560060801. (PDB 1AIM.)
9. Trott O, Olson AJ. AutoDock Vina: improving the speed and accuracy of docking with a new scoring function, efficient optimization, and multithreading. J Comput Chem. 2010;31(2):455–461. doi:10.1002/jcc.21334. PMID: 19499576.
10. Baell JB, Holloway GA. New substructure filters for removal of pan assay interference compounds (PAINS) from screening libraries and for their exclusion in bioassays. J Med Chem. 2010;53:2719–2740. doi:10.1021/jm901137j. PMID: 20131845.
11. Doyle PS, Zhou YM, Engel JC, McKerrow JH. A cysteine protease inhibitor cures Chagas' disease in an immunodeficient-mouse model of infection. Antimicrob Agents Chemother. 2007;51(11):3932–3939. doi:10.1128/AAC.00436-07. PMID: 17698625.
12. Tetrafluorophenoxymethyl ketone cruzain inhibitors with improved pharmacokinetic properties as therapeutic leads for Chagas' disease. Bioorg Med Chem Lett. 2015;25(21):4834–4837. doi:10.1016/j.bmcl.2015.06.066. PMID: 26144347. (K777 oral bioavailability ~5–20%, irreversible CYP3A4 inhibition, P-glycoprotein substrate, host cathepsin B target.)
13. Ndao M, Beaulieu C, Black WC, Isabel E, Vasquez-Camargo F, Nath-Chowdhury M, Massé F, Mellon C, Methot N, Nicoll-Griffith DA. Reversible cysteine protease inhibitors show promise for a Chagas disease cure. Antimicrob Agents Chemother. 2014;58(2):1167–1178. doi:10.1128/AAC.01855-13.
14. Burtoloso ACB, de Albuquerque S, Furber M, Gomes JC, Gonçalez C, Kenny PW, et al. Anti-trypanosomal activity of non-peptidic nitrile-based cysteine protease inhibitors. PLoS Negl Trop Dis. 2017;11(2):e0005343. doi:10.1371/journal.pntd.0005343.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-173-2026-12-13.json` (LeadForge pipeline output: UniProt P25779, ChEMBL target CHEMBL3563, PDB 3I06, centre (−5.53, −36.07, 2.34), box 22.5 Å, exhaustiveness 8). K777 PubChem CID 9851116 as recorded by the pipeline; comparator ChEMBL IDs CHEMBL91704, CHEMBL5079418, CHEMBL128135, CHEMBL3907022. No additional data were generated.
