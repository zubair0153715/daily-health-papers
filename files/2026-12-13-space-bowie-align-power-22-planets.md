# Seven Hot Jupiters Cannot Yet Read Their Own Migration History: A Power Calculation for the BOWIE-ALIGN Carbon-to-Oxygen Test

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent verification.**

**Author:** Zubair Ali, Pharm-D student, SMBBMU Larkana (ORCID 0009-0001-5921-7509)
**Drafting assistant:** Lapis (AI)
**Date:** 13 December 2026 · **Field:** Space (astronomy / exoplanets)

## Abstract

The BOWIE-ALIGN programme (JWST GO 3838) compared NIRSpec/G395H transmission spectra of seven hot Jupiters — three on orbits aligned with their stars' spin, four misaligned — to test whether atmospheric carbon-to-oxygen ratio (C/O) records migration history (Ahrer et al. 2026, *MNRAS* 554, stag2026; Kirk et al. 2026, *MNRAS* 554, stag1933). Formation models predict aligned (disc-migrated) and misaligned (high-eccentricity-migrated) planets can differ by up to ΔC/O ≈ 0.18 (Penzlin et al. 2024, *MNRAS* 535, 171–186). The observed sample found C/O ≲ 0.6 for all seven planets and no significant aligned–misaligned difference. This paper asks the prior question: could seven planets ever have detected the predicted effect? Using the six published individual C/O constraints tabulated by Ahrer et al. (2026, Table 1), I estimate a per-planet total scatter of σ ≈ 0.12–0.18 in C/O. A standard two-sample power calculation then gives the present 3-vs-4 design only ~26–50% power (≈35% at σ = 0.15) to detect ΔC/O = 0.18 at α = 0.05, and a minimum detectable effect at 80% power of ≈0.32 — nearly twice the largest predicted signal. Detecting ΔC/O = 0.18 with 80% power requires **11 planets per group, 22 in total**, at σ = 0.15 (7 per group at σ = 0.12; 16 per group at σ = 0.18). **Falsifiable claim:** an expanded, homogeneous BOWIE-ALIGN-style sample of ≥11 aligned and ≥11 misaligned hot Jupiters around stars above the Kraft break, analysed with one retrieval setup, will either detect |ΔC/O| ≥ 0.18 or exclude it at 95% confidence. **Named falsifier:** if such a sample instead returns |ΔC/O| < 0.09 with a 95% interval excluding 0.18, the maximal Penzlin et al. migration–composition signal is ruled out and C/O must be abandoned as a migration tracer at G395H precision. The clean number is **22 planets** — roughly triple the present sample.

**Keywords:** exoplanets; hot Jupiters; JWST; atmospheric composition; C/O ratio; statistical power; planet migration; BOWIE-ALIGN

## 1. Introduction

Hot Jupiters almost certainly did not form where they now orbit. Core-accretion and gravitational-instability models both struggle to build a gas giant within a few hundredths of an astronomical unit of its star, so these planets are understood to have formed farther out in the protoplanetary disc and migrated inward — either smoothly through the disc, which preserves alignment between the planetary orbit and the stellar spin, or violently after disc dispersal through high-eccentricity migration, which can leave the orbit strongly misaligned (Ahrer et al. 2026 and references therein).

If the two migration routes feed a planet different material — disc migrants sweeping up oxygen-rich inner-disc solids, high-eccentricity migrants accreting farther out — then atmospheric composition should differ between the two populations. The carbon-to-oxygen ratio is the standard tracer, because C/O in disc gas and solids changes across the volatile ice lines (Öberg, Murray-Clay & Bergin 2011; Madhusudhan, Amin & Kennedy 2014, as cited in Ahrer et al. 2026). Penzlin et al. (2024) modelled this over a broad parameter space for the BOWIE-ALIGN survey design and found relative aligned–misaligned differences up to ΔC/O ≈ 0.18, largest at high metallicity, with the sign depending on whether accreted silicates evaporate or rain out.

BOWIE-ALIGN was designed to test exactly this. It selected hot Jupiters with precisely measured sky-projected obliquities around F stars above the Kraft break, where the absence of a deep convective envelope makes tidal realignment inefficient, so today's obliquity should retain the primordial migration signature (Kirk et al. 2024, *RAS Techniques and Instruments* 3, 691; Ahrer et al. 2026). In December 2026 the programme published its complete seven-planet sample in two companion papers: a homogeneous retrieval analysis (Ahrer et al. 2026, arXiv:2612.07155) and a model-independent spectral-colour analysis (Kirk et al. 2026, arXiv:2612.07154).

Their headline results are twofold. First, all seven planets have sub-solar to solar C/O (≲ 0.6) with metallicities spanning 0.5–30× solar, indicating substantial solid (planetesimal) enrichment regardless of migration pathway. Second, the aligned and misaligned populations do not differ significantly in retrieved C/O, although the colour analysis finds misaligned planets show larger CO₂−L and SO₂−L colours on average, consistent with higher metallicity and greater scatter, while clustering does not cleanly recover the obliquity division.

A null result is only as informative as the design's power to have found the effect. Neither companion paper reports a formal power or minimum-detectable-effect calculation for the ΔC/O = 0.18 prediction. That is the gap this paper fills. It is a design calculation, not a new observation: every input number is taken from the published BOWIE-ALIGN tables, and the arithmetic is fully reproducible from the text.

The Islamic astronomical tradition is relevant here as method, not decoration. Ibn al-Haytham's *Kitab al-Manazir* (Book of Optics, c. 1011–1021) is a founding text of the experimental method — hypothesis, controlled observation, and willingness to let the measurement overrule authority — and Al-Biruni's *Al-Qanun al-Mas'udi* (c. 1030s) exemplifies precision measurement with stated uncertainty. A power calculation is the modern form of the same discipline: state, before spending scarce telescope time, what effect size the experiment can and cannot see.

## 2. Methods

### 2.1 Analysis plan (stated before results)

1. Extract the individual-planet C/O constraints published for the BOWIE-ALIGN sample.
2. Estimate per-planet total scatter σ (measurement uncertainty plus intrinsic population diversity) from those constraints.
3. Compute (a) the power of the present 3-aligned vs 4-misaligned design to detect ΔC/O = 0.18, (b) its minimum detectable effect at 80% power, and (c) the per-group sample size required for 80% power at ΔC/O = 0.18, 0.12 and 0.09.
4. Report sensitivity across σ = 0.10–0.20 rather than a single point estimate.

### 2.2 Data

Ahrer et al. (2026, Table 1) tabulate the individual-study C/O constraints (NIRSpec/G395H only) for six of the seven planets; WASP-17b's individual study was still in preparation and no C/O value is tabulated, so it is excluded from the scatter estimate (the design calculation itself uses the full 3-vs-4 split).

| Planet | Population | Published C/O | Source study (via Ahrer et al. 2026, Table 1) |
|---|---|---|---|
| KELT-7b | Aligned | 0.43–0.74 | Ahrer et al. 2025b |
| TrES-4b | Aligned | 0.30–0.42 | Meech et al. 2025 |
| NGTS-2b | Aligned | 0.38–0.61 | Fairman et al. 2026 |
| WASP-94Ab | Misaligned | 0.49 (+0.08/−0.13) | Ahrer et al. 2025a |
| WASP-15b | Misaligned | 0.53 (+0.09/−0.15) | Kirk et al. 2025 |
| HAT-P-30b | Misaligned | 0.16–0.45 | Claringbold et al. 2026 |

### 2.3 Scatter estimate

For each planet I take the interval midpoint (or published central value) and the interval half-width as an approximate 1σ measurement uncertainty. This is an approximation: the published intervals come from different retrieval setups in the individual studies, and Ahrer et al. (2026) show C/O precision is limited by retrieval degeneracies over the G395H wavelength range (2.8–5.2 µm) and by intra-sample diversity. The calculation therefore brackets σ rather than pretending to know it exactly. Two components matter: measurement uncertainty (mean half-width across the six planets ≈ 0.12) and intrinsic scatter of the midpoints (standard deviation ≈ 0.10). If these were independent, total σ ≈ √(0.12² + 0.10²) ≈ 0.16. Because the midpoint scatter already contains measurement noise, simple quadrature double-counts; I adopt σ = 0.15 as the central case and report 0.10–0.20 as the sensitivity range.

### 2.4 Power formulae

For a two-sided two-sample comparison at α = 0.05 with equal group sizes n and common scatter σ, the required size per group for power 1 − β against effect Δ is

n = 2 (z₁₋α/2 + z₁₋β)² σ² / Δ²,

with z₀.₉₇₅ = 1.960 and z₀.₈₀ = 0.842. For the existing unequal design (n₁ = 3, n₂ = 4), the standard error of the difference is SE = σ√(1/3 + 1/4), power is Φ(Δ/SE − 1.960) + Φ(−Δ/SE − 1.960), and the minimum detectable effect at 80% power is MDE₈₀ = (1.960 + 0.842)·SE. These normal approximations are optimistic for such small samples (a t-based calculation would give lower power and larger required n), so the required sample sizes below are lower bounds.

### 2.5 Causal identification

**Association only.** Obliquity is not randomly assigned; aligned and misaligned planets may differ in stellar properties, planet mass, equilibrium temperature and disc environment. The Kraft-break selection removes one known confounder (tidal realignment masquerading as disc migration), but no design of this type identifies a causal effect of migration route on composition without further assumptions. The claim tested here is associational: whether the two populations' C/O distributions differ by the predicted amount.

## 3. Results

### 3.1 The observed difference is small — and imprecisely known

Midpoints of the aligned constraints (0.585, 0.360, 0.495) average 0.480; central values of the misaligned constraints (0.49, 0.53, 0.305) average 0.442. The observed aligned-minus-misaligned difference is therefore ≈ +0.04, with the opposite sign to the evaporated-silicate branch of the Penzlin et al. (2024) prediction and far inside the uncertainty. All six values lie at or below ≈ 0.6, consistent with the homogeneous-retrieval conclusion of Ahrer et al. (2026) that the full population shows sub-solar to solar C/O indicative of solid accretion. The shared result — solid enrichment in both populations — is the robust finding; the population difference is not yet measurable.

### 3.2 The present design is underpowered for its own prediction

At σ = 0.15, the 3-vs-4 design has SE ≈ 0.115 on the difference, power ≈ 35% against ΔC/O = 0.18, and MDE₈₀ ≈ 0.32. Across the plausible scatter range:

| σ (per planet) | Power of 3 vs 4 vs Δ = 0.18 | MDE at 80% power |
|---|---|---|
| 0.12 | ≈ 50% | 0.26 |
| 0.15 | ≈ 35% | 0.32 |
| 0.18 | ≈ 26% | 0.39 |

In words: even if the maximal predicted effect were real, the present sample would miss it about two times in three. The published null therefore cannot distinguish "no migration–composition connection" from "connection at the predicted size, unseen."

### 3.3 Required sample size

Planets required per group (total in parentheses) for 80% power, α = 0.05 two-sided:

| σ | Δ = 0.18 (max predicted) | Δ = 0.12 | Δ = 0.09 (half-max) |
|---|---|---|---|
| 0.10 | 5 (10) | 11 (22) | 20 (40) |
| 0.12 | 7 (14) | 16 (32) | 28 (56) |
| **0.15** | **11 (22)** | **25 (50)** | **44 (88)** |
| 0.18 | 16 (32) | 36 (72) | 63 (126) |
| 0.20 | 20 (40) | 44 (88) | 78 (156) |

The central estimate is **22 planets total** to test the maximal prediction, and 50–88 total if the true effect is two-thirds to one-half of the maximum. Kirk et al. (2024) identified 16 hot Jupiters passing the BOWIE-ALIGN selection criteria (precise obliquity, F-star host above the Kraft break, favourable transmission-spectroscopy metric), of which eight were in the original survey design. Even observing all 16 known suitable targets would fall short of the 22 needed at σ = 0.15 — unless per-planet precision improves (reducing σ toward 0.10, where 10 total suffice) or the selection criteria are widened with the confounding that entails.

### 3.4 Comparison against the strongest incumbent

The incumbent interpretation is the companion papers' own: solid enrichment dominates both populations, metallicity (via spectral colours) may differ while C/O does not measurably, and larger samples are needed (Kirk et al. 2026). This calculation agrees and quantifies "larger": not two or three more planets, but a tripling for the C/O test specifically. It also identifies the cheaper lever — per-planet precision. Halving σ from 0.15 toward 0.075 would quarter the required sample; the retrieval-degeneracy analysis of Ahrer et al. (2026) (chemistry assumptions, detector offsets, G395H noise properties, including their recommendation to inflate PandExo uncertainties by a factor 1.22) is therefore not a technical footnote but the binding constraint on the science.

## 4. Discussion

### 4.1 Mechanism

The causal chain under test is: migration route → reservoir of accreted solids (inner-disc oxygen-rich silicates vs outer-disc material) → atmospheric C/O and metallicity. Each link is separately testable. The first link is supported by the obliquity distribution itself and the Kraft-break argument. The second is where the current data bite: both populations show the solid-enrichment signature (sub-solar C/O, super-solar metallicity in the colour analysis), which means planetesimal accretion is common to both routes and may swamp the differential signal. The third link — measurement — is limited by G395H retrieval degeneracies: the band covers part of the H₂O feature and the CO₂/CO features, but C/O and metallicity trade against each other and against clouds and detector offsets.

The colour result (misaligned planets more metal-rich on average, with greater scatter) is mechanistically interesting precisely because metallicity may be the more sensitive observable: if high-eccentricity migrants plough through more planetesimal material, total solid mass accreted could differ even when the C/O of that material does not. A future design should power for metallicity as a co-primary endpoint, not C/O alone.

### 4.2 What would change the conclusion

Three developments would falsify or supersede this paper's claim: (1) a homogeneous re-retrieval of the seven spectra yielding per-planet σ ≤ 0.08, which would make the present sample adequate and the null informative; (2) an expanded sample reaching 11 per group that finds |ΔC/O| < 0.09 excluding 0.18, ruling out the maximal model; (3) a revised formation model in which the predicted ΔC/O is ≪ 0.09 for all plausible parameters, making the test moot at any feasible sample size. Conversely, detection of ΔC/O ≈ 0.18 with the predicted sign at high metallicity would confirm the migration–composition connection and identify silicate behaviour during accretion.

### 4.3 Limitations

1. **Approximate inputs.** Published intervals from heterogeneous individual-study retrievals are treated as 1σ uncertainties; the homogeneous Ahrer et al. (2026) posteriors would be preferable but are not fully tabulated in the sources available to this draft. The σ sensitivity table is the mitigation.
2. **Normal approximation.** With n = 3–4 per group, exact t-based power is lower and required n larger; all sample sizes here are lower bounds.
3. **WASP-17b excluded** from the scatter estimate (no tabulated C/O); including it could shift σ modestly.
4. **Confounding.** Association only: stellar metallicity, planet mass and equilibrium temperature differ across the sample (e.g. KELT-7b at T_eq ≈ 2028 K vs WASP-94Ab at ≈ 1604 K) and are not adjusted for; a larger sample should pre-register covariate adjustment or matching.
5. **Islamic canon gap.** Ibn al-Haytham's *Kitab al-Manazir* and Al-Biruni's *Al-Qanun al-Mas'udi* are cited from the verified literature map (titles, dates, subject); full English translations of both works were not available to this run, and no quotation from either is used. Undigitised classical astronomical manuscripts (e.g. in the Süleymaniye and Dar al-Kutub collections) were not accessible and are not claimed as read.
6. **Digest gap.** The local daily research digest series ends 14 November 2026; the literature sweep for this paper therefore rests on targeted searches of the primary journal and arXiv records rather than the digest.

## 5. Policy implications

**Decision-maker:** the JWST Time Allocation Committee (Space Telescope Science Institute) and proposers of hot-Jupiter atmosphere surveys. **Exact change:** proposals claiming to test migration–composition connections should be required to state, in the proposal, the predicted effect size, the assumed per-planet scatter with its source, and the resulting power — and population-composition proposals below 80% power for their own predicted effect should be allocated only if they also deliver the precision improvement (broader wavelength coverage, e.g. adding shorter-wavelength H₂O bands, or repeat transits) that brings σ down. Concretely, a BOWIE-ALIGN extension should target ≥11 aligned and ≥11 misaligned systems under one homogeneous retrieval, or demonstrate σ ≤ 0.10, before claiming a C/O test. If an 11-vs-11 sample excludes ΔC/O = 0.18, reverse this: stop allocating G395H-only time to the C/O migration test and redirect to metallicity/colours and wider-band instruments.

**Islamic principle:** *khilafah* — stewardship of a trust (Qur'an 2:30, where humankind is placed on earth as khalifah; see also Seyyed Hossein Nasr, *Man and Nature: The Spiritual Crisis of Modern Man*, 1968, on nature and knowledge as a trust rather than a resource to exhaust). JWST time is a finite public trust; spending it on designs that cannot answer their stated question is a stewardship failure, and the remedy — honest power accounting before allocation — is also *maslaha* (public interest) in Al-Shatibi's sense (*Al-Muwafaqat fi Usul al-Shari'a*, systematising the maqasid al-shariah): secure the benefit, prevent the waste. This aligns with, and does not replace, the statistical argument.

## 6. Conclusion

BOWIE-ALIGN's seven hot Jupiters robustly show solid enrichment in both migration populations, but the sample is roughly one-third the size needed to test the predicted C/O difference of 0.18: power ≈ 35%, minimum detectable effect ≈ 0.32, requirement **22 planets** (11 per group) at current precision. The null result is therefore uninformative about the migration–composition connection, not evidence against it. The path forward is a pre-registered, homogeneous 11-vs-11 sample — or a precision improvement that shrinks σ — with metallicity as co-primary endpoint. Until then, C/O at G395H precision cannot yet read a hot Jupiter's migration history.

## References

- Ahrer, E.-M., et al. 2026, "BOWIE-ALIGN: comparing the atmospheric composition of seven hot Jupiters using retrievals on JWST NIRSpec/G395H spectra", *Monthly Notices of the Royal Astronomical Society*, 554, stag2026. doi:10.1093/mnras/stag2026. arXiv:2612.07155.
- Kirk, J., et al. 2026, "BOWIE-ALIGN: insights into gas giant formation from the colours of aligned and misaligned hot Jupiters", *Monthly Notices of the Royal Astronomical Society*, 554, stag1933. doi:10.1093/mnras/stag1933. arXiv:2612.07154.
- Kirk, J., et al. 2024, "BOWIE-ALIGN: A JWST comparative survey of aligned versus misaligned hot Jupiters to test the dependence of atmospheric composition on migration history", *RAS Techniques and Instruments*, 3(1), 691.
- Penzlin, A. B. T., et al. 2024, "BOWIE-ALIGN: how formation and migration histories of giant planets impact atmospheric compositions", *Monthly Notices of the Royal Astronomical Society*, 535, 171–186. doi:10.1093/mnras/stae2362.
- Max Planck Institute for Astronomy 2026, "New light on the formation of Hot Jupiters", research news release, December 2026. https://www.mpia.de/news/science/2026-11-bowie-ahrer
- Ibn al-Haytham, *Kitab al-Manazir* (Book of Optics), c. 1011–1021 (7 vols) — cited via the programme's verified Islamic literature map; no quotation used.
- Al-Biruni, *Al-Qanun al-Mas'udi*, c. 1030s — cited via the same map; no quotation used.
- Al-Shatibi, *Al-Muwafaqat fi Usul al-Shari'a* (English trans. Nyazee, Garnet, 2012) — maqasid/maslaha framework, via the same map.
- Nasr, S. H. 1968, *Man and Nature: The Spiritual Crisis of Modern Man*.
- Qur'an 2:30 (khilafah).

*Individual-planet C/O values are as tabulated in Ahrer et al. (2026, Table 1), attributing KELT-7b to Ahrer et al. 2025b, TrES-4b to Meech et al. 2025, NGTS-2b to Fairman et al. 2026, WASP-94Ab to Ahrer et al. 2025a, WASP-15b to Kirk et al. 2025, and HAT-P-30b to Claringbold et al. 2026. No other numerical values are introduced.*

## Data availability

All input numbers are reproduced in Table form in §2.2 from Ahrer et al. (2026, Table 1). The power arithmetic uses the closed-form formulae in §2.4 (z₀.₉₇₅ = 1.960, z₀.₈₀ = 0.842) and can be reproduced with any statistics package or by hand; no new observations, code, or unpublished data were used. Research agents (Mimosa, Co-Scientist, Denario, EvoScientist) were not used: per the install log of 1 Nov 2026 they remain blocked on API-key authentication, and no key was available in this run.
