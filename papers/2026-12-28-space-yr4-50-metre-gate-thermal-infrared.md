# The 50-Metre Gate: Asteroid 2024 YR4 Shows Thermal-Infrared Size Measurement, Not Impact Probability, Is the Binding Constraint in Planetary-Defence Activation

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent verification.**

Author: Zubair Ali, Pharm-D student, SMBBMU Larkana (ORCID 0009-0001-5921-7509)
Drafting assistant: Lapis
Date: 28 December 2026
Field: Space (astronomy / planetary defence)

## Abstract

Asteroid 2024 YR4 is the first complete test of the international planetary-defence activation system: discovered 27 December 2024, its 2032 Earth-impact probability crossed 1% in January 2025, peaked at 2.8% (ESA) to 3.1% (NASA) on 18 February 2025 at Torino Scale 3, and fell to 0.001% (ESA) by 25 February 2025; a residual 4.3% lunar-impact probability was then eliminated by James Webb Space Telescope (JWST) observations on 18 and 26 February 2026, giving a predicted lunar miss distance of 21,200 km on 22 December 2032. This paper audits which uncertainty actually bound the decision. The Space Mission Planning Advisory Group (SMPAG) starts mission-option planning when impact probability exceeds 1% within 50 years **and** the object is larger than 50 m. Throughout the activation window the optical size estimate was 40–90 m — it straddled the 50 m gate, so the size criterion could not be confirmed or excluded from reflected light alone. JWST thermal-infrared measurement later gave 60 ± 7 m (53–67 m), entirely above the gate. Interval arithmetic on the published ranges shows the diameter-only impact-energy span (energy ∝ diameter³ at fixed density and speed) fell from a factor of 11.4 (40–90 m) to a factor of 2.0 (53–67 m): a **5.6-fold** reduction in energy uncertainty from one thermal measurement, and a 24-fold reduction against the full 30–110 m albedo-prior range. **Falsifiable claim:** for the next object that crosses 1% impact probability with an optical size range straddling 50 m, a pre-authorised thermal-infrared measurement will resolve the SMPAG size gate (entire range on one side of 50 m) in cases where the optical range cannot, and will cut the diameter-only energy span by at least a factor of 3. **Falsifier:** if that object's thermal-infrared range still straddles 50 m, or cuts the energy span by less than a factor of 3, or if ground-based optical/radar data resolve the gate first at comparable speed, the claim fails. Causal identification: **association only** — this is a single-object decision audit with deterministic interval arithmetic, not an experiment; the prediction is, however, directly testable on the next activation. One clean number: **5.6×** — the energy-uncertainty reduction one thermal measurement bought.

## Keywords

2024 YR4; planetary defence; near-Earth asteroid; JWST; thermal infrared; SMPAG; IAWN; Torino Scale; impact probability; uncertainty

## Introduction

2024 YR4 was discovered on 27 December 2024 by the NASA-funded ATLAS survey in Chile. Within a month it had done something no asteroid had done under the current international system: on 29 January 2025 ESA reported a 1.2% probability of Earth impact on 22 December 2032 and a Torino Scale rating of 3, noting the object was likely larger than 50 m with impact probability above 1% within 50 years — the combination that activates SMPAG, the UN-endorsed Space Mission Planning Advisory Group, alongside a warning from the International Asteroid Warning Network (IAWN). ESA's February 2025 newsletter called it the first near-Earth object ever to score Torino 3. The probability peaked on 18 February 2025 (ESA 2.8%, NASA 3.1% — the highest recorded for an object of this size), then collapsed as new astrometry arrived: ESA assessed 0.001% on 25 February 2025, Torino 0. The Earth question was settled in about a week of intensive ground-based follow-up.

The story did not end there. A lunar impact on the same date remained possible, with probability rising to 4.3% by mid-2025, and the asteroid then became too faint for ground telescopes. JWST observed it on 18 and 26 February 2026 — among the faintest asteroid observations ever made, at about magnitude 30 — and on 5 March 2026 NASA announced the lunar impact was ruled out: 2024 YR4 will pass 21,200 km from the lunar surface. Without JWST, that uncertainty would have persisted until the asteroid's 2028 return.

Public discussion of 2024 YR4 has centred on the probability curve: 3% up, then zero. This paper argues the probability was never the binding constraint on the *decision*. The activation system has two gates — probability above 1% and size above 50 m — and while the probability gate was crossed, peaked, and retired by ground astrometry within weeks, the size gate sat unresolved inside a 40–90 m optical range for the entire activation window. SMPAG met on 31 January and 5 February 2025 with the size still quoted as 40–90 m; its concluding statement of 24 April 2025 records that the object "had reached the threshold of 1% impact probability, and had a large enough size to merit the attention of SMPAG" — a judgement made under a size range that formally straddled its own 50 m criterion. The size was only pinned down afterwards, by JWST thermal-infrared measurement in March 2025: 60 ± 7 m.

The Islamic canon is relevant here as method and as policy frame, not as evidence about the asteroid. Ibn al-Haytham's *Kitab al-Manazir* (Book of Optics, c. 1011–1021) founded the experimental treatment of light; the distinction this paper rests on — reflected sunlight versus emitted thermal radiation carrying different information about a body — is optics in exactly his sense. Al-Biruni's *Al-Qanun al-Mas'udi* (c. 1030s) and Al-Battani's *Kitab al-Zij* (c. 900) set the companion standard of precision measurement as a discipline. For policy, preservation of life (*hifz al-nafs*) is one of the five objectives of the law (*maqasid al-shariah*) as formulated by Al-Ghazali in *Al-Mustasfa* and systematised by Al-Shatibi in *Al-Muwafaqat fi Usul al-Shari'a*; stewardship (*khilafah*, Qur'an 2:30) and consultation (*shura*, Qur'an 42:38) frame who must act and how. Section "Policy implications" applies these explicitly.

## Methods

Analysis plan, stated before results:

1. Reconstruct the decision timeline from primary agency sources only: ESA Planetary Defence Office releases (29 January and 25 February 2025), ESA NEOCC newsletters (February and March 2025), SMPAG statements (31 January, 5 February, 24 April 2025), NASA Planetary Defense and Webb releases (2 April 2025; 5–6 March 2026), the NASA 2024 YR4 facts page, and the IAWN/SMPAG criteria as recorded in the UN Scientific and Technical Subcommittee status report (A/AC.105/C.1/2025/CRP.6, 6 February 2025).
2. Take the published size ranges as intervals, not as Gaussian errors: optical/public range 40–90 m (ESA, January–February 2025); absolute-magnitude range 30–110 m for albedo 0.04–0.4 at H = 24.05 ± 0.15 (Rivkin et al. 2025); JWST thermal range 53–67 m, i.e. 60 ± 7 m (Rivkin et al. 2025; NASA).
3. Compute the diameter-only impact-energy span for each interval as (D_max/D_min)³, holding density, speed, and entry angle fixed. This isolates the size contribution; it is not a total energy uncertainty (see Limitations).
4. Compute fractional diameter uncertainty as half-range divided by midpoint for each interval, and the reduction factors between intervals.
5. Test each interval against the SMPAG size gate (>50 m): an interval resolves the gate only if it lies entirely on one side of 50 m.
6. Quantify the probability dynamics for comparison: peak values by agency, the ESA fall from peak to 25 February 2025, and the lunar probability arc (4.3% to ruled out, miss distance 21,200 km).

Literature sweep: the latest available daily research digest (2026-11-14; the digest series has not updated since — a stated gap) plus targeted checks of NASA, ESA, SMPAG, UN, and the peer-reviewed JWST size paper (Rivkin et al. 2025, *Research Notes of the AAS* 9, 70). Research agents (Mimosa, Co-Scientist, Denario, EvoScientist) were not used: per the install log they remain blocked on API-key authentication, and no key was requested or invented. Islamic canon sweep: Ibn al-Haytham, *Kitab al-Manazir*; Al-Biruni, *Al-Qanun al-Mas'udi*; Al-Battani, *Kitab al-Zij*; Al-Ghazali, *Al-Mustasfa* (the five necessities); Al-Shatibi, *Al-Muwafaqat* (maqasid systematised; English translation by Nyazee, Garnet, 2012); Seyyed Hossein Nasr, *Man and Nature* (1968), for the stewardship framing. Gaps are named in Limitations. No number in this paper comes from a secondary summary where a primary agency or journal source exists.

## Results

**The probability gate resolved itself; the size gate did not.** Earth-impact probability crossed 1% in late January 2025, peaked 18 February 2025 at 2.8% (ESA) / 3.1% (NASA) — a 0.3 percentage-point inter-agency difference, about 11% relative — and fell to 0.001% (ESA) by 25 February, a factor of 2,800 below the ESA peak in seven days. This rise-then-collapse is the expected signature of a shrinking orbit-uncertainty region: as ESA explained at the time, Earth fills a larger fraction of the shrinking region (probability rises) until Earth falls outside it (probability collapses to near zero). Ground astrometry, the incumbent method, handled this gate completely.

**The size gate straddled.** The SMPAG criteria, agreed in 2017 and restated in the February 2025 UN status report, are: impact within 50 years, probability above 1%, and size above 50 m (IAWN warns above 1% for objects above 10 m). The optical size throughout activation was 40–90 m. That interval contains 50 m in its interior: it neither confirms nor excludes the SMPAG size criterion. The underlying absolute-magnitude range is wider still — 30–110 m across the plausible albedo range 0.04–0.4 (Rivkin et al. 2025). Reflected-light brightness measures area × albedo, so a small bright rock and a large dark rock are degenerate; no amount of additional optical astrometry breaks that degeneracy, because astrometry measures position, not size.

**One thermal measurement resolved the gate and cut energy uncertainty 5.6-fold.** JWST/MIRI thermal emission on 26 March 2025 gave 60 ± 7 m (53–67 m), corresponding to albedo 0.08–0.18, consistent with the S-type classification (Rivkin et al. 2025). The interval lies entirely above 50 m: the size gate is resolved, retroactively confirming SMPAG activation was warranted on size. Interval arithmetic:

| Size estimate | Range (m) | Fractional diameter uncertainty | Diameter-only energy span (D_max/D_min)³ | Resolves 50 m gate? |
|---|---|---|---|---|
| Optical, public (ESA Jan–Feb 2025) | 40–90 | ±38% | 11.4× | No — straddles |
| Absolute magnitude, albedo 0.04–0.4 (Rivkin et al. 2025) | 30–110 | ±57% | 49.3× | No — straddles |
| JWST thermal infrared (Mar 2025) | 53–67 | ±12% | 2.0× | Yes — entirely above |

The reduction in diameter-only energy span is 11.4/2.0 = **5.6×** against the public optical range, and 49.3/2.0 = **24×** against the full albedo-prior range. For scale, Rivkin et al.'s probabilistic impact model, combining the JWST size with orbital parameters, gave impact energy 2–30 Mt and blast-damage radius 0–80 km — a 15× total span that also includes density, speed, and entry geometry, which thermal sizing does not constrain. The diameter component after JWST (2.0×) is no longer the dominant term; before JWST (11–49×) it was.

**The second JWST contribution was time.** The lunar-impact probability reached 4.3% and, from spring 2025, the asteroid was unobservable from the ground. JWST astrometry on 18 and 26 February 2026 extended the observation arc from May 2025 to February 2026 — almost doubling it — and eliminated the lunar impact, predicting a 21,200 km miss (about 3.3 Earth radii, using ESA's 6,378 km Earth radius). The alternative was waiting until the 2028 apparition with a live 4.3% lunar-impact probability. Thermal-infrared capability therefore bought two distinct things in this case: size-gate resolution (2025) and roughly two years of uncertainty removal (2026).

**Comparison against the strongest incumbent.** The incumbent system — ground optical survey, astrometric follow-up, absolute-magnitude sizing — performed exactly as designed on probability: detection, warning, peak, and retirement inside two months. Its structural blind spot is size: optical data cannot separate diameter from albedo. Radar can size near-Earth asteroids precisely but only at close range and was not the instrument that resolved 2024 YR4. Thermal infrared is the only demonstrated method in this case that resolved the size gate at the relevant distance and faintness. The claim is therefore narrow: not "JWST replaces ground follow-up" (it does not; ground astrometry retired the Earth risk), but "the size gate needs a thermal trigger of its own."

## Discussion

**Mechanism.** Three links, each testable. (1) *Degeneracy:* reflected flux ∝ albedo × D², so optical brightness alone leaves D uncertain by the square root of the albedo range — a factor of about 3.7 across albedo 0.04–0.4, matching the 30–110 m interval. Thermal flux, by contrast, depends primarily on emitting area and temperature, so a mid-infrared measurement constrains D directly; Rivkin et al. obtained 60 ± 7 m this way. (2) *Cubic amplification:* impact energy at fixed density and speed scales as D³, so a factor-2.25 diameter range (40–90 m) becomes a factor-11.4 energy range — the difference between a local airburst and a city-scale event sits inside the optical error bar. (3) *Gate logic:* SMPAG activation is a threshold decision, so what matters is not the midpoint (65 m optical, comfortably above 50) but whether the interval crosses the threshold. A decision system that quotes midpoints will feel certain while its own criterion is formally undecided. 2024 YR4 is the worked example: midpoint logic said "activate," interval logic said "unresolved," and only thermal data settled which was right (midpoint logic, as it happened — but by luck of albedo, not by measurement).

**Why probability misleads as the headline.** Impact probability during orbit refinement is largely a statement about the uncertainty region, not about the asteroid: it rises as knowledge improves, then collapses. The 2.8–3.1% peak and the 2,800-fold fall in a week are both "more knowledge," in opposite directions. Size uncertainty behaves differently — it does not collapse with more of the same data. It collapses only with a different kind of data (thermal emission, or radar at close range). A preparedness system that budgets follow-up by probability alone will therefore over-invest in astrometry after the probability is already decision-irrelevant, and under-invest in the one measurement that decides mission planning.

**Generalisability.** 2024 YR4 is one object, and an unusually well-observed one. The falsifiable claim in the Abstract is deliberately stated for the *next* activation, with quantitative failure conditions (gate still straddled after thermal measurement; energy-span reduction below 3×; ground methods resolving first). If the next Torino-3 object is large, bright, and radar-accessible, the claim may fail — and should then be revised to specify the faint/distant regime where thermal sizing is binding. That is the intended use of a single-case audit: to pre-commit the test before the next case arrives.

## Limitations

1. **Single case.** One activation cannot estimate how often optical ranges straddle 50 m at the moment of crossing 1%, nor the distribution of thermal-measurement performance. All generalisation is via the pre-committed falsifier, not via statistics.
2. **Interval arithmetic, not posteriors.** Published ranges (40–90 m; 60 ± 7 m) are treated as hard intervals. The 60 ± 7 m figure is a conservatively adopted estimate combining models (Rivkin et al. 2025), not a formal confidence interval; the 5.6× and 24× factors inherit that conservatism and should be read as order-of-magnitude, not precise.
3. **Diameter-only energy.** Density, speed, entry angle, and strength dominate the remaining energy span (Rivkin et al.'s 2–30 Mt). Thermal sizing fixes the gate and the diameter term; it does not by itself produce a damage forecast.
4. **Timing.** The JWST size measurement (March 2025) came *after* Earth risk retirement (February 2025), under Director's Discretionary Time. This paper's policy proposal — pre-authorised thermal trigger at activation — is therefore counterfactual for 2024 YR4 itself; whether JWST scheduling could have delivered inside the January–February window is untested.
5. **Islamic canon access.** Al-Ghazali's *Al-Mustasfa* and Al-Shatibi's *Al-Muwafaqat* are cited for the maqasid framework via the programme's verified literature map and the Nyazee English translation of Al-Shatibi (Garnet, 2012); the full Arabic texts were not read in this run. Ibn al-Haytham's *Kitab al-Manazir* and Al-Biruni's *Al-Qanun al-Mas'udi* are cited as method ancestors from the same map; no complete modern English translation of every relevant part was available to this run, and many classical Arabic manuscripts remain undigitised. No Islamic source is used as evidence about the asteroid, and no quotation is reproduced.
6. **Digest gap.** The daily research digest series ends 2026-11-14; this run relied on primary agency and journal sources instead, which for this topic are stronger, but the gap is recorded.

## Policy implications

**Decision-maker:** SMPAG and IAWN (through UNOOSA), with JWST time allocation (STScI/NASA) as the implementing lever; national planetary-defence offices (NASA PDCO, ESA Planetary Defence Office) as proposers.

**Exact change:** add a pre-authorised thermal-infrared trigger to the IAWN/SMPAG criteria. When an object crosses 1% impact probability within 50 years **and** its optical size interval straddles 50 m, a thermal-infrared size measurement (JWST/MIRI or successor) is requested immediately under a standing Director's-Discretionary-style allocation, in parallel with ground astrometry — not after probability resolution. Report size to decision-makers as an interval against the 50 m gate ("straddles / entirely above / entirely below"), never as a midpoint alone. If the next activation shows thermal measurement failing to resolve the gate or cutting energy span by less than 3×, reverse this: return thermal time to case-by-case discretionary requests and invest instead in radar/optical characterisation.

**Islamic principle:** preservation of life (*hifz al-nafs*), first among the worldly objectives in the maqasid framework of Al-Ghazali (*Al-Mustasfa*) as systematised by Al-Shatibi (*Al-Muwafaqat*): a warning system that cannot tell whether its own action threshold is met is not yet protecting life, however good its probability curve looks. Stewardship (*khilafah*, Qur'an 2:30) frames planetary defence as a trust held for people who cannot observe the sky themselves; consultation (*shura*, Qur'an 42:38) is already embodied in the IAWN/SMPAG structure — the proposal strengthens that consultation with the one measurement its decision rule actually requires. Where the Islamic frame and the technical evidence point the same way, say so: here they do. Neither frame supports alarm beyond the evidence — the same sources that mandate protecting life forbid manufacturing certainty, which is why the interval, not the midpoint, is the honest unit of report.

## Conclusion

2024 YR4 retired its Earth risk by astrometry in a week and its lunar risk by JWST astrometry in a year, but its size — the quantity the mission-planning gate actually turns on — was undecided by optical data for the entire activation and was settled only by thermal-infrared measurement: 60 ± 7 m, entirely above the 50 m gate, cutting diameter-only energy uncertainty 5.6-fold against the public optical range. The binding constraint in planetary-defence activation is not the probability headline; it is the size interval against the gate. Pre-authorise the thermal trigger, report intervals against thresholds, and let the next activation falsify this claim if it can.

## References

- Rivkin, A. S., et al. (2025). JWST Observations of Potentially Hazardous Asteroid 2024 YR4. *Research Notes of the AAS*, 9, 70. DOI: 10.3847/2515-5172/adc6f0.
- ESA (29 January 2025). ESA actively monitoring near-Earth asteroid 2024 YR4. European Space Agency.
- ESA (25 February 2025). Asteroid 2024 YR4 no longer poses significant impact risk. European Space Agency.
- ESA NEOCC (February 2025; March 2025). NEO Coordination Centre newsletters (Torino 3 record; Palermo peak −0.2).
- SMPAG (31 January 2025; 5 February 2025; 24 April 2025). Statements on asteroid 2024 YR4. Space Mission Planning Advisory Group (cosmos.esa.int).
- IAWN & SMPAG (6 February 2025). Status report to the UN COPUOS Scientific and Technical Subcommittee, A/AC.105/C.1/2025/CRP.6 (criteria and thresholds annex).
- NASA (2 April 2025). NASA's Webb Finds Asteroid 2024 YR4 Is Building-Sized. NASA Science.
- NASA (5 March 2026). New NASA Asteroid Observations Eliminate Chance of 2032 Lunar Impact. NASA Science.
- NASA (6 March 2026). How NASA's Webb Helped Rule Out Asteroid's Chance of 2032 Lunar Impact. NASA Science.
- NASA. Asteroid 2024 YR4 Facts. NASA Science (updated 19 October 2026).
- Ibn al-Haytham (c. 1011–1021). *Kitab al-Manazir* (Book of Optics), 7 vols.
- Al-Biruni (c. 1030s). *Al-Qanun al-Mas'udi*.
- Al-Battani (c. 900). *Kitab al-Zij*.
- Al-Ghazali (d. 1111). *Al-Mustasfa fi 'Ilm al-Usul* (five necessities of the law).
- Al-Shatibi (d. 1388). *Al-Muwafaqat fi Usul al-Shari'a*; English translation by Imran Ahsan Khan Nyazee (Garnet, 2012).
- Nasr, S. H. (1968). *Man and Nature: The Spiritual Crisis of Modern Man*.
- Qur'an 2:30 (khilafah/stewardship); Qur'an 42:38 (shura/consultation). Cited by surah:ayah; no quotation reproduced.

## Data availability

All inputs are published agency releases and one peer-reviewed paper, cited above with dates; no new observations were made. The interval arithmetic is fully reproducible from the three published size ranges (40–90 m; 30–110 m; 53–67 m) using (D_max/D_min)³ and half-range/midpoint, as stated in Methods. No code or dataset beyond these published numbers was used. This draft was not submitted anywhere.
