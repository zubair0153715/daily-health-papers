# Thirty-five seconds that should not exist: a falsifiable test programme for the candidate third planet LP 890-9 d

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent verification.**

**Author:** Zubair Ali, Pharm-D student, SMBBMU Larkana (ORCID: 0009-0001-5921-7509)
**Drafting assistant:** Lapis (AI)
**Date:** 3 December 2026
**Field:** Space (astronomy / exoplanets)
**Primary source under examination:** Stevenson, K. B., Fu, G., Sotzen, K. S., et al., "Evidence for LP 890-9 d via Transit Timing Variations," *The Astrophysical Journal Letters* 1012, L45 (1 December 2026), doi:10.3847/2041-8213/aec00a; open preprint arXiv:2609.05312.

---

## Abstract

**Falsifiable claim.** The two known rocky planets of LP 890-9 show transit timing variations (TTVs) that the known two-planet system cannot produce, and a third planet — LP 890-9 d, a Mars-to-Venus-sized world on a ~4.4-day orbit between planets b and c — is the best explanation currently available. **Falsifier.** If further transits of planet b, observed until its timing record spans one full 105.46-day super-period, show planet b and planet c varying in anti-phase with an 84.6-day super-period and amplitudes below 7 s, the two-planet model is restored and LP 890-9 d is rejected; likewise, if a transit search at the predicted phases of the 26 degenerate orbital families reaches ≥95% phase coverage with no detection *and* new planet-b timings contradict the three-planet ephemeris, the coplanar candidate is rejected.

Twenty JWST/NIRSpec transits (GO programme 7073; 12 August 2025 – 13 February 2026) time the two known planets to 1.6–3.9 s precision and find peak-to-peak TTVs of ~17 s (planet b) and ~35 s (planet c). The best two-planet model predicts only 5.3 s and 6.8 s, with a super-period of 84.6 days against an observed 105.46 days (Stevenson et al. 2026). A third planet between b and c (period 4.416 days, mass 0.24 Earth masses, radius 0.62 Earth radii) fits the JWST timings far better (χ²/N = 3.9 vs 13.8; ΔBIC = 183.4 in its favour within the timing data), yet 26 orbital families still fit, and a joint fit including TESS, ground-based and radial-velocity data prefers the two-planet model by ΔBIC 54–67. Applying the historical base rate for TTV-only planet claims — only 2 of 12 published cases yielded compellingly unique solutions (Lammers & Winn 2026) — the posterior for LP 890-9 d is genuinely unsettled, not confirmed. The decisive observation is not more data on planet c, whose twelve visits already trace about one full super-period; it is planet b, whose eight visits span only 43 days — 40% of the super-period. We recommend that the JWST time-allocation process prioritise NIRSpec transits of planet b until its baseline covers a full 105.46-day cycle, and that the 26-family ephemeris be published openly before any further "third planet" claim is repeated. **One number: 35 seconds** — the timing shift of planet c that a two-planet system cannot explain.

**Keywords:** exoplanets; transit timing variations; LP 890-9; M dwarfs; JWST; habitability; dynamical inference; observation planning

---

## 1. Introduction

A planet that transits its star alone crosses like clockwork. A neighbour's gravity tugs it slightly ahead of or behind schedule, and the resulting transit timing variations (TTVs) let astronomers weigh planets they cannot see and find planets that never transit at all. The method has measured the masses of all seven TRAPPIST-1 planets and found the first Mars-sized exoplanet with a measured density (Kepler-138 b). It has also produced false alarms: a planet inferred from timing alone can usually be fitted by many different masses, periods and eccentricities, and the history of the method is a history of degeneracies broken only by longer baselines and independent data.

LP 890-9 (also SPECULOOS-2 and TOI-4306) is the ideal place for this tension to matter. It is a late M dwarf with an effective temperature of 2850 ± 75 K — the second-coolest star known to host planets, after TRAPPIST-1 — and it hosts two transiting rocky planets of about 1.3 Earth radii each (Delrez et al. 2022, *Astronomy & Astrophysics* 667, A59). Planet b orbits every ~2.73 days; planet c every ~8.46 days, receiving an Earth-comparable incident flux (equilibrium temperature 269 K) and sitting inside the conservative habitable zone near its inner edge. Delrez et al. identified planet c as one of the most favourable habitable-zone terrestrial planets for JWST follow-up after the TRAPPIST-1 planets. Any third planet in this system therefore matters twice: it changes the dynamical history of a prime habitability target, and it tests whether JWST timing alone can discover a sub-Earth-mass world.

On 1 December 2026, Stevenson et al. reported twenty JWST/NIRSpec PRISM transits of the two known planets and a timing signal the two-planet system cannot explain. This paper does not re-reduce their data — it cannot; the data products are theirs — but it does what a synthesis paper should do: it takes their published numbers, states the claim and its falsifier precisely, quantifies exactly where the evidence is strong and where it is thin, applies the historical base rate for claims of this kind, and derives the single cheapest observation that would settle the question. The result is a test programme, not a verdict.

### 1.1 The Islamic canon on observing the heavens

The method of this paper has an ancestor in the Islamic scientific tradition. Ibn al-Haytham's *Kitab al-Manazir* (Book of Optics, c. 1011–1021) established the experimental method itself: a claim about nature stands only if a controlled observation can refute it. Al-Biruni's *Al-Qanun al-Mas'udi* (c. 1030s) and Al-Battani's *Kitab al-Zij* (c. 900) made precision measurement of the heavens a religiously motivated science — the heavens were read carefully because they were taken to be signs. The Qur'an states this directly: "Indeed, in the creation of the heavens and the earth and the alternation of the night and the day are signs for those of understanding" (Qur'an 3:190), and commands repeated observation: "Then return your vision twice again; your vision will return to you humbled while it is fatigued" (Qur'an 67:3–4). The paper's demand — look again, with a longer baseline, before believing — is that command applied to telescope time. Public telescope time is a trust (*amanah*); spending it where the evidence value is highest, rather than where the headline is loudest, is the policy form of that principle. (See §7 and §8; the canon works consulted and the gaps are named in §8.)

---

## 2. Methods

### 2.1 Analysis plan (stated before results)

This is a synthesis and decision-analysis paper. No new telescope data were taken and no JWST pixels were re-reduced. The analysis plan, fixed before the results below were computed, was:

1. **Extract** every quantitative result of Stevenson et al. (2026) from the published paper (journal version and arXiv:2609.05312v2), including the transit-time table, the three model solutions (two-planet "bc", inner third planet "bdc", outer third planet "bcd"), and the joint-fit information criteria.
2. **Re-derive** two coverage quantities from the published periods and baselines only: the fraction of one TTV super-period covered by each planet's transit record, and the number of transits of each planet per super-period. No unpublished number enters these calculations.
3. **Compare** the models on their own terms: within the JWST timing data alone, and in the joint fit with TESS, ground-based and radial-velocity data — and report where the two comparisons disagree.
4. **Apply** the historical base rate for TTV-only planet claims from Lammers & Winn (2026), who systematically reassessed 12 published systems in which a non-transiting planet was claimed to be uniquely characterised from timing data alone.
5. **Rank** candidate follow-up observations by the information they would add per transit, using the coverage fractions from step 2.

Any analysis beyond this plan is labelled exploratory in the text.

### 2.2 Causal identification

**Association only (dynamical inference, not a detection).** The claim "LP 890-9 d exists" is supported by model comparison on timing data, not by a direct observation of the candidate. No transit of planet d has been seen; no radial-velocity signal has been measured. The identification strategy is gravitational: a third body is the only perturber in the published models that reproduces the observed amplitudes and super-period. That is a strong form of evidence within the timing data, but it is not a detection, and the paper's own authors state that the fits "provide evidence for an additional perturbing planet" but "do not yet constitute a unique or definitive orbital solution." This manuscript preserves that distinction throughout.

### 2.3 Sources

Primary: Stevenson et al. 2026 (ApJL 1012, L45; arXiv:2609.05312v2) — transit times, model parameters, information criteria, stability screening. Discovery and system parameters: Delrez et al. 2022 (A&A 667, A59), as reported in Stevenson et al. Base-rate study: Lammers & Winn 2026 (arXiv:2604.16297), as cited and summarised in Stevenson et al. Islamic canon: the verified literature map for this papers programme (Ibn al-Haytham, *Kitab al-Manazir*, c. 1011–1021; Al-Biruni, *Al-Qanun al-Mas'udi*, c. 1030s; Al-Battani, *Kitab al-Zij*, c. 900); Qur'an 3:190 and 67:3–4. The daily research digest for this programme had no new edition after 14 November 2026, so the literature sweep for this paper relied on targeted arXiv and journal checks on 3 December 2026 instead; that gap is recorded in §8.

---

## 3. Results

### 3.1 The timing signal: 35 seconds that should not exist

JWST observed 20 transits of LP 890-9 b and c between 12 August 2025 and 13 February 2026 (GO programme 7073), each a 3.85-hour NIRSpec/PRISM visit, reduced through two independent pipelines (Tswift and Eureka!) that agree. Prayer-bead bootstrap uncertainties are 1.6–2.4 s for planet b and 1.7–3.9 s for planet c — roughly twice the formal MCMC uncertainties, and far below the signal. The measured peak-to-peak TTV amplitudes are **~17 s for planet b and ~35 s for planet c**.

The known two-planet system cannot produce these numbers. The best two-planet ("bc") solution predicts peak-to-peak amplitudes of only **5.3 s (b) and 6.8 s (c)** — a factor of ~3 too small for b and ~5 too small for c — and a super-period of **84.6 days against an observed 105.46 days**. Its fit quality is poor (χ²/N = 13.8). A further strike against it: in a two-planet system the TTVs are generally expected to be anti-correlated, because energy and angular-momentum exchange drives the periods in opposite directions — and the current timings show no clear anti-correlation, although the authors note the baseline is too short to establish this either way.

### 3.2 The three-planet fits: one clear winner, 26 surviving orbits

Adding a third planet between b and c ("bdc" solution) reproduces the timings far better: peak-to-peak amplitudes of 27.3 s (b) and 24.8 s (c), χ²/N = 3.9, and the best information-criterion scores of the three configurations (ΔAIC = ΔBIC = 0 by construction). The best-fit candidate has period **4.416 (+0.011/−0.008) days**, mass **0.24 (+0.09/−0.10) Earth masses** assuming an Earth-like bulk density, implied radius **0.62 (+0.07/−0.10) Earth radii** — between Mars and Venus — equilibrium temperature 335 K, and a predicted transit depth of 1350 (+320/−400) ppm. An independent N-body check with TTVFast and a further check with NbodyGradient.jl converge on similar solutions (candidate mass ratios 6.4 × 10⁻⁶ and 9.3 × 10⁻⁶ respectively).

But the fit is not unique. A scan of the timing pattern found **26 families of possible orbits — 12 interior to planet c and 14 exterior — with interior periods from 4.0 to 6.9 days still plausible**. The alternative exterior solution ("bcd": period 18.53 ± 0.06 days, mass 0.15 Earth masses, radius 0.53 Earth radii, equilibrium temperature 208 K) fits planet c well but cannot reproduce planet b's timings, and scores ΔAIC = ΔBIC = 40.7 worse than the inner solution. The authors emphasise that their best fits are "representative solutions, rather than a definitive characterization."

Two further facts discipline any enthusiasm. First, the inner solution leans heavily on **two significantly non-zero transit times of planet b** (+8.7 s and +12.2 s in the Tswift reduction, confirmed by the independent Eureka! pipeline with no unusual outliers in the light curves). Second, an angular-momentum-deficit stability screen flags **34.1% of the inner-solution posterior samples as possibly unstable** (65.9% stable), against 15.8% unstable for the outer solution. The authors note such systems are not necessarily short-lived and need detailed simulations — but a one-in-three instability fraction is not a clean bill of health.

### 3.3 The rest of the data cannot see the candidate — and says so

The candidate is, by the paper's own numbers, invisible to every instrument except JWST timing:

- **TESS** is insensitive: the predicted transit depth (1350 ppm) is below the standard 7σ TESS detection threshold, and JWST phase coverage for 4–7-day orbits is only ~50–80% — a tilt of just ~1° against the other two orbits would keep the candidate from ever transiting.
- **Radial velocity** is hopeless at present precision: a 0.2-Earth-mass planet on a 4.4-day orbit moves the star by only ~0.4 m/s, against measurement uncertainties of 8–12 m/s — a factor of 20–30 below the noise.
- **The joint fit** (TESS photometry + ground-based transits + JWST light curves + radial velocities, with planet d added as a non-interacting body) **prefers the two-planet model by ΔBIC 54–67** — "strong evidence against" adding planet d on standard BIC scales — while the AIC, whose penalty does not scale with the number of data points, mildly favours three planets (ΔAIC ~ −6 to −19). The likelihood gain from adding planet d (Δln L = 10–16) comes entirely from the TESS and radial-velocity data, not the JWST timings.

This disagreement is the paper's most important result after the signal itself: **the evidence for LP 890-9 d lives entirely in the JWST timing data, and every other dataset is both blind to the candidate and, on BIC grounds, against it.** The posterior therefore hinges on a single question: are the two anomalous planet-b transit times astrophysical?

### 3.4 The historical base rate: 2 of 12

Lammers & Winn (2026) systematically reassessed all 12 published systems in which a non-transiting planet was claimed to be uniquely characterised from timing data alone. They found **compellingly unique solutions in only two**. The other ten were degenerate — the same timing signal could be reproduced by multiple combinations of perturber mass, period, eccentricity and phase, especially when the baseline was short or when short-timescale "chopping" structure was not detected.

Applied as a prior, the base rate is ~17% (2/12) that a TTV-only claim of this kind is uniquely determined. That does not refute LP 890-9 d — the JWST timing likelihood in its favour is strong within the timing data (ΔBIC 183.4 for the inner solution over the two-planet model) — but it sets the bar the follow-up evidence must clear, and it warns against treating a best-fit orbit as a discovered planet. The authors' own caution ("could change with additional data") is the correct posture; the base rate says it is also the historically normal outcome.

### 3.5 The coverage asymmetry: planet b is the bottleneck (new computation)

From the published periods and baselines, the two planets' timing records cover the 105.46-day super-period very unequally:

| Quantity | Planet b | Planet c |
|---|---|---|
| Orbital period (days) | 2.73 | 8.46 |
| JWST transits observed | 8 | 12 |
| Baseline spanned | 43 days | ~105 days (about one full cycle) |
| Fraction of one super-period covered | **~40%** | **~100%** |
| Transits per super-period | ~39 | ~12.5 |
| Share of one cycle's transits observed | ~21% (8 of ~39) | ~96% (12 of ~12.5) |

Planet c's timing record already traces approximately one full super-period; its cycle is measured. Planet b's record covers only 40% of the cycle, and only about one-fifth of the transits that occur within a single super-period have been timed. Two consequences follow. First, the expected b–c anti-correlation — the cleanest test of the two-planet model — cannot yet be established or refuted, exactly as the authors state. Second, the marginal information in the next planet-b transit is far higher than in the next planet-c transit: each additional b transit extends the short baseline and tests the two anomalous timings that carry the entire inner-planet fit, while additional c transits mostly re-trace a cycle already covered. Notably, the JWST observations of planet c from August to October 2026, which will lengthen c's timing record, include no transits of planet b — so, as the authors themselves note, they "cannot by themselves test the measurements that place planet d between the two known worlds."

### 3.6 The decisive test, stated as a protocol

The falsifier in the Abstract decomposes into three ordered tests:

1. **Extend planet b through one full super-period.** Observe NIRSpec/PRISM transits of planet b until its baseline spans ≥105.46 days (about 31 further transits at its 2.73-day period would cover a full cycle; in practice a well-spaced subset suffices to sample the cycle). If the extended record shows b–c anti-correlation with an 84.6-day super-period and amplitudes ≤7 s, the two-planet model is restored and LP 890-9 d is rejected. If instead the ~105-day cycle persists and the two anomalous b timings are confirmed as part of a coherent pattern, the candidate survives its hardest test.
2. **Search the predicted phases.** Observe at the transit phases predicted by the 26 degenerate orbital families, prioritising the phases where the families' predictions diverge most, until phase coverage reaches ≥95% for the favoured 4.0–6.9-day range. A null result at that coverage, combined with a failure of test 1, rejects the coplanar candidate; a detection confirms it and collapses the 26 families to one orbit.
3. **Third-pipeline check.** Subject the two anomalous planet-b visits to a third independent reduction. Both published pipelines agree, so this is unlikely to overturn the signal — but because the inner-planet fit leans on exactly two transit times, the cost of this check is negligible against its value.

Test 1 is the highest-value observation in the system and should be scheduled first. Test 2 is the confirmation. Test 3 is cheap insurance.

---

## 4. Discussion

### 4.1 Mechanism: why seconds of timing mean a planet

TTVs arise because planets exchange energy and angular momentum at conjunctions; near a mean-motion resonance the effect is amplified. LP 890-9 b (2.73 d) and the candidate d (4.42 d) sit near a 5:3 period ratio, and d and c (8.46 d) near 2:1 — the geometry in which small masses produce measurable timing shifts. The observed ~35 s shift in planet c is the dynamical fingerprint: the known two planets, with masses ~2.2–2.3 Earth masses in the three-planet fit, can mutually perturb each other by at most ~7 s. Something else must be pulling. The mechanism is secure physics; the identity of the puller is what is uncertain — a 0.24-Earth-mass planet is the best-fitting perturber, but the timing data alone cannot yet say whether that perturber is one planet on a 4.4-day orbit, another configuration among the 26 families, or (less likely, given two independent pipelines) a systematic in two transit times.

### 4.2 Comparison against the strongest incumbent

The incumbent is not "no planet" in the abstract — it is the specific two-planet model with the published masses and periods, which fails quantitatively: amplitudes too small by factors of 3–5, super-period wrong by 21 days, χ²/N = 13.8. The inner three-planet model beats it decisively *within the timing data* (ΔBIC 183.4). But the incumbent wins the joint fit (ΔBIC 54–67 for two planets), because the added data cannot see a 0.24-Earth-mass planet at all and BIC penalises its parameters anyway. The honest statement is therefore conditional: **if the JWST transit times are taken at face value, a third planet is strongly favoured; if all datasets are weighted equally under BIC, it is not.** That conditional is the finding, and any press release that drops either half of it is misleading.

### 4.3 What this changes if true

If LP 890-9 d is real, it is the smallest planet ever inferred around one of the coolest planet-hosting stars, found purely by timing — a proof that JWST multi-transit programmes can discover sub-Earth-mass worlds invisible to TESS and to radial velocity. It would also reshape the habitability assessment of planet c: a third planet between b and c changes the system's dynamical history, volatile delivery and long-term stability, and the 34% instability fraction in the current posterior would need to be resolved before any claim about c's long-term climate. If it is false, the lesson is equally valuable: a cautionary case, alongside the ten non-unique systems of Lammers & Winn, about the limits of TTV-only inference at short baselines — and a demonstration that two anomalous transit times can move a whole system interpretation.

### 4.4 Why this paper is not a summary

Stevenson et al. reported the signal and the fits. This paper adds: (i) the coverage asymmetry computation (§3.5), showing planet b — not planet c — is the bottleneck; (ii) the base-rate correction (§3.4), placing the claim against the 2-of-12 historical record; (iii) the information-criterion synthesis (§3.3), making explicit that the evidence lives only in the timing data; and (iv) an ordered, falsifiable test protocol (§3.6) with a named decision-maker and a concrete scheduling recommendation (§7). None of these appear in the source paper.

---

## 5. Limitations

1. **No re-reduction.** Every number in §3 comes from Stevenson et al. (2026). If their transit times contain an unrecognised systematic, this paper inherits it. The two-pipeline agreement mitigates but does not eliminate that risk.
2. **The 26-fold degeneracy is unresolved.** The favoured 4.416-day orbit is one representative solution; periods from 4.0 to 6.9 days remain plausible, and the exterior 18.53-day solution is not excluded by the timing data alone.
3. **The base rate is a small sample.** Lammers & Winn's 2-of-12 is twelve systems, not a population; JWST's second-level timing precision may genuinely improve on the Kepler-era record it summarises. The base rate is used here as a caution, not a measurement.
4. **The coverage arithmetic assumes the published super-period.** If the true super-period differs from 105.46 days, the fractions in §3.5 shift; the qualitative conclusion (b is far less covered than c) does not.
5. **Islamic canon gap.** The classical works cited (§1.1) were consulted through the verified literature map for this programme and standard references, not re-read in full from the Arabic manuscripts in this run: no complete modern English translation of Al-Biruni's *Al-Qanun al-Mas'udi* is readily available, and Al-Battani's *Kitab al-Zij* survives principally in Arabic and Latin versions. The Qur'anic verses cited (3:190, 67:3–4) are quoted in their standard wording. Nothing in this paper depends on an unexamined classical text.
6. **Stale digest.** The programme's daily research digest had no new edition after 14 November 2026; the literature sweep for this paper used targeted arXiv and journal checks on 3 December 2026. A paper published between the digest's last edition and this run, and not captured by those checks, could alter the context.
7. **Research-agent status.** The programme's installed research agents were not usable in this run: Mimosa's literature-synthesis smoke test remained incomplete (litellm patch verified, agent run stalled), and Co-Scientist remains blocked on authentication (the stored Gemini key reaches Google only as a URL `?key=` surrogate; the tool needs it in the Authorization header). No key was requested from the user and none was invented. The manuscript was therefore drafted from direct literature checks, as the standing plan provides.

---

## 6. Conclusion

LP 890-9 c arrives 35 seconds late, and no two-planet system can make it do that. A small world between the two known planets — 0.24 Earth masses, between Mars and Venus in size, on a 4.4-day orbit — fits the JWST timings far better than anything else yet tried. But 26 orbits still fit, a third of the favoured solutions look unstable, the rest of the data cannot see the candidate and formally prefers that it not exist, and history says only 2 of 12 timing-only planet claims survive uniqueness scrutiny. The claim is therefore a strong hypothesis, not a discovery. The way to settle it is cheap and specific: point JWST at planet b, not planet c, until b's timing record spans one full 105.46-day cycle. Until that is done, LP 890-9 d should be called what it is — a candidate — and the 35 seconds should be treated as what they are: an invitation to look again.

---

## 7. Policy implications

**Decision-maker:** the Space Telescope Science Institute (STScI) JWST Time Allocation Committee, and the GO programme 7073 team (PIs Lustig-Yaeger & Stevenson).

**The exact change:** in the next JWST cycle, prioritise NIRSpec/PRISM transits of **planet b** over further transits of planet c for LP 890-9, until planet b's timing baseline spans at least one full 105.46-day super-period; and require that the 26-family transit ephemeris for the candidate be published openly (with the transit-time table) before any further "third planet" claim about this system is repeated in a press release. **The falsifier for this recommendation:** if the August–October 2026 planet-c data, once published, already show the c TTV cycle breaking from the 105-day pattern, the premise of the test changes and the recommendation should be revisited rather than executed blindly.

**The Islamic principle:** public telescope time is a trust (*amanah*), and its allocation is a matter of consultation (*shura*, Qur'an 42:38) and public benefit (*maslaha*). Spending a scarce public good where the evidence value per observation is highest — planet b, whose baseline is 40% covered — rather than where the headline is already written, is the stewardship the principle requires. The repeated-observation command of Qur'an 67:3–4 ("return your vision twice again") is the same rule in the language of the observer: do not settle a claim about the heavens on a partial look.

---

## 8. References

1. Stevenson, K. B., Fu, G., Sotzen, K. S., May, E. M., Palethorpe, L., Lustig-Yaeger, J., Johnson, T. M., Agol, E., Bennett, K. A., Gascón, C., Sing, D. K., Valenti, J. A., & Wakeford, H. R. (2026). Evidence for LP 890-9 d via Transit Timing Variations. *The Astrophysical Journal Letters*, 1012, L45. doi:10.3847/2041-8213/aec00a. Preprint: arXiv:2609.05312.
2. Delrez, L., et al. (2022). Two temperate super-Earths transiting a nearby late-type M dwarf. *Astronomy & Astrophysics*, 667, A59. (Discovery of LP 890-9 b and c.)
3. Lammers, C., & Winn, J. (2026). TTV-Not-So-Fast: Uniqueness and Degeneracy in Perturbing Planet Parameters. arXiv:2604.16297. (Cited and summarised in Stevenson et al. 2026; 12 published TTV-only systems reassessed, 2 compellingly unique.)
4. Ibn al-Haytham (c. 1011–1021). *Kitab al-Manazir* (Book of Optics), 7 vols. — the experimental method. (Consulted via the programme's verified Islamic-thought literature map; full Arabic text not re-read in this run.)
5. Al-Biruni (c. 1030s). *Al-Qanun al-Mas'udi*. — precision measurement of the heavens. (Consulted via the programme's verified literature map; no complete modern English translation readily available — see §5.5.)
6. Al-Battani (c. 900). *Kitab al-Zij* (astronomical tables). (Consulted via the programme's verified literature map.)
7. The Holy Qur'an 3:190; 67:3–4. (Standard wording; cited as primary source for the observation principle in §1.1 and §7.)

---

## 9. Data availability

No new observational data were produced. All quantitative results in §3 are taken from Stevenson et al. (2026), journal version (doi:10.3847/2041-8213/aec00a) and open preprint arXiv:2609.05312v2, both publicly accessible. The coverage computations in §3.5 use only the published periods (2.73 d, 8.46 d) and super-period (105.46 d) and are reproducible by division from the numbers in Table 3 and §III.2.2 of that paper. No code, dataset or catalogue is withheld; there is nothing further to deposit.

---

*AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent verification. Never submit or publish anywhere without the author's full read-through and approval. No professor named in this paper's method standard has endorsed it; the Harvard/MIT/Oxford scholars of the programme's method brief are the standard, not co-authors.*
