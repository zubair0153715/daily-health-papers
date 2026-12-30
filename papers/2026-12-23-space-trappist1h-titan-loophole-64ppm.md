# The Titan Loophole on TRAPPIST-1 h Is 64 Parts per Million Wide: Why a Flat JWST Spectrum Cannot Yet Rule Out a Heavy Atmosphere

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent verification.**

Author: Zubair Ali, Pharm-D student, SMBBMU Larkana (ORCID 0009-0001-5921-7509)
Drafting assistant: Lapis
Date: 23 December 2026
Field: Space (astronomy / exoplanets)

## Abstract

On 17 December 2026, Peacock et al. (arXiv:2612.29605) reported JWST/NIRSpec-PRISM transit spectroscopy of TRAPPIST-1 h: two transits separated by 150 days, a flat spectrum as the best-fitting scenario, clear-sky low-mean-molecular-weight atmospheres ruled out up to ~1000× solar metallicity — but an N₂/CH₄-rich Titan-like atmosphere not conclusively excluded. This paper quantifies that loophole from first principles. Using published planet parameters (radius 0.755 ± 0.014 R⊕, mass 0.326 ± 0.020 M⊕, equilibrium temperature 171.7 ± 1.7 K) and stellar radius 0.1192 ± 0.0013 R☉, we compute surface gravity 5.62 m s⁻² (16–84% range 5.22–6.02), a Titan-like (mean molecular weight 27.8) pressure scale height of 9.1 km (8.5–9.8 km), and a transmission signal of 12.8 ppm per scale height (11.8–14.0 ppm). Even a generous five-scale-height spectral feature from clear Titan-like air is therefore only **~64 ppm (59–70 ppm)** — twelve times smaller than the ~773 ppm five-scale-height feature of a hydrogen-dominated atmosphere (μ = 2.3), which is the class of atmosphere the new data do rule out. **Falsifiable claim:** a clear, Titan-like N₂/CH₄ atmosphere on TRAPPIST-1 h at ~172 K cannot produce a methane-band transmission feature larger than ~70 ppm, and must produce one of order tens of ppm if methane is present at Titan-like abundance and the sky is clear. **Falsifiers:** (i) a stacked spectrum detecting a CH₄ feature above ~150 ppm would falsify the clear Titan-like-at-equilibrium-temperature model (it would require a much hotter or much lighter atmosphere); (ii) a stacked spectrum reaching ≤13 ppm per-bin precision with no feature would falsify the clear Titan-like model in the other direction, leaving only bare rock or a hazy/cloudy heavy atmosphere. Causal identification: **association only** in the observational sense — this is a deterministic physical calculation from measured parameters, not a causal experiment; its predictions are, however, directly testable by a named observation. One clean number: **64 ppm** — the full width of the Titan loophole.

## Keywords

TRAPPIST-1 h; JWST; NIRSpec; exoplanet atmospheres; Titan; scale height; transmission spectroscopy; mean molecular weight

## Introduction

TRAPPIST-1 is an ultracool dwarf hosting seven Earth-size transiting planets (Gillon et al. 2017). The outermost, TRAPPIST-1 h, is the smallest and coldest of the seven: orbital period 18.77 days, equilibrium temperature near 172 K, receiving roughly an eighth of the stellar flux Earth receives. It is, in temperature, closer to Titan (surface ~94 K) and to Earth's south pole than to any temperate "habitable zone" world.

Peacock et al. (2026, arXiv:2612.29605, submitted 17 December 2026) presented two JWST/NIRSpec-PRISM transits of planet h, separated by 150 days, with joint modelling of the transits, stellar limb darkening, a bright flare in the second visit (temperature ~6100 K, bolometric energy ~10³² erg), and instrumental systematics. Their headline result is double-edged: forward models and retrievals favour a flat spectrum, and clear-sky low-mean-molecular-weight atmospheres are ruled out up to ~1000× solar metallicity — yet neither approach can conclusively exclude an N₂/CH₄-rich Titan-like atmosphere.

That caveat is usually read qualitatively ("a heavy atmosphere might still hide"). This paper makes it quantitative. The question is not whether the spectrum is flat — it is, at current precision — but how flat a Titan-like atmosphere *must* look on this specific planet, and therefore what precision a future observation needs to close the loophole in either direction. The answer turns on one piece of physics: transmission feature size scales inversely with mean molecular weight, and TRAPPIST-1 h combines a small radius, moderate gravity, and low temperature in a way that shrinks heavy-atmosphere features to tens of parts per million.

The Islamic canon is relevant here as method, not as evidence. Ibn al-Haytham's *Kitab al-Manazir* (Book of Optics, c. 1011–1021), Book VII on refraction, treated the atmosphere as a physical layer with finite depth — explaining twilight by refraction of sunlight with the Sun below the horizon (commonly summarised as ~19° below the horizon) and estimating atmospheric height from it. The move this paper makes is the same in structure: turn "there might be air" into a number for how thick, how heavy, and how visible that air must be, then let observation decide. Al-Biruni's *Al-Qanun al-Mas'udi* (c. 1030s) and Al-Battani's *Kitab al-Zij* (c. 900) set the companion standard: precision measurement as a discipline in itself. None of these works is evidence about TRAPPIST-1 h; they are the hypothesis-and-measurement tradition this calculation follows.

## Methods

Analysis plan, stated before results:

1. Take planet parameters from the published record: radius 0.755 ± 0.014 R⊕, mass 0.326 ± 0.020 M⊕, period 18.772866 ± 0.000214 d, equilibrium temperature 171.7 ± 1.7 K (values as compiled from Agol et al. 2021 and subsequent catalogues; Agol et al. measured the seven planets' masses to 3–5% precision). Stellar radius 0.1192 ± 0.0013 R☉ (Agol et al. 2021, after Mann et al.).
2. Compute surface gravity g = GM_p/R_p².
3. Compute pressure scale height H = kT/(μ m_u g) at T = T_eq for five compositions: H₂-dominated (μ = 2.3), CH₄ (μ = 16), Titan-like N₂/CH₄ (μ = 27.8, matching Titan's ~94.2% N₂ / 5.65% CH₄ lower atmosphere), pure N₂ (μ = 28), and CO₂ (μ = 44).
4. Compute transmission signal per scale height, Δ ≈ 2R_pH/R_★², and a five-scale-height feature amplitude as a generous clear-sky upper envelope (strong bands in clear atmospheres typically span a few scale heights; five is deliberately generous to the atmosphere hypothesis).
5. Propagate uncertainties by Monte Carlo (200,000 draws, Gaussian in radius, mass, stellar radius, temperature; seed fixed and reported in Data availability).
6. Compute Jeans escape parameters λ = GM_p μ m_u/(kT_exo R_p) for H₂, CH₄ and N₂ at illustrative exobase temperatures 172, 500 and 1000 K, to test whether thermal escape alone can remove a heavy atmosphere.
7. Convert the predicted feature size into an observing requirement: stacked per-bin precision needed for a 5σ detection, and transit counts under explicitly labelled illustrative per-transit noise scenarios (50–300 ppm per bin). These scenarios are arithmetic illustrations, **not** claimed NIRSpec-PRISM noise figures, which this run did not extract from the Peacock et al. full text.

Literature sweep: the latest available daily research digest (2026-11-14; the digest series has not updated since — a stated gap) plus targeted December 2026 arXiv checks, which returned Peacock et al. (arXiv:2612.29605, TRAPPIST-1 h), Alderson et al. (arXiv:2612.27513, HAT-P-11b), and Albanese et al. (arXiv:2612.25319, PLATO yield) as the freshest relevant works. Research agents (Mimosa, Co-Scientist, Denario, EvoScientist) were not used: per the install log they remain blocked on API-key authentication, and no key was requested or invented. Islamic canon sweep: Ibn al-Haytham, *Kitab al-Manazir* Book VII (refraction, twilight, atmospheric depth) as method ancestor; Al-Biruni, *Al-Qanun al-Mas'udi*, and Al-Battani, *Kitab al-Zij*, for the precision-measurement standard; Seyyed Hossein Nasr, *Man and Nature* (1968), and Nidhal Guessoum, *Islam's Quantum Question* (2011), for the stewardship framing used in Policy implications. Gaps are named in Limitations.

## Results

**Gravity and geometry.** Nominal surface gravity is 5.62 m s⁻² (Monte Carlo median 5.61; 16–84% range 5.22–6.02 m s⁻²), about 57% of Earth's. Planet radius is 4,810 km against a stellar radius of 82,927 km, giving a geometric transit depth of ~3,364 ppm. The atmosphere's spectral signature is a small modulation on top of that depth.

**Scale heights and feature sizes.** At 171.7 K:

| Atmosphere | μ | Scale height H | Signal per H | Five-H feature |
|---|---|---|---|---|
| H₂-dominated | 2.3 | 110.5 km | 154.6 ppm | ~773 ppm |
| CH₄ | 16 | 15.9 km | 22.2 ppm | ~111 ppm |
| Titan-like N₂/CH₄ | 27.8 | 9.1 km | 12.8 ppm | **~64 ppm** |
| N₂ | 28 | 9.1 km | 12.7 ppm | ~63 ppm |
| CO₂ | 44 | 5.8 km | 8.1 ppm | ~40 ppm |

Monte Carlo for the Titan-like case: H = 9.1 km (8.5–9.8 km), signal 12.8 ppm per scale height (11.8–14.0 ppm), five-H feature 64 ppm (59–70 ppm). For comparison, Titan itself — same composition, but surface gravity only 1.352 m s⁻² and surface temperature ~93.7 K — has a surface scale height of ~20.7 km, more than twice as extended. TRAPPIST-1 h is warmer than Titan but pulls its air down four times harder; gravity wins, and the atmosphere is compressed.

**The asymmetry is the result.** The class of atmosphere Peacock et al. rule out (clear, low mean molecular weight) would produce features of order 773 ppm over five scale heights — more than ten times the Titan-like signal. A flat spectrum at precision sufficient to kill the hydrogen case is therefore *expected* even if a full Titan-like atmosphere is present. "Flat" and "airless" are not synonyms on this planet; they differ by at most ~64 ppm.

**Retention mechanism.** Escape velocity is 7.35 km s⁻¹. Jeans parameters: for N₂, λ = 529 at 172 K, 182 at 500 K, 91 at 1000 K; for CH₄, λ = 302 / 104 / 52; for H₂, λ = 38 / 13 / 6.5. Thermal (Jeans) escape is utterly negligible for nitrogen and methane even under a hot-exobase assumption, while hydrogen becomes marginal at high exobase temperature. So if TRAPPIST-1 h lacks a heavy atmosphere, thermal escape did not remove it — the loss, if any, must have been non-thermal (stellar-wind stripping, photochemical loss, impact erosion, or never accreted/outgassed). Conversely, nothing in thermal physics forbids a Titan-like envelope surviving to the present. A 1-bar atmosphere would mass only ~5.2 × 10¹⁸ kg, about 2.7 × 10⁻⁶ of the planet's mass — a trace constituent by mass, undetectable in the mass–radius relation.

**Observing requirement.** A 5σ detection of a 64 ppm feature in a single spectral bin requires stacked precision ≤12.8 ppm per bin — exactly one scale height's worth of signal, a memorable coincidence of the numbers. Under illustrative per-transit per-bin noise scenarios, the required transit count for a single-bin 5σ detection is ~15 transits at 50 ppm, ~61 at 100 ppm, ~245 at 200 ppm, ~550 at 300 ppm. At the 18.77-day period, even observing every transit, 61 transits span ~3.1 years. Combining multiple bins across a methane band improves this by roughly the square root of the number of independent bins, but stellar contamination — the very effect Peacock et al. had to model, with markedly different spectra in two visits 150 days apart and a flare in the second — does not average down as cleanly as photon noise. The honest summary: closing the Titan loophole is a multi-cycle stacking programme with pre-registered stellar-contamination handling, not a single visit.

**Comparison against the strongest incumbent.** The incumbent explanation is bare rock (or a surface with no appreciable atmosphere), which Peacock et al. find best-fitting. Bare rock predicts a feature amplitude of exactly 0 ppm; clear Titan-like air predicts up to ~64 ppm in strong CH₄ bands; clear hydrogen-rich air predicts ~773 ppm and is already excluded. The live contest is therefore 0 versus ≤64 ppm — a factor-of-twelve smaller question than the one just settled. Any claim that TRAPPIST-1 h is "airless" based on the current flat spectrum overstates the evidence by exactly this margin.

## Discussion

Three points follow. First, the December 2026 result should be reported as two results, not one: low-mean-molecular-weight clear atmospheres are dead on TRAPPIST-1 h (a real, strong exclusion), and heavy atmospheres are untested at the precision that matters (a 64 ppm question asked of data that cannot yet answer it). Headlines that merge these into "no atmosphere" will be wrong in a way this calculation makes precise.

Second, TRAPPIST-1 h is a useful extreme case for the whole rocky-planet programme. Its combination — small planet, small star, low temperature — is close to a worst case for heavy-atmosphere detectability in transmission, yet the signal is still tens of ppm, not zero. The same arithmetic applied to warmer or lower-gravity rocky planets gives larger signals; the 64 ppm figure is a floor-setting benchmark, not a counsel of despair.

Third, the retention calculation redirects the physical debate. Because Jeans escape cannot remove N₂ or CH₄ from this planet, the presence or absence of a Titan-like atmosphere is a measurement of non-thermal loss and outgassing history around an ultracool dwarf — exactly the stellar-environment physics that decides whether the inner, temperate TRAPPIST-1 planets can keep atmospheres. Planet h, cold and outermost, is the system's control case: if even h is bare, non-thermal stripping is fierce; if h holds Titan-like air while inner planets do not, the gradient itself measures the loss mechanism. That is the mechanism chain, and each link is testable: feature amplitude (this paper's prediction), stellar-wind/activity characterisation (Peacock et al.'s flare and contamination analysis is a start), and the inner planets' spectra as the comparison set.

## Limitations

1. **Isothermal, clear-sky, equilibrium-temperature assumption.** Real atmospheres have temperature gradients, possible greenhouse warming above T_eq, hazes and clouds. Titan itself is hazy; a hazy Titan-like atmosphere on h could show features far below 64 ppm, and this paper's falsifier (ii) would then wrongly appear to exclude it. The claim is explicitly about *clear* Titan-like air.
2. **Five scale heights is a convention, not a retrieval.** Actual CH₄ band amplitudes depend on abundance, pressure broadening, and the pressure level probed. The 64 ppm figure is an upper-envelope scale, good to perhaps a factor of two, not a spectral model. A full forward-model grid is the obvious next step and was not run here.
3. **Source depth.** Peacock et al. was read at abstract level in this run; their per-bin uncertainties, surface-pressure upper limits, and retrieval priors were not extracted, so the transit-count scenarios are labelled illustrations, not a re-analysis of their data. Planet parameters are catalogue values compiled from Agol et al. (2021) and later listings, not re-derived.
4. **Stellar contamination may dominate.** Peacock et al. found markedly different spectra in two visits and needed joint stellar modelling. If contamination systematics floor out above ~13 ppm per bin, no amount of stacking closes the loophole in transmission, and emission or phase-curve routes would be needed instead.
5. **Islamic canon gaps, named.** The full Arabic text of Ibn al-Haytham's *Kitab al-Manazir* was not read in this run; Book VII's refraction/twilight content is cited from secondary summaries. Al-Biruni's *Al-Qanun al-Mas'udi* and Al-Battani's *Kitab al-Zij* were not accessed in digitised form in this run. Nasr's *Man and Nature* (1968) and Guessoum's *Islam's Quantum Question* (2011) are cited from the programme's verified literature map, not re-read page by page. No Islamic source is used as evidence for any astronomical claim.
6. **Digest gap.** The daily research digest series ends 2026-11-14; fresh-literature coverage here rests on targeted arXiv checks, which may miss journal-only December 2026 results.

## Policy implications

**Decision-maker:** the JWST Time Allocation Committee (STScI), and proposers writing TRAPPIST-1 rocky-planet programmes for upcoming cycles. **Exact change:** require any proposal claiming to test "whether TRAPPIST-1 h (or a comparable cold rocky planet) has an atmosphere" to state, before observation, the heavy-atmosphere feature size it can detect — in ppm per bin, with the stellar-contamination floor included — and to pre-register the decision rule: feature >150 ppm (light/hot atmosphere), feature 20–70 ppm (consistent with clear Titan-like), or null at ≤13 ppm stacked precision (clear Titan-like excluded; bare rock or haze remains). Proposals whose precision budget cannot reach the ~64 ppm scale should be scored as testing only low-mean-molecular-weight atmospheres, and their abstracts should say so. **Reversal condition:** if a published stacked spectrum reaches ≤13 ppm per-bin precision with contamination controlled and finds a null, this recommendation is spent for planet h and the same standard should move to the next cold rocky target.

**Islamic principle:** khilafah — stewardship of a trust. The Qur'an (2:30) presents the human being as *khalifah*, a successive authority/trustee on Earth; the programme's literature map reads this, with Nasr's *Man and Nature* (1968), as nature and its resources held in trust rather than owned outright. Telescope time on a flagship public observatory is exactly such a trust: scarce, publicly funded, and owed to future users. Spending it on observations that cannot answer the question they claim to answer — or reporting a 64 ppm loophole as closed when it is not — fails that stewardship. The companion principle is hifz al-'aql, preservation of intellect, one of the five maqasid al-shariah systematised by Al-Shatibi in *Al-Muwafaqat fi Usul al-Shari'a* (after Al-Ghazali's *Al-Mustasfa*): honest labelling of what a measurement can and cannot decide protects the community's reasoning from false certainty. Where the Islamic frame and the modern evidence point the same way, we say so: both demand the number before the claim.

## Conclusion

Peacock et al. (2026) killed clear hydrogen-rich atmospheres on TRAPPIST-1 h and left a Titan-shaped door open. This paper measures the door: ~64 ppm wide, twelve times narrower than the signal just excluded, thermally permitted to exist, and closable only by a pre-registered stacking programme reaching ~13 ppm per bin with stellar contamination controlled. Until then, the correct statement is not "TRAPPIST-1 h has no atmosphere" but "TRAPPIST-1 h has no light atmosphere, and its heavy atmosphere, if any, hides below 64 ppm." One clean number to remember: **64 ppm**.

## References

- Agol, E., et al. (2021). Refining the Transit-timing and Photometric Analysis of TRAPPIST-1: Masses, Radii, Densities, Dynamics, and Ephemerides. *The Planetary Science Journal*, 2, 1. DOI: 10.3847/PSJ/abd022.
- Alderson, L., et al. (2026). HAT-P-11b with NIRSpec/G395H: A Warm Neptune with CO₂, Aerosols, and No Evidence for Sulphur Photochemistry. arXiv:2612.27513 [astro-ph.EP], submitted 16 December 2026. (Fresh-literature sweep context; not used in calculations.)
- Albanese, M. G., et al. (2026). Forecasting the total and habitable zone exoplanet yield for the PLATO mission. arXiv:2612.25319 [astro-ph.EP], submitted 15 December 2026. (Fresh-literature sweep context; not used in calculations.)
- Gillon, M., et al. (2017). Seven temperate terrestrial planets around the nearby ultracool dwarf star TRAPPIST-1. *Nature*, 542, 456–460. DOI: 10.1038/nature21360. (Discovery context.)
- Peacock, S., et al. (2026). Atmospheric Characterization of TRAPPIST-1 h and its Active Host Star with JWST/NIRSpec-PRISM. arXiv:2612.29605 [astro-ph.EP], submitted 17 December 2026.
- Qur'an 2:30 (Surah Al-Baqarah) — *khalifah* (successive authority/trustee on Earth); translation as rendered in standard English editions (e.g. Saheeh International: "Indeed, I will make upon the earth a successive authority").
- Al-Ghazali (d. 1111). *Al-Mustasfa* — five necessities of the law (maqasid), including preservation of intellect.
- Al-Shatibi (d. 1388). *Al-Muwafaqat fi Usul al-Shari'a* — systematisation of maqasid al-shariah (English trans. Nyazee, Garnet, 2012).
- Ibn al-Haytham (c. 965–1040). *Kitab al-Manazir* (Book of Optics, c. 1011–1021), Book VII on refraction — atmospheric depth and twilight. (Cited from secondary summaries in this run; see Limitations.)
- Al-Biruni (973–1050). *Al-Qanun al-Mas'udi* (c. 1030s). (Precision-astronomy standard; not accessed in digitised form in this run.)
- Al-Battani (c. 858–929). *Kitab al-Zij* (c. 900). (Precision-astronomy standard; not accessed in digitised form in this run.)
- Nasr, S. H. (1968). *Man and Nature: The Spiritual Crisis of Modern Man*. (Stewardship framing.)
- Guessoum, N. (2011). *Islam's Quantum Question*. (Science–religion method.)

Titan composition and surface values (~94.2% N₂, 5.65% CH₄ in the lower atmosphere; surface pressure ~1.5 bar; surface temperature ~94 K) are the standard Cassini–Huygens-era values as compiled in reference summaries consulted in this run.

## Data availability

All inputs are published values cited above. All calculations are closed-form arithmetic reproduced in Methods (g = GM_p/R_p²; H = kT/(μ m_u g); Δ ≈ 2R_pH/R_★²; λ = GM_p μ m_u/(kT_exo R_p)) with constants G = 6.67430 × 10⁻¹¹ SI, k = 1.380649 × 10⁻²³ J K⁻¹, m_u = 1.66053906660 × 10⁻²⁷ kg, R⊕ = 6,371 km, M⊕ = 5.972 × 10²⁴ kg, R☉ = 695,700 km. Monte Carlo: 200,000 Gaussian draws, seed 20261223, run 23 December 2026. No new observations were taken and no unpublished data were used. Negative result stated plainly: this analysis cannot determine whether TRAPPIST-1 h actually has an atmosphere; it only sizes the signal that would decide the question.
