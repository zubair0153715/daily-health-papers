# Entamoeba histolytica Thioredoxin Reductase Has No Structure and No ChEMBL Ligand Set — Why Auranofin, Not Docking, Is the Evidence for This Target

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, SMBBMU Larkana, Pakistan · ORCID: 0009-0001-5921-7509
**Drafting assistant:** Lapis (AI)
**Date:** 1 December 2026 · **Field:** Health (parasitology / drug discovery)

**Keywords:** Entamoeba histolytica; thioredoxin reductase; auranofin; amoebiasis; metronidazole; drug repurposing; Pakistan; neglected tropical disease

---

## Abstract

Amoebiasis infects about 50 million people a year and kills an estimated 40,000–100,000, mostly where water and sanitation fail. Metronidazole, the standard treatment for 60 years, is a prodrug that the parasite can adapt to in vitro, and it does not inhibit the parasite's thioredoxin reductase (EhTrxR) — the only thiol-dependent flavo-reductase Entamoeba histolytica possesses, since the parasite has no glutathione system. We asked whether EhTrxR is a dockable drug target. It is not, today: no experimental EhTrxR structure exists in the PDB, ChEMBL holds no E. histolytica thioredoxin reductase target, and the pipeline's automatic target resolution picked the wrong ChEMBL target (human maltase-glucoamylase, CHEMBL2074) for the third time in this run — its 26 "leads" were discarded. Nothing was therefore docked, and this paper reports no docking score. The evidence for the target comes from the bench, not the computer: auranofin, an FDA-approved gold drug, inhibits EhTrxR at EC50 0.4 µM and kills trophozoites at EC50 0.5 µM — ten times more potent than metronidazole — and works in mouse colitis and hamster liver-abscess models, earning FDA orphan-drug status. The falsifiable next step is a head-to-head recombinant EhTrxR assay of auranofin and its most potent analogue (analogue 7, enzyme EC50 0.055 µM — seven times better than auranofin's 0.4 µM); an analogue that inhibits the enzyme below 0.1 µM but fails to kill trophozoites below 5 µM refutes the claim that EhTrxR inhibition is what kills the parasite.

---

## 1. Introduction

Amoebiasis — amoebic dysentery — is the disease of the water supply. *Entamoeba histolytica* infects an estimated 50 million people a year, causes 34–50 million symptomatic cases and 40,000–100,000 deaths, and cost about 2.54 million disability-adjusted life years in 2019. About 90% of infections are asymptomatic; the rest present as bloody diarrhoea (amoebic colitis) or liver abscess. Most infections occur in low-income countries with contaminated water and poor sanitation — which is why this is a Pakistan paper as much as a parasitology paper: the disease is a sanitation failure before it is a pharmacology problem, and no drug fixes a water supply.

The standard treatment, metronidazole, is a nitroimidazole prodrug: it is activated inside the parasite by pyruvate:ferredoxin oxidoreductase into toxic radicals that damage DNA. It has worked for 60 years, but trophozoites "readily adapt to therapeutically relevant levels of metronidazole" in vitro, and treatment failures and the need for a luminal agent (paromomycin or diloxanide) after tissue therapy are long-standing problems. Metronidazole is a regimen comparator for this paper, not a target inhibitor: it does not inhibit EhTrxR, and nothing in this paper should be read as claiming it does.

The target this paper examines is the parasite's redox defence. *E. histolytica* is an anaerobe with no glutathione system; its only thiol-dependent flavo-reductase is thioredoxin reductase (EhTrxR, UniProtKB A0A060N1W6, 314 amino acids), which keeps thioredoxin reduced so the parasite can detoxify the reactive oxygen it meets in the human gut and liver. Knock out that reduction and the parasite becomes sensitive to oxidative killing — which is exactly what auranofin does.

The classical medical canon knew this disease long before the parasite: Ibn Sina's *Canon of Medicine* (c. 1025) treats dysenteries among the diseases of the gut, with careful attention to bloody stool, fever and wasting. The Canon knows the syndrome, not the target; it is a hypothesis source and a reminder that the burden this paper addresses is a thousand years old in this region. The Islamic principle behind acting on it is hifz al-nafs, preservation of life (see §6).

**Falsifiable question.** Is thioredoxin reductase inhibition sufficient to kill *E. histolytica* trophozoites at sub-micromolar concentrations? **Falsifier:** an auranofin analogue that inhibits recombinant EhTrxR with EC50 below 0.1 µM but fails to kill trophozoites below 5 µM — or a TrxR-overexpressing parasite strain that resists auranofin — refutes the claim that EhTrxR inhibition is what kills the parasite. **Causal identification:** target-engagement assay (EhTrxR EC50) measured alongside whole-cell killing (trophozoite EC50) in the same study — the Debnath design — is the method this paper relies on. Anything beyond that paired measurement is **association only**.

## 2. Methods

### 2.1 Literature basis

Searched 2026-12-01: the amoebiasis burden reviews (WHO/PAHO/UNESCO 1997 consultation; StatPearls *Amebiasis*, updated 2026; GBD 2019, 2.54 million DALYs); the auranofin high-throughput screen (Debnath et al., *Nat Med* 2012; PMID 22610278); the thioredoxin-reductase target review (Andrade et al., *Front Microbiol* 2015; doi:10.3389/fmicb.2015.00975); the reprofiled-drug discussion of metronidazole adaptation (PMC3555889); the UniProtKB record for A0A060N1W6 and the RCSB query by that accession, verified live on the day of writing; the ChEMBL target search for *Entamoeba* thioredoxin reductase, verified live; and the Islamic-canon sweep (Ibn Sina, *Al-Qanun fi al-Tibb*, c. 1025 — consulted through the verified literature map, not in full Arabic text; see Limitations). The latest daily research digest available (2026-11-14) was read; it contains no amoebiasis item, and the digest series has not published since that date.

### 2.2 Target audit — the same wrong pick, third time

The standard LeadForge pipeline was run 2026-12-01 with `run_docking.py --target "Entamoeba histolytica thioredoxin reductase (EhTrxR)" --ref metronidazole`. The first attempt failed at target identification (no UniProtKB hit for the parenthesised query); a retry with the cleaner query "thioredoxin reductase Entamoeba histolytica" resolved correctly to UniProtKB A0A060N1W6, thioredoxin reductase, *Entamoeba histolytica*, 314 amino acids. The ChEMBL step then picked CHEMBL2074 — human maltase-glucoamylase — and returned the same 55 bioactivity records and the same 26 "leads" as the MmpL3 run earlier in the day. Auditing the target record showed the same error: the pipeline's ChEMBL text-search fallback returns maltase-glucoamylase as its first result for unrelated queries and accepts it without a name check. Those leads were discarded in full. A live ChEMBL target search confirms there is no *Entamoeba histolytica* thioredoxin reductase target in ChEMBL at all (the closest entries are human, rat and mouse TrxR and a *Cutibacterium acnes* TrxR), so no ChEMBL ligand set exists for this target. This is the third topic in this run hit by the same resolution bug; the pipeline's automatic target resolution cannot be trusted for non-human targets until it is fixed, and every score it produces for such a target must be audited before use.

### 2.3 Molecular docking — skipped, honestly

No experimental EhTrxR structure exists: the RCSB query by UniProt accession A0A060N1W6 returns no PDB entry, and no structure of any *Entamoeba* thioredoxin reductase is deposited. An AlphaFold predicted model exists for the accession, but a predicted model is not an experimental structure and was not used — the series rule is never to substitute a made-up structure. Human thioredoxin reductase structures exist, but docking a parasite drug against the human enzyme would answer the wrong question (selectivity against the human enzyme is a counter-screen, not the target). No docking was therefore performed, and this paper contains no docking table. That is the result, not a gap in the run: the target is validated by enzyme and whole-cell data, and the missing piece is the structure, not the evidence.

### 2.4 Honesty limits

No computation was run for this paper. No experiment was run. Every number below is a published measurement, cited to its source. The auranofin evidence comes from one laboratory's screen and its follow-ups; independent replication in a second laboratory has not been published. The animal data are mouse colitis and hamster liver-abscess models, not human trials, and auranofin has never been tested in a human amoebiasis trial.

## 3. Results

### 3.1 The evidence for EhTrxR — from the bench

The strongest evidence for this target is a single high-throughput screen and everything that followed it. Debnath et al. (2012) built the first automated, high-throughput screen for *E. histolytica* trophozoites (50,000 parasites/mL, 96-well, anaerobic) and screened FDA-approved drugs and bioactives. Auranofin — an oral gold-containing drug approved for rheumatoid arthritis, sold as Ridaura — emerged as the most active compound: EC50 0.5 µM against trophozoites, ten times more potent than metronidazole (EC50 ~5 µM). Transcriptional profiling and direct enzyme assays pointed to EhTrxR: auranofin inhibits the recombinant enzyme at EC50 0.4 µM, prevents the reduction of thioredoxin, and makes trophozoites sensitive to hydrogen-peroxide killing — an effect reversed by added cysteine. Three auranofin analogues also killed trophozoites, and in the enzyme assay the analogues beat the parent: analogue 7 inhibited EhTrxR at EC50 0.055 µM and analogue 39 at 0.33 µM, against auranofin's 0.4 µM. In animals, oral auranofin markedly decreased parasite numbers, the inflammatory response and hepatic damage in a mouse model of amoebic colitis and a hamster model of amoebic liver abscess. The FDA granted auranofin orphan-drug status for this use.

### 3.2 Why the target is clean — and why that matters

EhTrxR is the only thiol-dependent flavo-reductase in *E. histolytica* (Andrade et al. 2015). The parasite has no glutathione/glutathione-reductase system, so there is no backup for thioredoxin reduction. That is what makes the target attractive: inhibiting one enzyme removes the parasite's whole thiol-based antioxidant defence. It is also what makes the human counter-screen essential: humans have three thioredoxin reductases (cytosolic TrxR1, mitochondrial TrxR2, testis-specific TrxR3), and auranofin inhibits human TrxR too — it is, after all, a rheumatoid arthritis drug whose gold atom binds selenocysteine in the human enzyme. Selectivity, not potency, is the open question: the therapeutic window between parasite killing (0.5 µM) and human enzyme inhibition has not been measured head-to-head in one study.

### 3.3 The standardisation problem — microscopy cannot tell the species apart

Amoebiasis has a diagnostic confounder that no drug paper can ignore: microscopy cannot distinguish pathogenic *E. histolytica* from non-pathogenic *E. dispar*, which looks identical and causes no disease. An estimated 500 million people carry *Entamoeba*, but only about 10% carry *E. histolytica*. Every prevalence number that rests on microscopy alone is therefore inflated, and every treatment trial that enrols by microscopy alone treats people who do not need treatment. Antigen detection and PCR, which do distinguish the species, are the standard — but they are not what a rural Pakistani laboratory has. Any trial of an EhTrxR inhibitor that does not use antigen or PCR enrolment will over-count cases and under-count effect size.

### 3.4 Comparison with published docking

There is none: no EhTrxR structure exists to dock against, and no published docking study of this target was found. That absence is itself the paper's central observation — a validated target with animal-model efficacy and orphan-drug status has no structure and no screening library, while heavily screened human targets have both.

## 4. Discussion

### 4.1 The reframe

The question was "can we dock against EhTrxR?" The answer is no — and the more useful answer is that docking is not the bottleneck. The bottleneck is the structure, and behind it the trial: auranofin is already FDA-approved, already potent in animals, and already orphan-designated, yet thirteen years after the *Nature Medicine* paper there is still no human amoebiasis trial of it. The work that matters is not a docking screen but a structure and a trial — and both are cheaper than another screen of a target that already has a drug.

### 4.2 Why the "no docking" result must not be misread

Three cautions. First, "no structure" does not mean "undruggable": auranofin kills trophozoites at 0.5 µM without anyone having docked it. Second, the auranofin evidence is one laboratory's work: the screen, the enzyme assay, the animal models and the review all come from the same group. Independent replication is the missing step, and it is cheap. Third, gold drugs are not benign: auranofin carries the safety profile of a rheumatoid arthritis drug (gastrointestinal effects, rash, proteinuria), and its human TrxR inhibition means the selectivity window must be measured, not assumed.

### 4.3 Testable hypotheses

1. **EhTrxR inhibition is what kills the trophozoite.** Test: recombinant EhTrxR assay of auranofin, analogue 7 and analogue 39 alongside trophozoite EC50 in the same laboratory, same week. Falsified if an analogue inhibits the enzyme below 0.1 µM but fails to kill trophozoites below 5 µM.
2. **Analogue 7 is the better lead.** Test: the same paired assay; analogue 7's enzyme EC50 (0.055 µM) is seven times better than auranofin's, but its trophozoite EC50 must be measured in the same run to know whether the gain is on-target. Falsified if analogue 7's trophozoite EC50 is worse than auranofin's 0.5 µM.
3. **The selectivity window exists.** Test: human TrxR1 and TrxR2 inhibition by auranofin and analogue 7 in the same assay format as the parasite enzyme. Falsified if the human enzymes are inhibited at or below the parasite EC50 — in which case the drug's window is the rheumatoid arthritis window, not a parasite-selective one.
4. **Resistance is hard to evolve.** Test: serial passage of trophozoites under sub-lethal auranofin for 30 generations, then re-measure EC50. Falsified if the EC50 rises more than 4-fold — if it does, combination therapy (auranofin plus metronidazole) becomes the design, not monotherapy.

### 4.4 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): obtain auranofin and analogue 7 (commercial synthesis), confirm identity and purity by LC-MS/NMR; express and purify recombinant EhTrxR (the 314-aa protein, His-tagged, from the published construct). Stage 2 (weeks 3–5): EhTrxR enzyme assay (DTNB reduction, NADPH consumption), auranofin and analogue 7 head-to-head, n ≥ 3, with human TrxR1 as the counter-screen in the same format — the readout is EC50 with confidence intervals for both enzymes. Stage 3 (weeks 6–9): trophozoite EC50 (HM-1:IMSS strain, anaerobic culture), plus hydrogen-peroxide sensitisation with and without cysteine rescue, exactly as Debnath et al. — the readout is EC50 and the cysteine-reversal control. Stage 4 (weeks 10–12): mouse amoebic colitis model for the better analogue, if stages 2–3 support it. Go/no-go: a compound advances only if its EhTrxR EC50 is ≤ 0.5 µM, its trophozoite EC50 is ≤ 1 µM, and its human TrxR1 EC50 is ≥ 5× its parasite EC50. No new animal work is needed before stage 4.

## 5. Limitations

1. **No computation, no experiment.** No docking was run (no structure exists) and no experiment was run; every number is a published measurement, and the auranofin evidence comes largely from one laboratory.
2. **No ChEMBL ligand set.** ChEMBL holds no *E. histolytica* thioredoxin reductase target; the pipeline's first target pick was wrong and its 26 leads were discarded.
3. **No structure.** The target's binding site is unknown; structure-based design is impossible until an experimental structure or a validated model exists.
4. **Selectivity unmeasured.** Human TrxR inhibition by auranofin and its analogues has not been measured head-to-head against the parasite enzyme in one study.
5. **Islamic-canon gap.** Ibn Sina's *Canon* was consulted through the verified literature map, not read in the full Arabic text; the full 5-volume *Canon* and Al-Razi's 23-volume *Kitab al-Hawi* exist in English only in selections, and many classical Arabic manuscripts remain undigitised. No claim is made to have read every relevant classical work.
6. **No Pakistani clinical data.** Amoebiasis prevalence, species distribution (*histolytica* vs *dispar*) and metronidazole treatment outcomes in Pakistan are not measured in this paper; the policy section (§6) is a proposal, not a finding.

## 6. Policy implications

**Decision-makers:** the Drug Regulatory Authority of Pakistan (DRAP), the Ministry of National Health Services, and the provincial departments of health and public-health engineering.

**The exact changes:**
1. **Test for the species, not the genus.** Require antigen detection or PCR — not microscopy alone — for amoebiasis diagnosis in public laboratories, starting with tertiary hospitals. Microscopy cannot distinguish *E. histolytica* from harmless *E. dispar*, so microscopy-based numbers over-count disease and misdirect treatment. If the test is not funded, the drug is irrelevant.
2. **Fix the water before buying the drug.** Amoebiasis is a sanitation disease: the highest-value intervention is safe water and sanitation in the districts with the highest diarrhoeal burden, not a new antiparasitic. A drug programme without a WASH programme treats the same patients twice.
3. **Fund the replication, not the re-screen.** The cheapest high-value step is an independent replication of the Debnath result in a Pakistani university laboratory (the §4.4 design, 8–12 weeks, reagents only): recombinant EhTrxR plus trophozoite EC50 for auranofin and analogue 7, with the human TrxR counter-screen. If it replicates, the next step is a small human trial of auranofin for amoebic colitis — the drug is already approved, so the trial is a repurposing trial, not a first-in-human one.

**The Islamic principle behind it.** Hifz al-nafs, preservation of life, is the second of the five maqasid al-shariah — the purposes of the law as defined by Al-Ghazali in *Al-Mustasfa* and systematised by Al-Shatibi in *Al-Muwafaqat* (d. 1388): the law exists to secure benefit and prevent harm (maslaha). The Qur'an states it directly: "whoever saves a life, it is as if he saved all mankind" (Qur'an 5:32). 'Adl, justice, is the purpose of the state (Qur'an 4:135): a policy is tested by who it harms, and a system in which clean water reaches the rich and amoebiasis reaches the poor fails that test. **If evidence Z appears** — a compound with an EhTrxR EC50 below 0.1 µM, a trophozoite EC50 below 0.5 µM, and a human TrxR1 EC50 at least five times higher, all in one laboratory — reverse the procurement priority toward that compound's trial. Until then, the recommendation is to build the testing pathway and run the replication, not to buy the drug.

## 7. Conclusion

*Entamoeba histolytica* thioredoxin reductase is a validated target with no structure to dock against and no ChEMBL ligand set to screen — and the evidence for it does not need docking: auranofin inhibits the enzyme at 0.4 µM, kills trophozoites at 0.5 µM (ten times metronidazole), and works in animal models. The pipeline's automatic target resolution failed for the third time in this run and its leads were discarded. The next experiment is an independent replication of the auranofin result with the human counter-screen — and the next policy step in Pakistan is species-specific diagnosis and safe water, before any new drug.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No funding was received. The Harvard/MIT/Oxford scholars named in the method brief are the standard this paper chases, not co-authors; no endorsement by them is claimed.

## References

1. World Health Organization / Pan American Health Organization / UNESCO. Report of a consultation of experts on amoebiasis. *Wkly Epidemiol Rec.* 1997;72:97–99. (50 million infections a year; ~100,000 deaths.)
2. Debnath A, et al. A high-throughput drug screen for *Entamoeba histolytica* identifies a new lead and target. *Nat Med.* 2012;18(6):956–960. doi:10.1038/nm.2758. PMID: 22610278. (Auranofin EC50 0.5 µM trophozoites, 10× metronidazole; EhTrxR EC50 0.4 µM; analogue 7 enzyme EC50 0.055 µM; mouse colitis and hamster liver-abscess models; FDA orphan-drug status.)
3. Andrade RM, Reed SL. New drug target in protozoan parasites: the role of thioredoxin reductase. *Front Microbiol.* 2015;6:975. doi:10.3389/fmicb.2015.00975. (EhTrxR is the only thiol-dependent flavo-reductase in *E. histolytica*; no glutathione system.)
4. Reprofiled drug targets ancient protozoans: drug discovery for parasitic diarrheal diseases. *Gut Microbes.* 2013;4(1):66–71. doi:10.4161/gmic.22596. (Metronidazole adaptation in vitro; auranofin rationale.)
5. Recent advances in the diagnosis and management of amoebiasis. PMCID: PMC12969968. (50 million infected a year; ~90% asymptomatic; 2.2 million DALYs; 55,000 deaths a year. Journal and year not verified at writing — cited by PMCID only.)
6. Amebiasis. In: *StatPearls.* Treasure Island (FL): StatPearls Publishing; updated 26 June 2026. NCBI Bookshelf NBK557718. (50 million affected; 25,000–100,000 deaths a year; GBD 2019: 2.54 million DALYs.)
7. UniProtKB. A0A060N1W6 — Thioredoxin reductase, *Entamoeba histolytica*. https://www.uniprot.org/uniprotkb/A0A060N1W6/entry (accessed 1 December 2026; 314 amino acids; no PDB cross-reference.)
8. ChEMBL. Target search for thioredoxin reductase, *Entamoeba histolytica*: no target record exists; closest entries are human TrxR1/TrxR2/TrxR3 and *Cutibacterium acnes* TrxR. Target CHEMBL2074 (Maltase-glucoamylase, human — wrong pick, audited out). European Bioinformatics Institute. https://www.ebi.ac.uk/chembl/ (queried 1 December 2026).
9. Ibn Sina. *Al-Qanun fi al-Tibb* (Canon of Medicine). c. 1025. (Primary source; consulted through the Islamic-thought literature map, not in full Arabic text; see Limitations.)
10. Al-Shatibi. *Al-Muwafaqat fi Usul al-Shari'a.* 8th c. AH. (Maqasid al-shariah and maslaha; see the Islamic-thought literature map.)
11. The Qur'an. 5:32 (preservation of life); 4:135 (justice). (Primary source.)

## Data availability

No docking was performed for this paper: no experimental EhTrxR structure exists (RCSB query by UniProt accession A0A060N1W6 returns no PDB entry) and ChEMBL holds no *E. histolytica* thioredoxin reductase target. The pipeline run is in `hidden_files/dock-HP-147-2026-12-01.json` (UniProtKB A0A060N1W6 verified; its ChEMBL step picked the wrong target CHEMBL2074 and its lead list is DISCARDED and must not be cited). All numbers in this paper are published measurements cited in the References. No additional data were generated. All claims require independent verification.
