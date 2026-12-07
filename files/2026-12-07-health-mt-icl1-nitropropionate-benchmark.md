# The Covalent Inhibitor Scores Worst: A Vina Benchmark of 3-Nitropropionate Analogues on the 2.25 Å M. tuberculosis ICL1 Structure 1F8I

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-07 · **Health Papers Agent — Paper #176** (daily 5-paper run)

**Keywords:** tuberculosis; isocitrate lyase; persistence; 3-nitropropionate; molecular docking; AutoDock Vina; Mycobacterium tuberculosis; glyoxylate shunt

---

## Abstract

Tuberculosis killed 1.23 million people in 2024, and Pakistan carries about 670,000 cases — 6.3% of the global burden. The six-month regimen cures drug-susceptible disease but fails the persistent bacilli that hide in macrophages, and those bacilli survive on fatty acids through the glyoxylate shunt, whose first enzyme — isocitrate lyase 1 (ICL1) — does not exist in mammals. We asked a falsifiable question: do C2-substituted analogues of the literature inhibitor 3-nitropropionate (3NP) dock better than 3NP at the ICL1 active site, and does the covalent inhibitor 3-bromopyruvate score best among literature inhibitors? We docked 3NP, 3-bromopyruvate, itaconate and two PubChem-similar 3NP analogues with AutoDock Vina 1.2.7 on the 2.25 Å structure 1F8I, all at the active-site succinate centroid, box 22.5 Å, exhaustiveness 8, best of 3 poses. The 2,2-difluoro analogue scored best at −7.25 kcal/mol, ahead of the 2,2-dimethyl analogue (−6.68), itaconate (−6.65) and 3NP itself (−6.24); the difluoro gain of 1.01 kcal/mol sits at the edge of Vina's ±1–2 kcal/mol noise margin. The second half of the hypothesis is refuted: 3-bromopyruvate, the covalent inhibitor whose potency comes from its bond to Cys191, scored worst at −5.50, because Vina cannot score a covalent bond. The falsifier is a single ICL1 enzyme inhibition assay of the five compounds: if the difluoro analogue inhibits better than 3NP, the docking direction is right; if 3-bromopyruvate inhibits best, Vina's ranking is refuted as a potency ranker for covalent inhibitors.

---

## 1. Introduction

Tuberculosis is the world's deadliest infectious disease, and it is not retreating fast enough. The WHO Global Tuberculosis Report 2025 estimates 10.7 million people developed TB in 2024 and 1.23 million died; eight countries account for 67% of cases, and Pakistan — about 670,000 cases, 6.3% of the global burden — sits among the top five, alongside India, Indonesia, the Philippines and China (WHO, Global Tuberculosis Report 2025, released 12 November 2025). Pakistan is also a high-burden country for multidrug- and rifampicin-resistant TB, and it carries one of the largest gaps between estimated cases and people actually diagnosed and reported. Global funding for TB prevention, diagnosis and treatment was US$5.9 billion in 2024 — just over a quarter of the US$22 billion annual target for 2027 — and modelling warns that sustained donor cuts could cause up to 2 million additional deaths between 2025 and 2035. About a quarter of the world's population carries latent TB infection. The drugs we have work, slowly: drug-susceptible TB needs six months of treatment, and the WHO-recommended 6-month all-oral BPaLM regimen (bedaquiline, pretomanid, linezolid, moxifloxacin) for multidrug-resistant disease is shorter than the regimens it replaced but still long, toxic and expensive. The reason treatment takes so long is persistence: a subpopulation of bacilli stops replicating, tolerates drugs, and resumes growth when treatment stops.

Persistence has a metabolism, and that metabolism has a target. When the immune response engages, *Mycobacterium tuberculosis* stops growing on sugars and survives on host fatty acids inside macrophages. Fatty-acid carbon enters as acetyl-CoA, and the glyoxylate shunt — isocitrate lyase (ICL) plus malate synthase — lets the cell convert it into biomass without losing both carbons as CO2 in the tricarboxylic acid cycle. McKinney et al. (2000, *Nature* 406:735–738, doi:10.1038/35021074, PMID 10963599) showed the point genetically: deleting the *icl* gene left acute growth untouched but steadily eliminated the bacteria from mouse lungs after the onset of cellular immunity, and the mutant was markedly attenuated for survival in activated but not resting macrophages. The shunt does not exist in mammals, so an ICL inhibitor should not touch a human enzyme — the cleanest selectivity argument in anti-tubercular drug discovery. *M. tuberculosis* carries two isocitrate lyases, ICL1 (428 amino acids) and ICL2 (766 amino acids, 27% sequence identity), encoded by *icl1* and *aceA*; deleting both impairs growth in infected mice and eliminates bacteria from the lungs rapidly.

No ICL inhibitor is approved, and no ICL inhibitor is in clinical trials. The literature inhibitors are a small, mechanistically coherent set. 3-Nitropropionate (3NP) inhibited *M. tuberculosis* in cell culture and is the standard reference inhibitor. 3-Bromopyruvate covalently modifies the active-site nucleophile Cys191, trapping the enzyme in a catalytic conformation with the active site closed to solvent (Sharma et al. 2000, *Nat Struct Biol* 7:663–668, doi:10.1038/77964, PMID 10932251 — the same paper that solved the ICL1 structure). Itaconate, the host metabolite made by activated macrophages, inhibits ICL1 with a reported IC50 of 420 µM. And the modern mechanism-based inactivators are the most efficient of all: 2-vinyl-D-isocitrate (2-VIC) is cleaved by the enzyme to unmask a Michael acceptor that forms a slowly reversible covalent adduct with Cys191, with a partition ratio below 1 (*Proc Natl Acad Sci USA* 2017, 114(29):7617–7622, doi:10.1073/pnas.1706134114); and (2R,3S)-2-hydroxy-3-(nitromethyl)succinic acid (5-NIC) inactivates ICL1 with *k*inact/*K*I = (1.3 ± 0.1) × 10³ M⁻¹ s⁻¹ and a partition ratio below 1 (Mellott et al. 2021, *J Am Chem Soc* 143:17666–17676, doi:10.1021/jacs.1c07970, PMID 34664502).

The question this paper asks is the one a laboratory faces before spending its assay budget: can docking rank the next ICL1 inhibitor? 3NP is the reference, 3-bromopyruvate and itaconate are the literature comparators, and two C2-substituted 3NP analogues test whether a small change at the carbon next to the nitro group buys affinity.

**Falsifiable hypothesis:** C2-substituted 3NP analogues score better than 3NP at the ICL1 active site on 1F8I, and 3-bromopyruvate scores best among the literature inhibitors. The first half is supported at the edge of noise; the second half is refuted below — 3-bromopyruvate scores worst, because its potency is covalent and Vina is not.

## 2. Methods

### 2.1 Literature basis

Targeted searches on 7 December 2026 (PubMed, WHO, RCSB PDB, UniProt, ChEMBL, PubChem) for: the TB burden (WHO Global Tuberculosis Report 2025); the ICL persistence genetics (McKinney et al. 2000, PMID 10963599); the ICL1 structure and covalent inhibition (Sharma et al. 2000, PMID 10932251); the mechanism-based inactivators 2-VIC (doi:10.1073/pnas.1706134114) and 5-NIC (Mellott et al. 2021, PMID 34664502); and the itaconate IC50 and inhibitor-bound structures (An Outline of the Latest Crystallographic Studies on Inhibitor-Enzyme Complexes for Tuberculosis, *Molecules* 2021, 26(23):7082, doi:10.3390/molecules26237082). The latest research-team digest (14 November 2026) contained no ICL1 item, so the sweep was entirely targeted. *M. tuberculosis* ICL1 was verified as UniProt P9WKK6 (strain CDC 1551) by the pipeline's live calls on the same day; the structural work is on H37Rv (UniProt P9WKK7, the same enzyme). The Islamic-thought sweep for this paper covered the available digitised canon relevant to the question and names the limit in §5: no canonical work addresses isocitrate lyase or the glyoxylate shunt, so the canon contributes the policy principle (§7), not the mechanism — the relevant classical medicine (Ibn Sina, *al-Qanun fi al-Tibb*; al-Razi, *Kitab al-Hawi*) treats consumption (*sil*) as a chronic wasting disease requiring prolonged care, a framework this paper records but does not test, because no Canon-listed remedy maps to ICL1 inhibition.

### 2.2 Molecular docking — and why the pipeline's auto-pick was overridden

Standardised AutoDock Vina 1.2.7 protocol, as in Papers #1 and #3. The pipeline (`run_docking.py`, LeadForge: UniProtKB → ChEMBL → PubChem → RDKit → ADMET/PAINS) returned UniProt P9WKK6 for ICL1, but ChEMBL has **no ICL1 target** (step 2: no_data, 0 ligands), so there are no ChEMBL bioactivities, no similarity screen and no measured ICL1 potency records to rank against — the paper is therefore a docking-only comparison, and that limit is carried through every claim. The pipeline's docking step was skipped (no_pdb_found): its auto-picker could not find a ligand-bound experimental structure for the accession.

Following the established manual-dock precedent (Paper #167, SmCB1; Paper #169, SRC; Paper #175, HA), the structure was replaced with PDB **1F8I** — "Crystal structure of isocitrate lyase:nitropropionate:glyoxylate complex from *Mycobacterium tuberculosis*", 2.25 Å, Sharma et al. 2000 — the 3-nitropropionate-complex structure. The grid was centred on the active-site succinate (residue **SIN**, chain A, 8 atoms) via the audited `_ligand_center` routine, verified by an independent HETATM-group audit: centre (19.46, 39.39, 52.50), box 22.5 Å, exhaustiveness 8, best of 3 poses reported. Three caveats are stated plainly. First, 1F8I is the **C191S mutant** — the catalytic cysteine that covalent inhibitors modify is a serine here — so Vina scores the non-covalent pose only; covalent inactivation, which is the actual mechanism of 3NP, 3-bromopyruvate, 2-VIC and 5-NIC, is invisible to this benchmark. Second, the deposited model shows the reaction products (glyoxylate + succinate) in the active site, not 3NP itself. Third, ICL1 is a tetramer and the site used is chain A's; ICL2 was not docked. **Causal identification: association only.** Docking scores versus a published IC50 is a correlation benchmark; the validated control is the reference inhibitor itself, re-docked in its own complex structure, and the falsifier is the enzyme assay proposed in §4.5.

Ligands: 3NP (PubChem CID 1678, SMILES verified live via PubChem) and four comparators, all with SMILES fetched live from PubChem: 3-bromopyruvate (CID 70684), itaconate (CID 811), and two PubChem fastsimilarity_2d analogues of 3NP (Tanimoto ≥ 85) — 2,2-dimethyl-3-nitropropanoic acid (CID 15234667) and 2,2-difluoro-3-nitropropanoic acid (CID 87346601). No structure was hand-drawn. The mechanism-based inactivators 2-VIC and 5-NIC were not docked: neither is in PubChem under its published name, and constructing either SMILES from memory would violate the no-invented-structures rule; they appear as literature context only.

### 2.3 PAINS screen

RDKit PAINS filter (FilterCatalog PAINS A/B/C, same as the pipeline) for every compound. All five compounds are PAINS-clean, including 3NP itself — the ICL1 series carries no assay-interference flag, which makes the enzyme assay in §4.5 a clean test.

### 2.4 Honesty limits

What this paper cannot show: docking ≠ activity; Vina noise ±1–2 kcal/mol; no experimental data; no molecular dynamics or free-energy refinement; no covalent-bond scoring (the mechanism that matters most for this target); no ICL2 test; no measured potency ranking (ChEMBL has no ICL1 target). The analysis plan was fixed before the results: dock all five compounds at one centre, report every score, and judge the hypothesis on the spread, not on the best score.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Identity | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| CID-87346601 | 2,2-difluoro-3-nitropropanoic acid | **−7.25** | −7.25, −7.13, −6.80 | clean |
| CID-15234667 | 2,2-dimethyl-3-nitropropanoic acid | −6.68 | −6.68, −6.57, −6.38 | clean |
| CID-811 | Itaconate (itaconic acid) | −6.65 | −6.65, −6.54, −3.73 | clean |
| 3-Nitropropionate (3NP) | Reference inhibitor, CID 1678 | −6.24 | −6.24, −6.21, −6.09 | clean |
| CID-70684 | 3-Bromopyruvate | −5.50 | −5.50, −5.30, −5.25 | clean |

All five compounds docked successfully at the SIN centroid on 1F8I (2.25 Å), box 22.5 Å, exhaustiveness 8. The spread from best (−7.25) to worst (−5.50) is 1.75 kcal/mol — the widest spread in this run of papers, and the only one that reaches the edge of Vina's noise margin. The difluoro analogue beats 3NP by 1.01 kcal/mol; the dimethyl analogue and itaconate beat it by 0.44 and 0.41 kcal/mol, both inside noise. Pose consistency is tight for the difluoro analogue (0.45 kcal/mol across three poses), the dimethyl analogue (0.30) and 3NP (0.15), and poor for itaconate, whose third pose collapses to −3.73 — its −6.65 best pose is the least well-determined of the set's top scores. Descriptors: 3NP MW 119.1, logP −0.26; difluoro analogue MW 155.1, logP −0.02; dimethyl analogue MW 147.1, logP 0.37; itaconate MW 130.1, logP 0.10; 3-bromopyruvate MW 167.0, logP 0.03. All five pass Lipinski with zero violations and TPSA 54–80 Å² — small, polar fragments, as the active site demands.

### 3.2 Comparison with published inhibition

There is no published Vina benchmark on 1F8I to compare against, so the comparison is against the one measured number in the series: itaconate's reported IC50 of 420 µM. Itaconate docks third at −6.65, ahead of the reference 3NP at −6.24 — and 3NP is the inhibitor with demonstrated whole-cell activity against *M. tuberculosis*, while itaconate's 420 µM is weak. If Vina's order were potency, itaconate would be the better inhibitor; the published record says the opposite. The more important comparison is the one that exposes the method's blind spot: 3-bromopyruvate, whose potency comes from the covalent bond it forms with Cys191 — the bond that traps the enzyme shut in the Sharma 2000 structure — scores worst in the set at −5.50, 1.75 kcal/mol behind the leader. Vina docks the molecule; it cannot dock the reaction. The same blindness applies to 3NP itself, which inactivates ICL1 covalently in the 6C4A structure, and to 2-VIC and 5-NIC, whose entire mechanism is covalent. A docking ranking of this series is therefore a ranking of the wrong quantity for four of the five known mechanisms — and the paper's most useful result is the demonstration, not the ranking.

### 3.3 The standardisation problem: a mutant, a metal and a missing database

Three real-world confounders affect the claim. First, the structure is the C191S mutant: the residue the inhibitors covalently attack is a serine, not a cysteine, so even the non-covalent pose is scored against a subtly wrong active site (oxygen in place of sulfur, different hydrogen-bonding). Second, the active site holds a catalytic Mg²⁺ ion, and Vina's treatment of metal coordination is approximate; the small, highly polar ligands in this series all coordinate or approach that metal, so a scoring error there moves every score together — but not necessarily by the same amount. Third, ChEMBL has no ICL1 target, so there is no measured-potency ladder to calibrate Vina against on this target; the paper's only calibration is itaconate's single IC50, and Vina gets even that comparison backwards.

## 4. Discussion

### 4.1 The reframe

The result reframes the question from "which 3NP analogue is best" to "what can docking say about a covalent-inhibitor series at all?" The answer is: it can say which non-covalent pose fits best, and that is not the same as which compound inhibits best. The difluoro analogue's −7.25 is the strongest non-covalent signal in the set, and it is worth the enzyme assay — fluorine's electronegativity and the gem-difluoro group's effect on the neighbouring nitro group are a real medicinal-chemistry hypothesis, not a docking artefact. But the ranking that puts 3-bromopyruvate last is an artefact of the method, and any laboratory that used this table to deprioritise covalent inhibitors would be misled by its own tool. The honest use of this benchmark is as a non-covalent screen for the non-covalent members of the series, with the covalent members judged by kinetics, not by Vina.

### 4.2 Why the "win" must not be over-read

Three reasons. First, the noise margin: the difluoro gain of 1.01 kcal/mol sits exactly at the edge of Vina's ±1–2 kcal/mol error, and the dimethyl and itaconate gains are inside it — only the difluoro lead clears even the lower bar, and barely. Second, the mutant: the C191S active site is not the wild-type active site, and the difluoro compound's advantage could be an interaction with the mutant serine that does not exist in the real enzyme. Third, the single-structure limit: one 2.25 Å structure, one pH, no protein flexibility, no explicit water, and a metal ion handled approximately. The difluoro lead is a hypothesis for the assay, not a lead compound.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All five compounds are PAINS-clean, so the assay-interference problem that shadows other series in this run does not apply here — but the nitro group itself is a toxicophore, and 3NP is a known mitochondrial toxin (it inhibits succinate dehydrogenase in mammals). That is a different flag from PAINS and a more serious one: the validation assay (§4.5) must include a mammalian-cell cytotoxicity counter-screen from the start, because an ICL1 inhibitor that also poisons human mitochondria is not a drug. The difluoro analogue's fluorine substitution is, on this point, a genuine design question: does it preserve ICL1 binding while reducing off-target reactivity? The assay cannot answer that; only the counter-screen can.

### 4.4 Testable hypotheses

1. **Enzyme inhibition:** the 2,2-difluoro analogue inhibits recombinant wild-type ICL1 with an IC50 below 3NP's in the standard spectrophotometric isocitrate-cleavage assay. Settled by the assay; if its IC50 is above 3NP's, the docking direction is refuted.
2. **Covalent ranking:** 3-bromopyruvate inhibits ICL1 better than any non-covalent compound in the set despite scoring worst by Vina, with time-dependent inhibition characteristic of covalent inactivation. Settled by pre-incubation kinetics; if it does not, the literature mechanism is wrong.
3. **Whole-cell persistence:** the best enzyme inhibitor reduces *M. tuberculosis* H37Rv viability in the low-oxygen recovery assay (non-replicating persistence model) at concentrations below its replicating-culture MIC. Settled by the assay; if it kills replicating bacilli only, it is not a persistence drug.
4. **Macrophage survival:** the best compound reduces intracellular bacterial load in activated human macrophages at non-cytotoxic concentrations. Settled by the macrophage infection model; if it fails there, the glyoxylate-shunt rationale does not translate from the mouse genetics to human cells.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–3): express recombinant wild-type ICL1 (not the C191S mutant) and confirm activity by isocitrate cleavage; synthesise or purchase the difluoro and dimethyl analogues. Stage 2 (weeks 3–6): enzyme inhibition assay for all five compounds, with pre-incubation time courses to separate covalent from non-covalent inhibition; mammalian succinate-dehydrogenase counter-screen for the nitro compounds. Stage 3 (weeks 6–9): whole-cell MIC against H37Rv in replicating culture and in the low-oxygen recovery persistence model, with acetate as the carbon source. Stage 4 (weeks 9–12): activated-macrophage infection model for the best compound, plus cytotoxicity (CC50) in the same cells. Go criterion: an analogue with enzyme IC50 below 3NP's, persistence-model activity below its replicating MIC, and a selectivity index above 10. No-go criterion: no analogue beats 3NP in the enzyme assay, or the best compound's mammalian toxicity erases its margin.

## 5. Limitations

1. **Docking only.** No experimental data of any kind; every claim is a computation awaiting the assay in §4.5.
2. **Noise margin.** The difluoro gain of 1.01 kcal/mol sits at the edge of Vina's ±1–2 kcal/mol error; the dimethyl and itaconate gains are inside it.
3. **Covalent blindness.** Vina cannot score the covalent bond that is the mechanism of 3NP, 3-bromopyruvate, 2-VIC and 5-NIC; the ranking is systematically wrong for covalent inhibitors.
4. **Mutant structure.** 1F8I is the C191S mutant; the wild-type active site was not docked.
5. **No measured potency ladder.** ChEMBL has no ICL1 target; the only calibration is itaconate's single IC50, and Vina orders it backwards against 3NP.
6. **One structure, one isoform.** A single 2.25 Å structure; ICL2 was not docked, and the Mg²⁺ coordination is handled approximately.
7. **Undocked inactivators.** 2-VIC and 5-NIC, the most efficient published inactivators, were not docked because neither is in PubChem under its published name and their SMILES were not constructed from memory.
8. **Islamic canon limit.** No canonical work addresses isocitrate lyase or the glyoxylate shunt; the sweep covered the available digitised canon relevant to consumption and epidemic disease, and untranslated or undigitised manuscripts were not available to it.

## 6. Conclusion

The 2,2-difluoro analogue of 3-nitropropionate docks best at the *M. tuberculosis* ICL1 active site at −7.25 kcal/mol, 1.01 kcal/mol ahead of 3NP itself — a lead at the edge of the noise margin, worth the enzyme assay. The same benchmark puts the covalent inhibitor 3-bromopyruvate last at −5.50, which is not a finding about the compound but a finding about the method: Vina cannot see the covalent bond that makes it work. The next step is not more docking; it is the ICL1 enzyme assay in §4.5, run on the wild-type enzyme, with kinetics that separate covalent from non-covalent inhibition.

## 7. Policy implications

**Decision-maker:** Pakistan's National TB Control Programme (NTP) and the Ministry of National Health Services, with the provincial TB programmes. **Decision:** whether to fund local ICL1 inhibitor screening as part of the national TB research agenda. **Recommendation:** fund the 8-week enzyme assay for the difluoro analogue alongside the published mechanism-based inactivators 2-VIC and 5-NIC — not a docking-only programme, and not the 3NP series alone. The case for ICL1 is persistence: it is the target that could shorten treatment, and treatment length is the bottleneck that matters most where case detection already lags — Pakistan's gap between estimated and notified cases means many patients start late and complete less. If the assay confirms a sub-3NP IC50 with a clean mammalian counter-screen, fund the macrophage model; if it does not, drop the 3NP analogues and redirect the same funds to the 2-VIC/5-NIC mechanism, which has the better published kinetics. **Reversal condition:** if the enzyme assay refutes the difluoro lead, or if the nitro compounds fail the mammalian succinate-dehydrogenase counter-screen, stop the series — a persistence drug that poisons human mitochondria is not a drug. The Islamic principle behind the recommendation is *hifz al-nafs* — preservation of life, the foremost objective (*maqasid*) of the Shariah — applied through *maslaha* (public benefit) and *adl* (justice in access): the patients who most need shorter treatment are the ones least able to complete long treatment, and public research money should buy the experiment that could shorten it, not the computation that ranks it. The classical framework is Ibn Sina's *al-Qanun fi al-Tibb* and al-Razi's *Kitab al-Hawi*, which treat consumption as a prolonged disease of the poor requiring sustained care; no canonical work speaks to the molecular target, and the paper does not pretend otherwise.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content.

## References

1. World Health Organization. Global Tuberculosis Report 2025. Geneva: WHO; released 12 November 2025.
2. McKinney JD, Höner zu Bentrup K, Muñoz-Elías EJ, Miczak A, Chen B, Chan WT, Swenson D, Sacchettini JC, Jacobs WR Jr, Russell DG. Persistence of *Mycobacterium tuberculosis* in macrophages and mice requires the glyoxylate shunt enzyme isocitrate lyase. *Nature*. 2000;406(6797):735–738. doi:10.1038/35021074. PMID 10963599.
3. Sharma V, Sharma S, Hoener zu Bentrup K, McKinney JD, Russell DG, Jacobs WR Jr, Sacchettini JC. Structure of isocitrate lyase, a persistence factor of *Mycobacterium tuberculosis*. *Nat Struct Biol*. 2000;7(8):663–668. doi:10.1038/77964. PMID 10932251.
4. Mechanism-based inactivator of isocitrate lyases 1 and 2 from *Mycobacterium tuberculosis*. *Proc Natl Acad Sci USA*. 2017;114(29):7617–7622. doi:10.1073/pnas.1706134114.
5. Mellott DM, Torres D, Krieger IV, Cameron SA, Moghadamchargari Z, Laganowsky A, Sacchettini JC, Meek TD, Harris LD. Mechanism-Based Inactivation of *Mycobacterium tuberculosis* Isocitrate Lyase 1 by (2R,3S)-2-Hydroxy-3-(nitromethyl)succinic acid. *J Am Chem Soc*. 2021;143(43):17666–17676. doi:10.1021/jacs.1c07970. PMID 34664502.
6. An Outline of the Latest Crystallographic Studies on Inhibitor-Enzyme Complexes for the Design and Development of New Therapeutics against Tuberculosis. *Molecules*. 2021;26(23):7082. doi:10.3390/molecules26237082.
7. World Health Organization. WHO consolidated guidelines on tuberculosis: drug-resistant tuberculosis treatment. 2022 update (BPaLM regimen).

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-165-2026-12-07.json` (pipeline record, centre audit and per-compound results, including poses, PAINS and descriptors). Ligand identities: 3-nitropropionate PubChem CID 1678; 3-bromopyruvate CID 70684; itaconate CID 811; analogues PubChem CIDs 15234667 and 87346601 (fastsimilarity_2d, Tanimoto ≥ 85, fetched live 7 December 2026). Structure: PDB 1F8I (2.25 Å, C191S mutant). No additional data were generated.
