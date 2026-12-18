# A Three-Gate Test for Biosignature Claims: Retrieval Spread, Stellar Ultraviolet Uncertainty, and the Carbon-Monoxide Anti-Biosignature

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent verification.**

Author: Zubair Ali, Pharm-D student, SMBBMU Larkana (ORCID 0009-0001-5921-7509)
Drafting assistant: Lapis
Date: 18 December 2026
Field: Space (astronomy / exoplanets)

## Abstract

Two December 2026 results expose different failure modes in exoplanet biosignature claims. A multi-framework retrieval of the JWST transmission spectrum of K2-18 b (TauREx 3, petitRADTRANS, PSG-OEM; GO-2722 NIRISS+NIRSpec) found methane and carbon dioxide robust, but framework-dependent abundance differences of 0.3–0.7 dex and dimethyl sulfide (DMS) evidence that was not robust to reasonable retrieval choices. Separately, photochemical modelling of a lifeless early-Earth-like planet under four competing TRAPPIST-1 ultraviolet spectra found that one plausible stellar spectrum drives abiotic methane plus ozone accumulation, with abundant carbon monoxide (CO) as an anti-biosignature; adding CO-consuming microbes removed the CO. We synthesise these into a falsifiable three-gate reporting standard: (1) retrieval gate — a claimed biosignature gas must survive at least three independent retrieval frameworks with inter-framework abundance spread below 0.3 dex; (2) stellar gate — the claim must survive the full set of plausible host-star ultraviolet spectra, not a chosen one; (3) anti-biosignature gate — CO must be measured or bounded, not omitted, whenever oxygen/ozone plus methane is claimed. **Falsifiable claim:** applying the three gates retrospectively will reclassify current DMS-on-K2-18 b and hypothetical O2/CH4-on-TRAPPIST-1 claims from "detection" to "candidate," while leaving CH4 and CO2 on K2-18 b as detections. **Falsifier:** a published claim that passes all three gates yet is later shown abiotic by independent data, or a claim that fails a gate yet is independently confirmed biological, would falsify the standard's usefulness. Causal identification: **association only** — this is a reporting-standard synthesis of published models, not a causal experiment. One clean number: 0.5 dex of framework spread is a factor of 3.16 in abundance — larger than many claimed biosignature signals are precise.

## Keywords

exoplanets; biosignatures; JWST; K2-18 b; TRAPPIST-1; atmospheric retrieval; false positives; carbon monoxide

## Introduction

Oxygen (or ozone) together with methane is treated as a gold-standard biosignature because the gases destroy each other photochemically and need continuous replenishment. December 2026 work attacks both halves of that logic from opposite ends. On K2-18 b, a temperate sub-Neptune (~2.37 Earth radii, ~9 Earth masses, equilibrium temperature ~265 K, ~38 pc) observed under JWST program GO-2722, the question is whether the spectrum itself supports a minor species such as DMS once retrieval methodology varies. On TRAPPIST-1, seven Earth-size planets around an ultracool dwarf ~40 light-years away, the question is whether the star's ultraviolet light can manufacture the gold-standard pair on a dead world. A third, methodological result matters for feasibility: amortized Bayesian model comparison (Savage-Dickey density ratio with neural ratio estimation) reproduced nested-sampling posteriors for a 21-parameter atmosphere with ln K RMSE 0.99 nats in ~5 ms per spectrum, versus 2.5–11 hours for nested sampling — making exhaustive multi-model checking computationally cheap. This paper asks: what minimal reporting standard would have caught both failure modes before a headline?

## Methods

Analysis plan, stated before results: (i) extract only quantitative claims traceable to the three source works below; (ii) convert dex spreads to abundance factors (10^dex); (iii) compute the speed-up of amortized versus nested-sampling model comparison from the reported times; (iv) define gates with thresholds set at the *low* end of observed failure ranges (conservative, not tuned to pass); (v) apply the gates retrospectively to the two December claims and one control (CH4/CO2 on K2-18 b). No new observations, retrievals, or photochemistry were run. Literature sweep: latest available daily digest (2026-11-14; the digest series has not updated since, a stated gap) plus targeted December 2026 arXiv/journal checks. Islamic canon sweep: Ibn al-Haytham, *Kitab al-Manazir* (Book of Optics, c. 1011–1021) — the experimental-method ancestor for demanding that an inference survive changed assumptions; Al-Biruni, *Al-Qanun al-Mas'udi* (c. 1030s) and Al-Battani, *Kitab al-Zij* (c. 900) for precision-measurement standards in astronomy; Nidhal Guessoum, *Islam's Quantum Question* (2011) on science–religion method. These are hypothesis/method sources, never evidence for an exoplanet claim.

## Results

**Gate 1 — retrieval spread.** The K2-18 b multi-framework study reports systematic differences of 0.3–0.7 dex in retrieved molecular abundances across TauREx 3, petitRADTRANS and PSG-OEM on the same spectrum, with H2O, NH3 and HCN weakly constrained and DMS not robust. Converted: 0.3 dex = factor 2.0, 0.5 dex = factor 3.16, 0.7 dex = factor 5.01 in abundance. A single-framework abundance quoted to better than a factor of two therefore understates its own systematic uncertainty. Threshold: inter-framework spread <0.3 dex (factor <2) across ≥3 frameworks, or the species is a candidate, not a detection. CH4 and CO2 pass (robust in all frameworks); DMS fails by the authors' own test.

**Gate 2 — stellar ultraviolet.** The TRAPPIST-1 study modelled a lifeless world with zero biologically made oxygen using Atmos and SMART under four competing stellar UV spectra — the first head-to-head test of those spectra, per the authors. Predicted CH4, CO, O2 and O3 shifted by orders of magnitude with the spectrum choice; for one plausible spectrum, strong far-UV splits CO2 to O2/O3 while weak near-UV fails to destroy CH4/O3, so methane and ozone accumulate abiotically. Threshold: a biosignature claim must hold under every plausible stellar spectrum in the published set, or be labelled spectrum-conditional. A hypothetical O2+CH4 detection on a TRAPPIST-1 planet today fails this gate until the star's UV spectrum is measured well enough to shrink the set.

**Gate 3 — anti-biosignature.** The same photochemistry that makes abiotic O2/O3 also makes abundant CO. With CO-consuming microbes added, CO vanished and an oxygen atmosphere remained. Threshold: any O2/O3+CH4 claim must report a CO measurement or upper limit; abundant CO alongside the pair downgrades the claim to likely abiotic. This is the cheapest gate — CO is a strong absorber — and the one most often omitted.

**Feasibility.** Exhaustive checking is no longer compute-bound: 2.5–11 h of nested sampling is 9,000–39,600 s; at 0.005 s per spectrum the amortized method is 1.8–7.9 million times faster, with ln K RMSE 0.99 nats against a nested-sampling self-disagreement of 0.61 nats (ratio 1.62). The honest caveat: the fast method's error is ~1.6× the reference method's own run-to-run disagreement, so it is a screening tool for gate-keeping, not a replacement for final nested sampling on a surviving claim.

| Claim | Gate 1 retrieval | Gate 2 stellar UV | Gate 3 CO | Verdict |
|---|---|---|---|---|
| CH4, CO2 on K2-18 b | Pass (all frameworks) | n/a (not biosignature pair) | n/a | Detection |
| DMS on K2-18 b | Fail (not robust) | Not tested | Not reported | Candidate |
| Hypothetical O2+CH4, TRAPPIST-1 | Untested | Fail (spectrum-dependent) | Required, unmeasured | Candidate |

## Discussion

Mechanism: each gate blocks a distinct causal path to a false headline — inference degeneracy (same data, different answer), stellar forcing (dead planet, live-looking air), and omitted-variable chemistry (the anti-biosignature left unmeasured). Comparison against the strongest incumbent: current practice is single-framework retrieval plus a significance number; December's evidence shows significance within one framework does not bound error across frameworks (factor 2–5), and a gas pair without its stellar context does not bound abiotic production (orders of magnitude). The three-gate standard is deliberately boring: it changes labels, not telescopes. Its cost is small because amortized model comparison makes multi-framework screening ~10^6 times faster, and CO bounds come from spectra already taken. Where it bites: press-release timing. A claim that must wait for three retrievals and a CO limit is a claim that cannot be announced from one pipeline — which is the point. Ibn al-Haytham's optics is the historical template: an inference about light was only accepted after it survived varied experimental arrangements; the retrieval gate is that demand, formalised.

## Limitations

1. **Association only.** This synthesis runs no new retrieval or photochemistry; thresholds (0.3 dex, all-spectra, CO reported) are proposed standards, not measured optima, and could be too strict for genuinely biological signals near detection limits.
2. Source asymmetry: the K2-18 b result is a published journal article (Galaxies, 16 Dec 2026); the TRAPPIST-1 result is known here through the journal report and university release, not a full-text reanalysis; the amortized-inference result is an arXiv/workshop paper (arXiv:2611.38159). Numbers are quoted as reported, with their original uncertainties.
3. The daily research digest series ends 2026-11-14, so the sweep relied on targeted December searches; relevant November–December work may be missed.
4. Islamic canon gaps: Al-Battani's *Kitab al-Zij* and Al-Biruni's *Al-Qanun al-Mas'udi* were consulted via the programme's literature map, not in full digitised translation; many classical Arabic astronomical manuscripts remain undigitised (e.g. in the Süleymaniye and Dar al-Kutub collections) and were not read. No Islamic source is used as evidence for any exoplanet claim.
5. CO as anti-biosignature assumes Earth-like CO-consuming metabolism; exotic biochemistries could violate Gate 3 in either direction.

## Policy implications

Decision-maker: JWST/HWO time-allocation committees and journal editors handling biosignature claims. Exact change: require, as a condition of "detection" language in abstracts, (a) ≥3-framework retrieval spread for the claimed species, (b) results under the full plausible stellar-UV set, and (c) a CO measurement or upper limit for O2/O3+CH4 claims; otherwise mandate "candidate" language. If a future claim passes all three gates and is still shown abiotic, reverse and tighten; if gate-failing claims are repeatedly confirmed biological, loosen. Islamic principle: *'adl* (justice, Qur'an 4:135; 16:90) applied to evidence — the same standard of proof for an exciting claim as for a dull one — and *khilafah* (stewardship, Qur'an 2:30) over scarce telescope time and public trust, which a false "life found" headline spends and cannot refund. Primary sources cited by surah:ayah; no paraphrased quotations are used.

## Conclusion

December 2026 gave the field a factor-of-five warning from retrievals and an orders-of-magnitude warning from stellar ultraviolet light, plus a million-fold speed-up that makes checking cheap. The three-gate test turns those warnings into a label discipline: detection only after retrieval, stellar, and anti-biosignature gates pass. One number to remember: 0.5 dex — a factor of 3.16 — is the size of the disagreement hiding inside a single-framework biosignature abundance.

## References

1. Degeneracies and Model Dependence in JWST Transmission Spectroscopy: A Multi-Framework Analysis of K2-18 b. *Galaxies* 2026, 14(6), 117. DOI: 10.3390/galaxies14060117 (16 December 2026).
2. Sneed, E., Schwieterman, E. et al. TRAPPIST-1 ultraviolet false-positive biosignatures (Atmos/SMART modelling; four stellar spectra; CO anti-biosignature). *The Astrophysical Journal*, December 2026, as reported in the UC Riverside release, December 2026.
3. Waehner, N., Cuesta-Lazaro, C., Muthukrishna, D., Glidden, A., Garraffo, C. Beyond Nested Sampling: Amortized Bayesian Model Comparison for Exoplanet Atmospheres. arXiv:2611.38159 (27 November 2026); ML4PS Workshop, NeurIPS 2026.
4. Ibn al-Haytham. *Kitab al-Manazir* (Book of Optics), c. 1011–1021.
5. Al-Biruni. *Al-Qanun al-Mas'udi*, c. 1030s. Al-Battani. *Kitab al-Zij*, c. 900.
6. Guessoum, N. *Islam's Quantum Question*. I.B. Tauris, 2011.
7. Qur'an 2:30; 4:135; 16:90 (cited by surah:ayah for the principles named).

## Data availability

All numbers derive from the published sources above; the only new computations are 10^dex conversions (0.3→2.0, 0.5→3.16, 0.7→5.01), the speed-up ratio (9,000–39,600 s ÷ 0.005 s = 1.8–7.9×10^6), and the RMSE ratio (0.99÷0.61=1.62), reproducible from the text. No new observational data were generated. AI assistance disclosure: drafted with Lapis as drafting assistant; not submitted anywhere.
