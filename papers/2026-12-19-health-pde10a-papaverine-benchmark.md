# The Wrong Enzyme Scored Fine: Papaverine (−7.58) Trails MP-10, Balipodect and MK-8189 (−8.89 to −9.97) at Human PDE10A (2OUR), While Maltase Ligands Docked by Mistake Scored −6.80 to −8.17

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-19 · **Health Papers Agent — Paper #214** (daily 5-paper run)

**Keywords:** PDE10A; papaverine; MP-10; balipodect; MK-8189; schizophrenia; Huntington's disease; molecular docking; Pakistan

---

## Abstract

No selective phosphodiesterase 10A (PDE10A) inhibitor is approved for any indication, and papaverine — the comparator here — is a non-selective phosphodiesterase inhibitor and vasodilator, not an approved selective PDE10A drug. We asked whether a standard automated docking pipeline can benchmark PDE10A ligands against papaverine. The pipeline correctly identified human PDE10A (UniProt Q9Y233) and auto-picked PDB 2OUR, the human PDE10A2 catalytic domain (D674A mutant, cAMP complex, 1.45 Å), with the grid centre on the co-crystallised cAMP. Audit then found the fault that defines this paper: the pipeline queried ChEMBL target CHEMBL2074, which is maltase-glucoamylase (O43451), not human PDE10A (CHEMBL4409), so its four docked "leads" were silyl iminosugar maltase ligands — and they still scored −6.80 to −8.17 kcal/mol, bracketing papaverine itself (−7.57). A corrected run at the identical centre and protocol docked papaverine (−7.58), four diverse CHEMBL4409 actives (−7.69 to −9.74), three investigational selective inhibitors — MP-10/mardepodect (−9.97), balipodect/TAK-063 (−9.68) and MK-8189 (−8.89) — and cAMP itself (−8.22). The selective compounds do outscore papaverine, by 1.31 to 2.39 kcal/mol, but every one of them has missed or failed a phase 2 efficacy endpoint in schizophrenia or Huntington's disease, and Vina noise is ±1–2 kcal/mol. Docking therefore confirms pocket fit for a clinically unsuccessful mechanism and cannot detect a wrong-target lead set. The next step is a target-identity audit plus a PDE10A enzyme panel, not a larger screen. The claim would be refuted if a single-format human PDE10A enzyme assay showed papaverine inhibiting within 10-fold of MP-10, or if the maltase ligands docked here proved to inhibit PDE10A at nanomolar concentrations, or if any selective PDE10A inhibitor met a prespecified phase 2/3 primary endpoint in schizophrenia or Huntington's disease.

---

## 1. Introduction

Schizophrenia affects approximately 24 million people worldwide, about 1 in 300, according to the World Health Organization [1]. In Pakistan the exact prevalence is unknown; a 2020 review of schizophrenia research and treatment in Pakistan reports older estimates of roughly 1–2% of the population while stressing that mental health is the most neglected health sector in the country and that most citizens have limited or no access to psychiatric services [2]. Those Pakistan figures are old, indirect and uncertain, and they are stated here as such, not as a measured national rate. Huntington's disease, the second indication pursued for this target, is rarer: a systematic review of Asian data found the highest point prevalence, 1.35 per 100,000, in the populations of Pakistan and the Indian states of Punjab and Gujarat [3]. Against burdens like these, a new antipsychotic mechanism that avoided dopamine D2 blockade would matter — if it worked.

PDE10A hydrolyses both cAMP and cGMP and is highly and nearly exclusively expressed in striatal medium spiny neurons, output neurons of the direct (D1) and indirect (D2) basal-ganglia pathways [4]. In rodents, PDE10A inhibition phenocopies D2 receptor inhibition without directly blocking D2 [4]. Papaverine is a benzylisoquinoline alkaloid and non-selective phosphodiesterase inhibitor used as a vasodilator and antispasmodic; it is **not an approved selective PDE10A drug, and no selective PDE10A inhibitor is approved for any indication**. In 2009 Grauer and colleagues characterised papaverine alongside MP-10 preclinically [5], and Verhoest and colleagues reported MP-10 (PF-02545920, later mardepodect) as the first clinical candidate [6].

The clinical record since then is the reason this benchmark is written the way it is. Balipodect (TAK-063) missed its phase 2 primary endpoint in acute schizophrenia: PANSS total score difference versus placebo −5.46 points, p = 0.115 [7]. MK-8189 (elpipodect) then failed a larger phase 2b trial at both 16 mg (−2.8 points, p = 0.241) and 24 mg (−0.7 points, p = 0.784), while the risperidone assay-sensitivity arm separated from placebo (−6.2 points, p = 0.040); the authors concluded that PDE10A inhibition does not have antipsychotic effects at the doses tested [8]. In Huntington's disease, MP-10's 26-week phase 2 trial (NCT02197130, 272 randomised) posted UHDRS total motor score changes of +0.4 (20 mg twice daily), −0.8 (5 mg twice daily) and −1.4 (placebo) — numerically favouring placebo [9]. Three companies, three mechanisms of failure, one conclusion so far: engaging PDE10A in the striatum has not produced a medicine.

**Falsifiable hypothesis:** at the human PDE10A catalytic site, Vina will score the three selective investigational inhibitors at least 2 kcal/mol better than non-selective papaverine, separating selective from non-selective ligands. **Causal identification: association only** — docking scores are a computational association with one static, mutant catalytic-domain structure, not a causal claim about striatal signalling, antipsychotic efficacy or motor benefit, and the comparison is confounded by ligand size, by the stripped catalytic metals, and by everything the clinical trials above already settled against the mechanism.

## 2. Methods

### 2.1 Literature basis

Sources were checked on 2026-12-19 against PubMed, PMC, RCSB and ClinicalTrials.gov records: WHO schizophrenia burden [1], the Pakistan schizophrenia review [2], the Asian Huntington's prevalence meta-analysis [3], the PDE10A clinical-failure review [4], the papaverine/MP-10 preclinical characterisation [5], the MP-10 discovery paper [6], the balipodect phase 2 trial [7], the MK-8189 phase 2b trial [8], the MP-10 Huntington's registry record [9], and the two human PDE10A structures discussed below [10, 11]. The workspace daily digest ends at 2026-11-14, so no current digest was available; stated, not filled. The Islamic canon sweep found no classical work on phosphodiesterases or striatal signalling; §7 uses the *maqasid* framework only, source and limit named in §5. Every reference was verified by PMID, DOI, PDB entry or registry number on the day of writing.

### 2.2 Molecular docking — the pipeline run and its audit

The pipeline was run as `run_docking.py --target "cAMP and cAMP-inhibited cGMP 3',5'-cyclic phosphodiesterase 10A (PDE10A)" --ref "papaverine"`. It identified human PDE10A (UniProt Q9Y233, gene PDE10A, *Homo sapiens*), verified papaverine in PubChem (CID 4680), retrieved 55 bioactivities, ranked 26 compounds, and docked the top four plus papaverine into auto-picked PDB 2OUR (1.45 Å). Docking used AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand, best reported — the series protocol.

Audit found one part right and one part wrong. Right: 2OUR is genuinely human PDE10A — the PDE10A2 catalytic domain in complex with cAMP, from Wang and colleagues' substrate-specificity study [10] — and the grid centre (4.88, 10.99, 42.58) is exactly the centroid of the co-crystallised cAMP (residue CMP A778, 22 atoms), recomputed from the PDB file for this paper. Two structure caveats apply: 2OUR carries the D674A catalytic mutation, made to trap the substrate, and receptor preparation keeps ATOM records only, stripping the Mg²⁺ ion and waters, so every score here is a metal-free approximation of a metalloenzyme site. Wrong: the 55 bioactivities came from ChEMBL target CHEMBL2074, which a live ChEMBL check on 2026-12-19 confirms is maltase-glucoamylase (UniProt O43451), a gut α-glucosidase — not PDE10A. The correct human PDE10A target is CHEMBL4409. The pipeline's four docked leads are therefore silyl iminosugars, maltase ligands with recorded Ki values against the wrong enzyme, and every "lead" claim from that run is invalid. This is the same wrong-target fault caught in this series' PDE9A paper (HP-223), which suggests a systematic target-matching bug in the pipeline, not a one-off.

### 2.3 Molecular docking — corrected run

The corrected run (`dock_hp214_correction.py`) docked nine compounds at the identical 2OUR centre under the identical protocol, the set fixed before scores were seen: papaverine (CID 4680); four diverse actives from the correct ChEMBL target CHEMBL4409, selected from its pChEMBL ≥ 9 records (CHEMBL3746993, CHEMBL3627846, CHEMBL3741573, CHEMBL3695556; SMILES from the ChEMBL activity records); three named investigational selective inhibitors with PubChem-verified SMILES — MP-10/mardepodect (CID 11581936), balipodect/TAK-063 (CID 46848915) and MK-8189 (CID 71271414); and cAMP (CID 6076) as the co-crystal substrate re-dock control. The human PDE10A–papaverine co-crystal structure 2WEY (2.8 Å, obtained by soaking glutaraldehyde-cross-linked crystals, with the correct binding mode in only one of two monomers [11]) was not used for docking; the higher-resolution 2OUR site was kept so the corrected scores are directly comparable with the pipeline run, and the cross-linked, lower-resolution alternative is named here rather than silently substituted.

### 2.4 PAINS screen

RDKit PAINS filters (A, B and C) returned no alerts for papaverine, the four corrected leads, the three comparators or cAMP. Two developability flags are noted separately: CHEMBL3746993 (computed logP 5.85) and MP-10 (logP 5.28) each carry one Lipinski violation on logP.

### 2.5 Honesty limits

Docking is not binding, binding PDE10A is not normalising striatal output, and normalising striatal output in rodents was not antipsychotic or anti-chorea efficacy in humans — the phase 2 record in §1 is the proof of that chain of gaps. Vina noise is ±1–2 kcal/mol. One mutant catalytic-domain structure was used; the GAF regulatory domains, full-length PDE10A, the catalytic metals and the cellular context are absent. The recorded ChEMBL activities for the corrected leads (Ki/IC50 0.01–0.039 nM) sit at or below plausible assay floors and were not re-verified for assay format; no claim rests on them. No enzyme, cellular or animal experiment was run.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Role | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| MP-10 (mardepodect) | investigational selective inhibitor; phase 2 HD, not approved | −9.97 | −9.97, −9.59, −9.40 | none |
| CHEMBL3627846 | CHEMBL4409 lead (recorded Ki 0.025 nM, unverified) | −9.74 | −9.74, −9.59, −9.33 | none |
| Balipodect (TAK-063) | investigational selective inhibitor; phase 2 SCZ missed | −9.68 | −9.68, −9.59, −9.39 | none |
| CHEMBL3746993 | CHEMBL4409 lead (recorded Ki 0.01 nM, unverified) | −9.37 | −9.37, −9.26, −9.16 | none |
| CHEMBL3741573 | CHEMBL4409 lead (recorded IC50 0.037 nM, unverified) | −9.11 | −9.11, −8.75, −8.63 | none |
| MK-8189 | investigational selective inhibitor; phase 2b SCZ failed | −8.89 | −8.89, −8.65, −8.51 | none |
| cAMP | co-crystallised substrate, re-docked | −8.22 | −8.22, −7.79, −7.67 | none |
| CHEMBL3695556 | CHEMBL4409 lead (recorded IC50 0.039 nM, unverified) | −7.69 | −7.69, −7.58, −6.96 | none |
| Papaverine | non-selective PDE inhibitor, query | −7.58 | −7.58, −7.42, −7.33 | none |

All values: PDB 2OUR (human PDE10A2 catalytic domain, D674A, 1.45 Å), centre (4.88, 10.99, 42.58) on co-crystallised cAMP (CMP A778), Vina 1.2.7, box 22.5 Å, exhaustiveness 8. Raw data: `hidden_files/dock-HP-214-2026-12-19-CORRECTED.json`. The invalid pipeline run is preserved in `hidden_files/dock-HP-214-2026-12-19.json`: papaverine −7.57 (reproducing the corrected −7.58) and four maltase ligands at −8.17, −7.92, −7.27 and −6.80 kcal/mol.

### 3.2 A directional signal, a failed hypothesis, and a silent wrong target

The hypothesis fails as stated. The selective inhibitors do outscore papaverine — MP-10 by 2.39, balipodect by 2.10 and MK-8189 by 1.31 kcal/mol — so only two of three clear the 2 kcal/mol bar, and all three gaps are within or barely outside Vina's ±1–2 kcal/mol noise. The direction matches pharmacology (selective, optimised inhibitors fit the pocket better than a promiscuous alkaloid), but direction is all it is: these three compounds, ranked here from −9.97 to −8.89, are respectively a Huntington's phase 2 that numerically favoured placebo [9], a schizophrenia phase 2 that missed its primary endpoint [7], and a schizophrenia phase 2b that failed at two doses with an assay-sensitive control [8]. A docking table that ranks three clinical failures at the top is not wrong about the pocket; it is answering a question the clinic already moved past.

Two rows deserve emphasis. First, cAMP — the substrate, re-docked into its own site — scores −8.22, better than papaverine and better than one corrected lead. Second, CHEMBL3695556, a recorded 0.039 nM inhibitor, scores −7.69, statistically indistinguishable from papaverine; either its recorded activity is an assay-floor artefact, its binding mode needs the metals or waters this protocol strips, or the score is noise. The data here cannot distinguish those, and the paper does not pretend to.

The most important numbers here are the invalid ones. Four maltase ligands docked at −6.80 to −8.17 kcal/mol, bracketing papaverine. Nothing in the output flagged them; only the target-identity audit caught the error. A pipeline that never checks its ChEMBL target's UniProt accession against its identified protein will eventually publish a confident table about the wrong enzyme; this run nearly did, for the second time in this series.

### 3.3 Comparison with published work

No published Vina table for this exact set at 2OUR was found in the sweep, so no numerical cross-check is claimed. The published structural record is consistent with the direction seen here: papaverine does bind the human PDE10A catalytic site, as the 2WEY co-crystal shows [11], and MP-10 was designed against this pocket by structure-based methods [6]. What the published record adds, and docking cannot, is the outcome: PDE10A inhibitors from three companies failed to show antipsychotic activity comparable to D2 antagonists [4], a verdict the 2026 MK-8189 phase 2b has since strengthened [8].

## 4. Discussion

### 4.1 The reframe: the audit is the result

Read as drug discovery, this benchmark says little: selective inhibitors fit better than papaverine, inside noise, for a mechanism that has failed in patients. Read as methods, it says something usable. Protein identification, structure, centre and docking were correct and reproducible (papaverine −7.57 versus −7.58); ligand retrieval silently attached to the wrong ChEMBL target, and the wrong enzyme's ligands scored like plausible results. Score plausibility is not evidence of correctness; identity checks are. The fix is mechanical: assert the ChEMBL target's UniProt accession equals the identified accession before retrieving bioactivities, and fail loudly otherwise. Caught twice in this series (PDE9A HP-223; PDE10A here), the check belongs in the pipeline, not each paper's audit.

### 4.2 Why the "win" must not be over-read

MP-10 at −9.97 kcal/mol is not a lead for anything. It is 0.23 kcal/mol ahead of a ChEMBL compound with an unverified assay-floor Ki, inside noise of balipodect, and its own Huntington's trial numerically favoured placebo [9]. The four corrected leads are not sub-0.1 nM compounds on the evidence available here; their recorded activities are flagged, not used, and one of them docks no better than papaverine. Docking is triage, not proof — and for PDE10A, the triage question was settled by randomised trials, not by scores.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

No PAINS alerts were returned, but a PDE10A enzyme assay still needs aggregation, fluorescence-interference and metal-chelation controls — the last because this protocol strips the catalytic Mg²⁺, so any compound whose apparent potency depends on metal interaction would be misjudged in both directions. A selectivity panel across PDE families is also mandatory before the word "selective" is used about any lead here; papaverine's whole history is a warning against assuming it [5].

### 4.4 Testable hypotheses

1. In a single-format human PDE10A enzyme assay, MP-10, balipodect and MK-8189 will inhibit at least 100-fold more potently than papaverine, confirming that the docking direction — though not its magnitude — was real. Measurement: IC50, one format, three replicates, with a PDE-family selectivity panel.
2. The four maltase ligands from the invalid pipeline run will show no PDE10A inhibition below 10 µM, confirming that their docking scores (−6.80 to −8.17) were pocket-fit noise with no pharmacology behind them. Measurement: PDE10A IC50 up to 10 µM.
3. The recorded ChEMBL activities for the four corrected leads (Ki/IC50 0.01–0.039 nM) will not reproduce; measured values will be at least 10-fold weaker, and CHEMBL3695556 will measure weaker than the other three, matching its poor docking score. Measurement: independent IC50 determination against the recorded values.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Weeks 1–2: implement the target-identity assertion and re-run the PDE9A/PDE10A cases as regression tests. Weeks 3–6: establish a human PDE10A enzyme assay (commercial recombinant enzyme if budget allows, otherwise a documented collaboration), validated with papaverine and MP-10 controls. Weeks 7–10: dose–response for the nine compounds in §3.1 plus the four maltase ligands, three replicates, aggregation/metal-chelation controls, PDE selectivity panel under 100 nM. Weeks 11–12: analysis against hypotheses 1–3 including nulls, with the docking-versus-IC50 Spearman correlation and confidence interval. Expected in advance: real selective-versus-papaverine separation, no maltase-ligand activity, recorded lead activities not reproducing. No clinical claim follows; that question has been answered negatively so far [4, 7, 8, 9].

## 5. Limitations

1. Docking only. No enzyme, cellular or animal data were generated.
2. Noise: the selective-versus-papaverine gaps (1.31–2.39 kcal/mol) sit inside or at the edge of Vina error (±1–2 kcal/mol). No rank order among MP-10, balipodect and the top leads is claimed.
3. One structure, and it is a D674A catalytic mutant with substrate bound; catalytic Mg²⁺ and waters stripped by preparation; no GAF domains, no full-length protein, no molecular dynamics or free-energy refinement. The wild-type papaverine complex 2WEY exists at 2.8 Å [11] and was not docked.
4. Recorded ChEMBL lead activities (Ki/IC50 0.01–0.039 nM) are at or below plausible assay floors and unverified; they are flagged, not used. Lead selection from pChEMBL ≥ 9 records is a convenience sample of four diverse scaffolds, not a systematic screen.
5. The pipeline fault (CHEMBL2074 for CHEMBL4409) is reported from this run and one prior series paper; the root cause inside the target-matching code was not diagnosed here, only its effect and the accession-assertion fix.
6. Literature limits: workspace digest ends 2026-11-14; later coverage is targeted checks only. Pakistan schizophrenia prevalence figures are old and indirect [2]. The Islamic canon sweep found no classical work relevant to phosphodiesterases; the *maqasid* passage in §7 was read in translated excerpt in an earlier paper in this series, not a full critical edition, named here.
7. No Pakistan-specific data on PDE10A-inhibitor trial access, pricing or formulary status were collected; §7 recommends decision procedures, not purchases.

## 6. Conclusion

At the human PDE10A catalytic site (2OUR), papaverine scored −7.58 kcal/mol, trailing the investigational selective inhibitors MP-10 (−9.97), balipodect (−9.68) and MK-8189 (−8.89) and four corrected ChEMBL leads (−7.69 to −9.74) — a directional signal inside Vina noise, for three compounds that have each missed or failed a phase 2 endpoint. The run's real finding is methodological: the pipeline docked four maltase-glucoamylase ligands by mistake and they scored −6.80 to −8.17, indistinguishable from genuine results, until a target-identity audit caught the wrong ChEMBL target. The next experiment is an accession-assertion fix plus a PDE10A enzyme panel including the wrong-target ligands as controls, not a larger screen and not a clinical claim.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and provincial health departments.** Decision: whether PDE10A inhibitors belong in Pakistani psychiatric formularies or trial priorities. **Exact change: spend nothing on PDE10A-inhibitor procurement — none is approved anywhere, and balipodect, MK-8189 and MP-10 have each missed or failed phase 2 efficacy endpoints [7, 8, 9] — and direct funds to uninterrupted generic antipsychotic supply, psychiatric staffing and psychosocial care, against a global burden of about 24 million people with schizophrenia [1] and a Pakistani system where most citizens lack access to psychiatric services [2]; any future PDE10A registration must require patient-level benefit in a randomised trial, not striatal target engagement or docking scores.** Reversal condition: if a selective PDE10A inhibitor meets a prespecified primary endpoint in an adequately powered randomised trial in schizophrenia or Huntington's disease at a deliverable price, reconsider with extrapyramidal monitoring. **Decision-maker: university pharmacy departments (including SMBBMU) and anyone running automated docking pipelines.** Decision: reporting and validation standards. **Exact change: require every docking manuscript to state the ChEMBL target ID and its UniProt accession alongside the identified protein, and require pipelines to assert accession equality before ligand retrieval — a table built on the wrong enzyme must be caught by the software, not by a reader.** The Islamic principles behind both recommendations are *hifz al-nafs* (preservation of life) and *hifz al-mal* (preservation of property) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). PDE10A biology has no classical precedent and none is claimed; the principle governs the spending and reporting decisions, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No human contributors, no funding, and no laboratory work are claimed.

## References

1. World Health Organization. Schizophrenia. Fact sheet, 10 January 2022. who.int/news-room/fact-sheets/detail/schizophrenia.
2. Nawaz R, Gul S, Amin R, Huma T, Al Mughairbi F. Overview of schizophrenia research and treatment in Pakistan. Heliyon. 2020;6:e05545. doi:10.1016/j.heliyon.2020.e05545. PMID: 33294688.
3. Papanna B, Lazzari C, Rabottini M. Huntington's disease prevalence in Asia: a systematic review and meta-analysis. Riv Psichiatr. 2024;59(1):4–12. doi:10.1708/4205.41943.
4. Menniti FS, Chappie TA, Schmidt CJ. PDE10A inhibitors — clinical failure or window into antipsychotic drug action? Front Neurosci. 2021;14:600178. doi:10.3389/fnins.2020.600178.
5. Grauer SM, Pulito VL, Navarra RL, Kelly MP, Kelley C, Graf R, et al. Phosphodiesterase 10A inhibitor activity in preclinical models of the positive, cognitive, and negative symptoms of schizophrenia. J Pharmacol Exp Ther. 2009;331(2):574–590. doi:10.1124/jpet.109.155994. PMID: 19661377.
6. Verhoest PR, Chapin DS, Corman M, Fonseca K, Harms JF, Hou X, et al. Discovery of a novel class of phosphodiesterase 10A inhibitors and identification of clinical candidate 2-[4-(1-methyl-4-pyridin-4-yl-1H-pyrazol-3-yl)-phenoxymethyl]-quinoline (PF-2545920) for the treatment of schizophrenia. J Med Chem. 2009;52(16):5188–5196. doi:10.1021/jm900521k. PMID: 19630403.
7. Macek TA, McCue M, Dong X, Hanson E, Goldsmith P, Affinito J, Mahableshwarkar AR. A phase 2, randomized, placebo-controlled study of the efficacy and safety of TAK-063 in subjects with an acute exacerbation of schizophrenia. Schizophr Res. 2019;204:289–294. doi:10.1016/j.schres.2018.08.028. PMID: 30190165.
8. Mukai Y, Kost J, Snow-Adami L, Reed J, Taylor T, Kent J, Egan MF. Phase 2b trial of the PDE10A inhibitor MK-8189 in people with an acute episode of schizophrenia. J Clin Psychopharmacol. 2026;46(3):311–319. doi:10.1097/JCP.0000000000002152. PMID: 41724750.
9. Pfizer. Randomized, placebo controlled study of the efficacy and safety of PF-02545920 in subjects with Huntington's disease. ClinicalTrials.gov NCT02197130.
10. Wang H, Liu Y, Hou J, Zheng M, Robinson H, Ke H. Structural insight into substrate specificity of phosphodiesterase 10. Proc Natl Acad Sci USA. 2007;104:5782–5787. doi:10.1073/pnas.0700279104. PMID: 17389385.
11. Andersen OA, Schonfeld DL, Toogood-Johnson I, Felicetti B, Albrecht C, Fryatt T, Whittaker M, Hallett D, Barker J. Cross-linking of protein crystals as an aid in the generation of binary protein-ligand crystal complexes, exemplified by the human PDE10A-papaverine structure. Acta Crystallogr D Biol Crystallogr. 2009;65:872–874. doi:10.1107/S0907444909017855. PMID: 19622871.
12. UniProt Consortium. Q9Y233 · cAMP and cAMP-inhibited cGMP 3',5'-cyclic phosphodiesterase 10A (PDE10A), Homo sapiens. Accessed 2026-12-19 via the pipeline run.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-214-2026-12-19-CORRECTED.json` (corrected run, script `health-papers-agent/dock_hp214_correction.py`, log `hidden_files/dock-HP-214-2026-12-19-corrected.log`) and `hidden_files/dock-HP-214-2026-12-19.json` (invalid pipeline run, log `hidden_files/dock-HP-214-2026-12-19.log`), preserved as audit evidence; no additional data were generated. Target: human PDE10A, UniProt Q9Y233, ChEMBL CHEMBL4409 (pipeline erroneously queried CHEMBL2074, maltase-glucoamylase). Structure: PDB 2OUR (1.45 Å, human PDE10A2 catalytic domain D674A + cAMP CMP A778, centre 4.88, 10.99, 42.58). Compounds: papaverine PubChem CID 4680; MP-10/mardepodect CID 11581936; balipodect CID 46848915; MK-8189 CID 71271414; cAMP CID 6076; ChEMBL leads CHEMBL3746993, CHEMBL3627846, CHEMBL3741573, CHEMBL3695556. Docking protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand.
