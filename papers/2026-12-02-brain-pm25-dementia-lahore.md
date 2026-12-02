# The Air That Ages the Brain: Fine Particulate Matter (PM2.5) and Dementia Risk in Lahore — A Falsifiable Dose–Response Hypothesis for the World's Most Polluted Country

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent verification.**

**Author:** Zubair Ali, Pharm-D student, SMBBMU Larkana (ORCID: 0009-0001-5921-7509)
**Drafting assistant:** Lapis (AI)
**Date:** 2 December 2026
**Field:** Brain (neuroscience) — daily paper, 5-field rotation (Health → Brain → Space → Natural Science → Social Science)
**Intended route:** medRxiv → peer review (target: *Nature Aging* / *Lancet Planetary Health*)

---

## Abstract

**Question.** Does long-term exposure to fine particulate matter (PM2.5) at the extreme concentrations found in Pakistan raise dementia risk, and by how much?

**Falsifiable claim.** If the pooled global association between PM2.5 and dementia is causal and approximately log-linear (pooled hazard ratio [HR] 1.08, 95% CI 1.02–1.14, per 5 µg/m³ increase; Best Rogowski et al., *Lancet Planetary Health* 2025), then Lahore — annual mean PM2.5 88.9 µg/m³ in 2025, **17.8 times the WHO annual guideline of 5 µg/m³** — should show a dementia hazard roughly **3.8 times** (95% CI 1.41–9.75) that of a population breathing air at the 2.0 µg/m³ reference level, with a dose–response across Punjab districts that tracks satellite PM2.5 rather than wealth.

**Falsifier.** A district-level analysis in Pakistan finds no exposure gradient in age-standardised dementia incidence after adjustment for age, education, diabetes and hypertension — or a within-Pakistan cohort returns a hazard ratio statistically indistinguishable from 1.0. Either result kills the claim.

**Causal identification: association only.** All existing evidence is observational; no randomised or quasi-experimental study has measured dementia at PM2.5 above ~27 µg/m³. This paper therefore proposes the test (a prospective Pakistan Brain Health Cohort plus a regression-discontinuity design around Punjab's smog-emergency measures) rather than asserting the effect.

**One memorable number: 18×.** Lahore's air in 2025 was 18 times the WHO annual PM2.5 guideline — and 5.9 times Pakistan's own statutory standard (NEQS, 15 µg/m³).

**Keywords:** PM2.5; air pollution; dementia; Alzheimer's disease; Lahore; Pakistan; neuroinflammation; olfactory bulb; maqasid al-shariah; hifz al-'aql

---

## 1. Introduction

Dementia is the most expensive brain disease of ageing, and almost half of it may be preventable. The 2024 Lancet Commission on dementia prevention, intervention and care identified 14 modifiable risk factors that together account for about 45% (95% CI 38–52%) of dementia cases worldwide (Livingston et al., *Lancet* 2024;404:572–628). Air pollution — fine particulate matter, PM2.5 — entered the list as a late-life risk factor with a weighted population attributable fraction (PAF) of ~3%, about 1.65 million cases globally. The Commission's estimate rests on a single epidemiological study and on cohorts breathing air mostly below 30 µg/m³.

Pakistan is the extreme case the global literature has never measured. In 2025 Pakistan recorded the world's highest average PM2.5 pollution at 67.3 µg/m³ — 13.5 times the WHO annual guideline — and Lahore, its second-largest city, averaged 88.9 µg/m³ (IQAir World Air Quality Report 2025; Lahore 2024: 102.1 µg/m³). At the same time Pakistan's dementia burden is rising fast: among adults aged ≥70 years, prevalent cases of Alzheimer's disease and other dementias rose from 134,937 in 1990 to 632,593 in 2023 — a 4.7-fold increase — with deaths rising from 5,594 to 24,057 (Global Burden of Disease Study 2023, reported in the American Academy of Neurology 2026 abstract programme). The older-adult population is projected to more than triple to 38.3 million by 2050. Yet Pakistan has no dementia cohort, no dementia registry, and no published estimate of the pollution–dementia link in its own population.

This paper does three things. First, it synthesises the 2025–2026 meta-analytic evidence on PM2.5 and dementia. Second, it computes — transparently and labelled as projection, not finding — what those pooled effect sizes imply at Lahore's exposure, and shows why naive extrapolation breaks. Third, it specifies the study that would settle the question in Pakistan, with its falsifier stated in advance.

## 2. Methods

### 2.1 Literature sweep

Three legs, per the programme's standing method. **(a) Modern literature:** targeted searches of PubMed, *Lancet Planetary Health*, *Nature Aging*, *Alzheimer's Research & Therapy* and *Frontiers in Public Health* for PM2.5–dementia meta-analyses published 2024–2026, plus the 2024 Lancet Commission and the Global Burden of Disease 2023 Pakistan estimates. The programme's daily research digest was last available on 14 November 2026, so the sweep for this paper relied on targeted searches on 2 December 2026. **(b) Islamic canon:** Ibn Sina, *Al-Qanun fi al-Tibb* (Book I, on air as a determinant of health), Al-Ghazali, *Al-Mustasfa* (the five maqasid), Al-Shatibi, *Al-Muwafaqat* (systematisation of maqasid), and Seyyed Hossein Nasr, *Man and Nature* (1968). **(c) Method standard:** the 10-point checklist of the policy-shaping professors (Banerjee & Duflo; Acemoglu, Johnson & Robinson; Chetty; Thaler & Sunstein; Heckman; Hanushek; Rodrik; Deaton; Haynes & Gawande; Pacala & Socolow; Allen).

### 2.2 Projection arithmetic

All projections use only published effect sizes and published exposure values, with the formula HR = (HR per 5 µg/m³)^((exposure − reference)/5), reference 2.0 µg/m³ (the reference used by Huang et al. 2025). No new data were collected. Projections are hypotheses to test, not results.

### 2.3 Research agents

The programme's installed research agents were not used in this run: the Mimosa litellm patch is verified working but its smoke test was incomplete and the user declined a re-run (see programme install log, 2 November 2026); Co-Scientist, Denario and EvoScientist remain blocked on authentication or onboarding. The synthesis below is the main agent's own, from the cited sources.

## 3. Results

### 3.1 The pooled evidence, 2025–2026

Four independent syntheses now agree that long-term PM2.5 exposure is associated with higher dementia incidence, with effect sizes that differ by method and by outcome:

| Synthesis | Outcome | Effect (95% CI) | Increment |
|---|---|---|---|
| Best Rogowski et al., *Lancet Planet Health* 2025 (21 studies, n = 24,030,527) | All-cause dementia | HR 1.08 (1.02–1.14) | per 5 µg/m³ |
| Huang et al., *Nature Aging* 2025 (Burden of Proof, 28 cohorts) | Dementia | ≥14% higher risk across 4.5–26.9 vs 2.0 µg/m³; 2-star evidence | range |
| Zhao et al., *Front Public Health* 2026 (25 cohorts, >170 million participants) | Alzheimer's disease | HR 1.24 (1.10–1.39) | per 5 µg/m³ |
| Zhang & Xu, *Alzheimers Res Ther* 2026 (search to 21 Feb 2026) | All-cause dementia | HR 1.07 (1.02–1.12) | per 1 µg/m³ |
| Baiamonte et al., *J Clin Med* 2026 (27 studies) | Alzheimer's disease | HR 1.74 (1.36–2.23) | high vs low exposure |

Two cautions. First, heterogeneity is high (I² = 95% in Best Rogowski et al.), and the per-1-µg/m³ estimate of Zhang & Xu implies a far larger per-5-µg/m³ effect than the other syntheses — the estimates do not all agree, and the honest reading is a modest, consistent, positive association, not a precise number. Second, the Burden of Proof analysis (Huang et al.) found the relationship **nonlinear** and validated only across 4.5–26.9 µg/m³. No cohort in any synthesis breathed air at Lahore's level.

### 3.2 What the pooled numbers imply at Lahore's exposure — and why the implication is a hypothesis

Applying the most conservative pooled estimate (Best Rogowski et al., HR 1.08 per 5 µg/m³) to Lahore's 2025 annual mean of 88.9 µg/m³ against the 2.0 µg/m³ reference:

- **Projected HR = 3.81 (95% CI 1.41–9.75).** The confidence interval spans a factor of seven — the uncertainty is the finding.
- At Pakistan's national mean of 67.3 µg/m³, the same projection gives HR 2.73.
- Applying the Zhao et al. estimate (HR 1.24 per 5 µg/m³) instead gives a projected HR of **42.0** — a biologically implausible number that proves the point: log-linear extrapolation across a 17-fold exposure gap is not credible. The dose–response above ~27 µg/m³ is unmeasured, and it may flatten, saturate, or steepen. **Nobody knows. That is the gap this paper exists to fill.**

For scale only: applying the Lancet Commission's global PAF of 3% to Pakistan's 632,593 prevalent cases in adults ≥70 years gives ~19,000 potentially attributable cases — an order-of-magnitude illustration, not an estimate, because the global PAF cannot be assumed to hold where exposure is 13 times the global mean.

### 3.3 The mechanism: two routes from the lung to the brain

**Route 1 — direct translocation.** Combustion-derived magnetite nanoparticles (<200 nm) enter the brain directly through the olfactory nerve and cross the damaged olfactory unit; they are abundant in the frontal cortex of people living in polluted cities and generate reactive oxygen species causally linked to neurodegeneration (Maher et al., *PNAS* 2016;113:10797–10801). Testable link: olfactory dysfunction (e.g. UPSIT score) should precede cognitive decline in high-exposure groups and track cumulative PM2.5.

**Route 2 — systemic inflammation and vascular injury.** PM2.5 drives systemic inflammation, blood–brain barrier disruption and microglial activation, accelerating amyloid and tau pathology and small-vessel disease. Testable links: plasma p-tau217 and neurofilament light (NfL) should be higher, and MRI white-matter hyperintensity volume larger, in high- versus low-exposure groups matched on age, education, diabetes and hypertension.

## 4. Discussion

### 4.1 Comparison with the strongest incumbent

The strongest incumbent explanation for Pakistan's rising dementia burden is demographic: the population is ageing, and age-standardised prevalence barely moved (AAPC 0.16% for prevalence, 1990–2023) while absolute cases rose 4.7-fold. That is correct as far as it goes — but it cannot explain *where* within Pakistan the burden concentrates, and it offers no lever except waiting. The pollution hypothesis competes on exactly that ground: if a district-level dose–response exists, air quality is a modifiable lever that ageing is not. The test in §5 adjudicates between them.

### 4.2 Why Lahore is the natural laboratory

No other large city combines Lahore's exposure (88.9 µg/m³), its within-country exposure gradient (Punjab districts vary widely in satellite PM2.5), and its seasonal smog emergencies — Punjab's government has repeatedly imposed smog lockdowns and school closures in November. That seasonality gives a regression-discontinuity design for acute brain outcomes (delirium and stroke admissions) around the onset of smog measures, while the district gradient gives a cross-sectional dose–response for chronic outcomes. Both are cheap: they use existing hospital records and satellite data.

### 4.3 The Islamic canon on air, intellect and stewardship

The claim that air quality is a brain-health issue is not new. Ibn Sina's *Canon of Medicine* (Book I, c. 1025) treats air (*hawa*) as one of the six non-natural causes that determine health, and discusses corrupted air as a cause of epidemic disease — the same causal frame, a thousand years early, that modern epidemiology now quantifies. The policy question the Canon raises is the one the maqasid answer: the preservation of life (*hifz al-nafs*) and the preservation of intellect (*hifz al-'aql*) are two of the five objectives of the law (Al-Ghazali, *Al-Mustasfa*; systematised by Al-Shatibi, *Al-Muwafaqat*). A policy that protects lungs but sacrifices minds fails the second objective; a policy that protects neither fails both. Stewardship (*khilafah*, Qur'an 2:30) makes clean air a trust, not a free input, and justice (*'adl*, Qur'an 4:135 and 16:90) makes the distribution of the burden the test: the poorest Lahoris breathe the worst air and can least afford to leave it. Nasr's *Man and Nature* (1968) states the same diagnosis in modern terms — the ecological crisis is a spiritual crisis, the consequence of treating nature as a resource to exhaust rather than a trust to keep.

## 5. The test: a Pakistan Brain Health Cohort (analysis plan stated before results)

**Design A (primary) — prospective cohort.** Recruit ~10,000 adults aged ≥55 years in Lahore (high exposure) and a matched low-exposure Punjab district, with satellite- and station-derived lifetime PM2.5 assignment, baseline MoCA and olfactory testing, annual cognitive follow-up for 5 years, and plasma p-tau217/NfL plus MRI white-matter hyperintensity in a 1,000-person subsample. Primary outcome: incident dementia (DSM-5 criteria, adjudicated). Pre-specified analysis: Cox model, HR per 5 µg/m³, adjusted for age, sex, education, diabetes, hypertension, smoking and APOE ε4 where available.

**Design B — district dose–response.** Ecological analysis of all Punjab districts: satellite PM2.5 (2015–2025) against age-standardised dementia incidence from hospital records and GBD province estimates, adjusted for district education and diabetes prevalence.

**Design C — regression discontinuity.** Acute brain events (delirium, stroke admissions) in Lahore hospitals, daily counts around the onset dates of Punjab's smog-emergency measures (November 2024 and 2025), testing for a discontinuity in the trend.

**Falsifier (stated in advance).** If Design A returns HR ≈ 1.0 (95% CI including 1.0) per 5 µg/m³, or Design B shows no exposure gradient after adjustment, the claim that Lahore's air multiplies dementia risk is rejected, and the global association does not transfer to Pakistan's exposure range. The null would be published.

**Causal identification.** Designs A–C are observational and quasi-experimental; the honest label for the current evidence is **association only**. Causality would require the cohort result plus a consistent dose–response plus the mechanism tests in §3.3 — and even then, residual confounding (especially education and indoor air pollution from biomass cooking) must be measured, not assumed away.

## 6. Limitations

1. **No Pakistan data exist.** There is no dementia cohort and no dementia registry in Pakistan; every local number in this paper is a projection from global estimates or a modelled GBD figure, not a measurement. GBD estimates are modelled, not counted.
2. **The dose–response is unvalidated above ~27 µg/m³.** The Burden of Proof analysis validates the risk function only to 26.9 µg/m³; Lahore is at 88.9. The projected HR of 3.81 is an extrapolation, and the Zhao-based projection of 42.0 shows how fast extrapolation becomes absurd.
3. **Heterogeneity and confounding.** Pooled estimates carry I² ≈ 95%; the per-1-µg/m³ and per-5-µg/m³ syntheses disagree; education, diabetes, smoking and indoor biomass smoke are all correlated with outdoor PM2.5 in Pakistan and are imperfectly measured in the source cohorts.
4. **Exposure misclassification.** Annual-mean city PM2.5 hides individual variation (time indoors, occupation, neighbourhood). Satellite assignment is a proxy, not a personal dosimeter.
5. **Canon gaps.** The *Canon* was consulted in the Gruner English translation (1930), not the Arabic original. Al-Razi's *Kitab al-Hawi* exists in English only in selections; the full 23 volumes are Arabic (and Latin *Continens*). Ibn al-Nafis's *Sharh Tashrih al-Qanun* survives in Arabic manuscript with only partial English translation. Many classical Arabic manuscripts remain undigitised in library collections (Süleymaniye, Dar al-Kutub, British Library) with no online copy; they were not read.
6. **Agent and digest gaps.** The research agents were not run in this cycle (see §2.3), and the programme's daily digest was last available on 14 November 2026.

## 7. Policy implications

- **Environment Protection Department, Punjab, and the Pakistan EPA — adopt the WHO guideline as the binding target.** Set a statutory trajectory from the current NEQS annual standard of 15 µg/m³ to the WHO guideline of 5 µg/m³, with published interim milestones and district-level PM2.5 reporting. Lahore at 88.9 µg/m³ is 5.9 times even the current national standard — enforcement of the existing standard alone would be a large step. *Islamic principle:* *khilafah* (Qur'an 2:30) — clean air is a trust; *'adl* (Qur'an 4:135) — the burden falls on the poorest, so the standard must be enforced where the poor breathe, not only where monitors are visible.
- **Ministry of National Health Services — fund the Pakistan Brain Health Cohort.** A 5-year, ~10,000-person cohort is the cheapest way to answer a question that determines the health of 38 million future older adults. Cost it against the alternative: dementia care with no prevention strategy and a psychiatric workforce of 0.24 per 100,000. *Islamic principle:* *hifz al-nafs* and *hifz al-'aql* (Al-Ghazali, *Al-Mustasfa*; Al-Shatibi, *Al-Muwafaqat*) — preservation of life and intellect are obligations, and measurement is the first step of preservation.
- **Punjab government — protect brains during smog season now, while the cohort runs.** HEPA filtration in care homes, schools and public hospitals during November–January smog peaks; N95 distribution to outdoor workers; and a public warning system that names cognitive risk, not only respiratory risk. *Falsifier for this recommendation:* if Design C finds no discontinuity in acute brain events around smog measures, the seasonal intervention should be re-scoped to respiratory outcomes only.
- **If the cohort falsifies the claim, reverse the recommendation.** The pollution–dementia link would then be a global association that does not hold at Pakistan's exposure range, and the cohort's resources should shift to the next-ranked modifiable factor (hearing loss, 7% PAF in the Lancet Commission).

## 8. Conclusion

Lahore breathes air 18 times the WHO guideline, in a country where dementia cases in older adults rose 4.7-fold in a generation. The global evidence says PM2.5 raises dementia risk — modestly, consistently, and with wide uncertainty. Extrapolated to Lahore, the pooled numbers imply a dementia hazard roughly 3.8 times that of clean air, with a confidence interval spanning 1.4 to 9.8 — and a sensitivity analysis that returns 42 shows the extrapolation itself cannot be trusted. The honest conclusion is therefore not a number but a study: a Pakistan Brain Health Cohort, a district dose–response, and a regression discontinuity around smog emergencies, with the falsifier written down before the first participant is recruited. A thousand years ago Ibn Sina wrote that corrupted air sickens populations; the maqasid made the protection of life and intellect an obligation. The test of both claims is now a matter of measurement.

## References

1. Livingston G, Huntley J, Liu KY, et al. Dementia prevention, intervention, and care: 2024 report of the Lancet standing Commission. *Lancet*. 2024;404(10452):572–628. doi:10.1016/S0140-6736(24)01296-0. PMID: 39096926.
2. Best Rogowski C, Bredell C, Shi Y, et al. Long-term air pollution exposure and incident dementia: a systematic review and meta-analysis. *Lancet Planet Health*. 2025;9:e101266. doi:10.1016/S2542-5196(25)00118-4.
3. Huang X, Steinmetz J, Marsh EK, et al. A systematic review with a Burden of Proof meta-analysis of health effects of long-term ambient fine particulate matter (PM2.5) exposure on dementia. *Nat Aging*. 2025. doi:10.1038/s43587-025-00844-y.
4. Zhao N, Chen Z, Sun H. Long-term exposure to ambient particulate matter and its association with Alzheimer's disease: influencing factors and a systematic review with meta-analysis. *Front Public Health*. 2026;14:1757872. doi:10.3389/fpubh.2026.1757872.
5. Zhang Z, Xu C. Airborne pollutants and risk of neurodegenerative diseases: a global systematic review and meta-analysis. *Alzheimers Res Ther*. 2026. doi:10.1186/s13195-026-02050-3. PMID: 41998752.
6. Baiamonte L, Tarantino D, Lodico M, et al. Air Pollution and Alzheimer's Disease: A Systematic Review and Meta-Analysis. *J Clin Med*. 2026;15(11):4163. doi:10.3390/jcm15114163. PMID: 42279024.
7. Maher BA, Ahmed IAM, Karloukovski V, et al. Magnetite pollution nanoparticles in the human brain. *Proc Natl Acad Sci USA*. 2016;113(39):10797–10801. doi:10.1073/pnas.1605941113. PMID: 27601646.
8. IQAir. 2025 World Air Quality Report. Lahore annual mean PM2.5 88.9 µg/m³ (2025), 102.1 µg/m³ (2024); Pakistan national mean 67.3 µg/m³, ranked first of 143 countries and territories. https://www.iqair.com/world-most-polluted-cities
9. Trends in the Burden of Alzheimer's Disease and Other Dementias Among Older Adults in Pakistan and its Provinces, 1990–2023: Findings from the Global Burden of Disease Study 2023. American Academy of Neurology Annual Meeting 2026, abstract 62778. https://www.aan.com/msa/public/events/abstractdetails/62778
10. Dementia service readiness in Pakistan: a provincial health systems assessment using a novel WHO-AIMS aligned framework. *Front Public Health*. 2026. doi:10.3389/fpubh.2026.1837649. PMID: 42445912.
11. World Health Organization. WHO global air quality guidelines: particulate matter (PM2.5 and PM10), ozone, nitrogen dioxide, sulfur dioxide and carbon monoxide. Geneva: WHO; 2021. Annual PM2.5 guideline: 5 µg/m³.
12. Pakistan Environmental Protection Agency. National Environmental Quality Standards (NEQS) for Ambient Air. Islamabad: Pak-EPA; 2010. PM2.5 annual average standard 15 µg/m³ (revised standard effective 1 January 2013).
13. GBD 2019 Dementia Forecasting Collaborators. Estimation of the global prevalence of dementia in 2019 and forecasted prevalence in 2050: an analysis for the Global Burden of Disease Study 2019. *Lancet Public Health*. 2022;7(2):e105–e125.
14. Ibn Sina. *Al-Qanun fi al-Tibb* (Canon of Medicine), Book I. c. 1025. English translation: Gruner OC. *A Treatise on the Canon of Medicine of Avicenna*. London: Luzac; 1930.
15. Al-Ghazali. *Al-Mustasfa min 'Ilm al-Usul*. c. 1109 (on the five maqasid: din, nafs, 'aql, nasl, mal).
16. Al-Shatibi. *Al-Muwafaqat fi Usul al-Shari'a*. 14th century. English translation: Nyazee IAK, ed. Garnet; 2012.
17. Nasr SH. *Man and Nature: The Spiritual Crisis of Modern Man*. London: Allen & Unwin; 1968.
18. Qur'an 2:30 (khilafah/stewardship); Qur'an 4:135 and 16:90 ('adl/justice).

## Data availability

No new data were collected. All numbers in this paper trace to the cited sources: exposure values to IQAir (ref. 8) and Pak-EPA (ref. 12); effect sizes to refs. 1–6; Pakistan dementia burden to GBD 2023 (ref. 9) and ref. 10; the projection arithmetic in §3.2 is reproducible from the formula in §2.2 with the published inputs. The literature-search log for this run is kept with the programme's run records.

---

*AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent verification. No professor named in the method brief is a co-author or endorser; the Harvard/MIT/Oxford scholars are the method standard, not collaborators. Nothing in this paper has been submitted or published anywhere.*
