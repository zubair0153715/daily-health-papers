# Delete the Polyethylene: A Worst-Case Audit of the Claim That the Human Brain Accumulates Microplastics

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent verification.**

Author: Zubair Ali, Pharm-D student, SMBBMU Larkana (ORCID 0009-0001-5921-7509)
Drafting assistant: Lapis
Field: Brain (5-field rotation: Health → **Brain** → Space → Natural Science → Social Science)
Date: 1 January 2027

## Abstract

**Question.** Nihart et al. (*Nature Medicine*, 2025) reported median total micro- and nanoplastic (MNP) concentrations of 4,917 µg/g in 2024 decedent frontal cortex, versus 433 µg/g in liver and 404 µg/g in kidney, with polyethylene (PE) averaging 75% of brain polymer mass. A formal critique (Monikh et al., *Nature Medicine*, 2025) argues that pyrolysis gas chromatography–mass spectrometry (Py-GC–MS) may misread residual brain lipid as PE. Does the brain-accumulation claim survive if the critics are granted their strongest case?

**Falsifiable claim.** Even if *every* microgram of reported brain PE is deleted as lipid interference, the residual non-PE brain burden (1,229 µg/g) still exceeds the *total* reported liver burden by 2.8× and the total kidney burden by 3.0×. **Falsifier:** an independent, contamination-controlled replication with validated delipidation showing non-PE polymer concentrations in brain at or below liver/kidney levels, or showing that the non-PE signal is itself an artefact of the same magnitude, would kill this claim.

**Design.** Secondary quantitative audit of published medians only; no new tissue data. Causal identification: **association only** — postmortem, cross-sectional tissue measurements cannot identify whether plastic harms the brain, dementia admits plastic, or both track a third variable.

**Results.** Brain/liver ratio 11.4× and brain/kidney ratio 12.2× exceed the maximum ratio predicted by wet-weight lipid content alone (<17% brain vs ~5% liver/kidney, ratio <3.4×) by a factor of about 3.3. The 2016→2024 median rise is +47.0% over 8 years (compound rate 4.9%/year). The dementia cohort median (26,076 µg/g, n=12) is 5.3× the 2024 normal median. No confidence intervals for these medians were available in the sources retrieved, so uncertainty is expressed as worst-case sensitivity bounds, not intervals.

**Conclusion.** The headline "0.5% plastic by weight" figure is contested and should not be quoted as settled. But the narrower claim — brain polymer signal exceeds liver/kidney signal — survives deletion of the single most interference-prone polymer. That survival is a reason to fund a rigorous replication, not a reason to claim causation or to set policy on the brain number alone.

**One clean number: 1,229 µg/g** — the brain burden left after deleting all polyethylene.

## Keywords

microplastics; nanoplastics; brain; polyethylene; Py-GC–MS; lipid interference; dementia; measurement validity; Pakistan; plastic waste

## Introduction

In February 2025, Nihart and colleagues reported that decedent human frontal cortex harboured far higher MNP concentrations than liver or kidney, that concentrations were higher in 2024 than 2016 decedents, and that brains from people with a documented dementia diagnosis carried more still (Nihart et al. 2025, PMID 39901044). The finding travelled worldwide as "a plastic spoon in your brain."

In November 2025 the same journal published a formal critique, "Challenges in studying microplastics in human brain" (Monikh et al. 2025), and a reply from the original authors. The critique's sharpest point is analytical: brain is lipid-rich, digestion of brain tissue was less complete than digestion of liver or kidney (91.8% ± 4.7% vs 99.1%, per the authors' reply), and lipid pyrolysis fragments can resemble PE marker ions. PE is exactly the polymer reported at highest concentration in brain (about 75% of total polymer mass on average).

This creates a clean test that neither side's headline performs. The original paper defends the whole measurement; the critique attacks the whole measurement. But the dispute is not symmetric across polymers: lipid interference is documented chiefly for PE, while the authors' reply notes parallel trends for many other polymers and states that lipid interference has not been documented for many of the other polymer pyrolyzates measured. So the decisive audit question is: **what is left if PE is granted to the critics in full?**

This paper performs that audit from published medians, states what would falsify its conclusion, and separates three claims that public discussion merges: (i) plastic-like signal is higher in brain than in liver/kidney; (ii) the absolute concentration is about 0.5% of brain weight; (iii) plastic causes dementia. The evidence supports treating these very differently.

## Methods

### Literature sweep

Three legs, per the programme's standing rule. (a) Modern literature: the latest daily research digest available in the workspace is dated 2026-11-14 and contains no brain-MNP item, so it could not supply fresh material for this question; targeted searches were therefore run on the Nihart study, its author correction (PMID 40164728), the Monikh et al. critique and the authors' reply, and Pakistan plastic-waste policy sources. (b) Islamic canon: works relevant to stewardship of the body and environment were checked against the programme's Islamic thought literature map (see Policy implications and Limitations for named works and gaps). (c) Method standard: the policy-shaping professors brief — one falsifiable question, named causal identification, mechanism, effect size with uncertainty, comparison against the strongest incumbent explanation, and a policy section naming the decision-maker.

Research agents: Mimosa's litellm auth patch was verified in November 2026 but its smoke run never completed and monitoring was stopped on the user's instruction, so it was not re-run here. Co-Scientist, Denario and EvoScientist remain blocked on authentication/interactive setup; no key was requested or invented. This manuscript was drafted by the main agent from the sources cited.

### Analysis plan (stated before results)

Pre-specified audit operations on published medians only:

1. Organ ratios: brain 2024 median divided by liver and kidney 2024 medians.
2. Lipid-proportionality bound: if apparent PE signal scaled purely with wet-weight lipid fraction, the brain/liver signal ratio could not exceed the lipid-fraction ratio (<17% / ~5% ≈ <3.4, using the reply's figures). Compare observed ratio with this bound.
3. Worst-case PE deletion: residual = brain median × (1 − 0.75); compare residual with total liver and kidney medians.
4. Temporal change: 2024 vs 2016 brain medians, percent change and compound annual rate over 8 years.
5. Dementia contrast: dementia median divided by 2024 and 2016 normal medians.
6. Residue plausibility: undigested brain residue (100% − 91.8% = 8.2% of mass = 82,000 µg/g) versus measured polymer mass, to state what fraction of residue would have to be misread to manufacture the PE signal.

No new samples, no re-analysis of raw data (not available to this run), no invented values. Where a source gave no confidence interval, none is reported; sensitivity bounds replace intervals.

### Causal identification

**Association only.** Decedent tissue measured once, after death, with exposure history unknown. Reverse causation (dementia → blood–brain barrier failure → particle entry and poor clearance) is explicitly plausible and was acknowledged by the original authors. No instrumental variable, natural experiment, or randomisation is available in this literature.

## Results

### Reported medians (source values)

| Sample | Median total MNP (µg/g) |
|---|---|
| Brain (frontal cortex), 2024 | 4,917 |
| Brain (frontal cortex), 2016 | 3,345 |
| Liver, 2024 | 433 |
| Kidney, 2024 | 404 |
| Brain, dementia cohort (n=12) | 26,076 |
| Brain, East Coast brain banks 1997–2013 (n=27) | 1,254 |

PE averaged about 75% of brain polymer mass. Brain digestion efficiency was 91.8% ± 4.7%, versus 99.1% for liver/kidney (authors' reply). Concentrations were not associated with age, sex, race/ethnicity or cause of death; year of death (2016 vs 2024) was significant for liver and brain (P = 0.01, as reported; effect sizes below are this audit's focus, not the p-value).

### Audit computations

1. **Organ ratios.** Brain/liver = 4,917 / 433 = **11.4×**. Brain/kidney = 4,917 / 404 = **12.2×**.
2. **Lipid bound.** Wet-weight lipid ratio < 17/5 = **<3.4×**. Observed brain/liver ratio exceeds this bound by 11.4 / 3.4 ≈ **3.3×**. Pure lipid-proportional interference, at the reply's lipid fractions, under-predicts the organ contrast — though this bound assumes interference scales linearly with lipid fraction, an assumption the critique is entitled to challenge with digestion-efficiency data.
3. **Worst-case PE deletion.** Residual non-PE brain burden = 4,917 × 0.25 = **1,229 µg/g**. That residual alone is **2.8× total liver** (1,229/433) and **3.0× total kidney** (1,229/404) reported burdens. Deleting the most contested polymer does not delete the organ contrast.
4. **Temporal change.** 3,345 → 4,917 µg/g is **+47.0%** over 8 years, a compound rate of **4.9%/year**. (The authors' reply cites a 42% increase in summated polymers over the same period; the difference reflects median-of-total versus summated measures. Both are reported here rather than silently choosing one.)
5. **Dementia contrast.** 26,076 / 4,917 = **5.3×** the 2024 normal median; 26,076 / 3,345 = **7.8×** the 2016 median. As a weight fraction, the dementia median is 2.61% of tissue mass — a figure whose sheer size is itself a reason to demand replication before interpretation.
6. **Residue plausibility.** Undigested residue ≈ 82,000 µg/g. Measured total polymer (4,917 µg/g) is 6.0% of residue mass; the PE component (≈3,688 µg/g) is 4.5% of residue mass. So the interference hypothesis requires only that about 1 in 22 parts of residue be misread as PE — quantitatively possible, which is why the absolute 0.5% figure remains contested even though the organ contrast survives PE deletion.
7. **Historical cohort.** The 1997–2013 East Coast median (1,254 µg/g) is 2.7× below the 2016 New Mexico median, but region and era are confounded; the original authors themselves note a regional difference cannot be ruled out. This audit draws no trend conclusion from that cohort.

### Comparison against the strongest incumbent explanation

The strongest incumbent is not "no plastic anywhere" but the Monikh et al. position: concentrations are unreliable because of contamination controls, digestion and lipid interference. Against that incumbent, the audit shows the critique, even fully granted for PE, leaves a non-PE brain excess of about 3× over other organs that still needs an explanation — either real accumulation of other polymers, or a second, as-yet-undemonstrated artefact affecting non-PE pyrolyzates, or differential contamination of brain samples. The critique wins on the absolute number; it does not yet win on the existence of an organ contrast.

## Discussion

### Mechanism, link by link

A causal story from environment to dementia needs every link: (1) nanoplastic exposure (inhalation/ingestion); (2) entry into blood; (3) crossing or bypassing the blood–brain barrier, plausibly via cerebrovascular walls — where Nihart et al. report notable deposition, including in immune cells; (4) retention because brain clearance routes are slow relative to liver/kidney excretion; (5) biological harm (inflammation, vascular injury, protein-aggregation seeding). Links 1–2 are plausible from environmental data; link 3 has morphological support (nanoscale shard-like fragments on electron microscopy) but contested chemical identity; link 4 is the audit's surviving signal; link 5 has no human causal evidence at all. A chain is only as strong as link 5's absence allows: **association only**.

Reverse causation is equally mechanistic: dementia shrinks brain tissue (concentrating any fixed particle load per gram), weakens the barrier, and impairs clearance. A 5.3× dementia excess is therefore predicted by both the "plastic harms brain" and "diseased brain accumulates plastic" hypotheses, and this design cannot separate them.

### What the audit changes

Public argument has treated the study as one claim. It is three. Claim (ii), the absolute ~0.5% figure, depends entirely on PE quantification in a lipid-rich, incompletely digested matrix and should be treated as an upper-bound estimate pending replication. Claim (iii), causation of dementia, is unsupported by design. Claim (i), an organ contrast in polymer signal, is the only claim that survives worst-case deletion of the contested polymer — and it is the claim worth spending replication money on, because if it is real, exposure science changes; if it is artefact, a whole literature needs correction.

### Falsifier, restated operationally

This paper's claim dies if a blinded, multi-laboratory replication — with procedural blanks, spike-recovery in brain matrix, validated delipidation, and at least one orthogonal chemical method — finds brain non-PE polymer concentrations at or below liver/kidney concentrations from the same decedents. It is strengthened if the non-PE excess replicates while PE estimates fall.

## Limitations

1. **Secondary audit of medians.** No raw data, no confidence intervals in retrieved sources, n=12 for the dementia cohort. Medians hide distribution shape; a few extreme values could move means and ratios.
2. **The 75% PE share is an average**, applied here to the 2024 median as an approximation. If PE share in 2024 samples specifically was higher, the residual shrinks; at a 91.2% PE share the residual would fall to liver level (433/4,917). The audit's margin is therefore real but not enormous.
3. **Linearity assumption** in the lipid bound. Interference could scale with undigested residue rather than total lipid; brain residue (8.2%) versus liver/kidney residue (~0.9%) is a ~9× contrast, close to the observed 11.4× organ ratio. This is the critique's strongest quantitative rejoinder and this audit cannot exclude it — which is precisely why the non-PE residual, not the lipid bound, carries the argument.
4. **Single research group, single region** for the main cohorts; no independent replication with an orthogonal method was found in this sweep. An author correction (2025) fixed duplicated supplementary images and scale bars without changing reported concentrations.
5. **Islamic canon gaps.** The stewardship framing below draws on works named in the programme's literature map that are available in digitised form or standard reference (Qur'an 2:30; Nasr, *Man and Nature*, 1968; Al-Shatibi, *Al-Muwafaqat*, English translation by Nyazee, Garnet, 2012, for maqasid). Not available to this run in full English: Al-Razi's *Kitab al-Hawi* (23 volumes; English only in selections) and Ibn al-Nafis's *Sharh Tashrih al-Qanun* (Arabic manuscript; partial translation only) — both relevant to classical Islamic medicine's observational method, neither read here, and no claim below depends on them.
6. **Digest staleness.** The workspace research digest ends 2026-11-14; literature after that date was covered only by targeted search, not a systematic sweep.

## Policy implications

**Decision-maker 1: Sindh Environmental Protection Agency (SEPA) and Pakistan EPA.** Exact change: enforce the existing polythene-bag prohibitions (Sindh's ban dates to 2006 for black/thin bags and was not successfully enforced for years, per the SWITCH-Asia Pakistan plastic policy profile, 2025) with published monthly seizure and prosecution counts — but justify enforcement on waste grounds, not on the contested brain figure. Pakistan generates almost 2 million tonnes of plastic waste per year, of which almost 1.7 million tonnes is mismanaged (SWITCH-Asia 2025, citing Earth Action 2024 data). That waste burden alone clears the policy bar; hitching enforcement to "0.5% of your brain is plastic" risks the whole programme's credibility if replication revises the number down. **Reversal condition:** none for waste enforcement; if replication confirms brain accumulation, escalate from bags to food-contact and airborne-fibre sources.

**Decision-maker 2: Pakistan Science Foundation / Higher Education Commission.** Exact change: fund one blinded replication-grade measurement study (blanks, spike-recovery, delipidation validation, orthogonal chemistry) before funding any health-effects cohort. Measurement first is the cheaper decision and the one this audit identifies as binding.

**Islamic principle.** Khilafah — stewardship: "I am placing a successor [khalifah] on earth" (Qur'an 2:30) frames humans as trustees, not owners, of creation; Seyyed Hossein Nasr's *Man and Nature: The Spiritual Crisis of Modern Man* (1968) develops this into an environmental ethic in which nature is a trust to be kept, not a resource to exhaust. Under maqasid al-shariah as systematised by Al-Shatibi in *Al-Muwafaqat fi Usul al-Shari'a*, preservation of life (hifz al-nafs) and intellect (hifz al-'aql) are objectives of the law — a pollutant that plausibly reaches the brain engages both, which strengthens the case for precautionary waste control while the measurement is settled. Where the Islamic source and modern evidence point the same way: both support acting on mismanaged plastic now. Where they must not be conflated: stewardship justifies precaution; it does not certify the 4,917 µg/g figure, and this paper does not ask it to.

## Conclusion

Delete the polyethylene — grant the critics their entire case on the most interference-prone polymer — and the brain still carries a reported non-PE polymer burden of 1,229 µg/g, about three times the total burden reported for liver or kidney. That residual is either a real biological signal demanding exposure science, or an artefact demanding correction of a fast-growing literature. Either way, the next rupee and the next dollar should buy measurement, not headlines. **Association only**; causation unproven; absolute concentration contested; organ contrast survives worst-case audit.

## References

1. Nihart AJ, Garcia MA, El Hayek E, et al. Bioaccumulation of microplastics in decedent human brains. *Nature Medicine*. 2025;31(4):1114–1119. doi:10.1038/s41591-024-03453-1. PMID 39901044.
2. Nihart AJ, et al. Author Correction: Bioaccumulation of microplastics in decedent human brains. *Nature Medicine*. 2025;31(4):1367. doi:10.1038/s41591-025-03675-x. PMID 40164728.
3. Monikh FA, Materić D, et al. Challenges in studying microplastics in human brain. *Nature Medicine*. 2025. doi:10.1038/s41591-025-04045-3.
4. Campen MJ, et al. Reply to: Challenges in studying microplastics in human brain. *Nature Medicine*. 2025. doi:10.1038/s41591-025-04046-2.
5. SWITCH-Asia Policy Support Component. *Plastic Policies in Pakistan: Country Profile*. 2025. (Plastic waste figures citing Earth Action 2024 data.)
6. Nasr SH. *Man and Nature: The Spiritual Crisis of Modern Man*. 1968.
7. Al-Shatibi. *Al-Muwafaqat fi Usul al-Shari'a*. English translation by Imran Ahsan Khan Nyazee, Garnet, 2012.
8. Qur'an 2:30 (khilafah/stewardship).

## Data availability

All input numbers are published medians and percentages from references 1, 4 and 5, reproduced in the Results table. Audit computations are simple arithmetic on those values, shown inline so any reader can reproduce them with a hand calculator. No new human data were collected. No raw dataset accompanies this draft because the underlying decedent-level data were not available to this run.
