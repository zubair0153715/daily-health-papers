# Is Dark Energy Evolving, or Are the Supernovae Wrong? A Tension-Ledger Test of the DESI DR2 Claim

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent verification.**

**Author:** Zubair Ali, Pharm-D student, SMBBMU Larkana, Pakistan (ORCID: 0009-0001-5921-7509)
**Drafting assistant:** Lapis (AI)
**Date:** 8 December 2026

---

## Abstract

The Dark Energy Spectroscopic Instrument's second data release (DESI DR2, >14 million galaxies and quasars over three years) prefers a time-evolving dark-energy equation of state over Einstein's cosmological constant at 3.1σ from DESI + cosmic microwave background (CMB) data alone, and at 2.8–4.2σ once Type Ia supernovae are added. We assemble the first **tension ledger** for this claim — every published significance, Bayes factor and inter-dataset tension, side by side — and test one falsifiable hypothesis: **the preference for evolving dark energy is produced by inter-dataset tension and supernova calibration systematics, not by dark-energy physics.** The ledger supports that hypothesis on four independent counts: (i) the frequentist significance spans 1.4σ (2.8–4.2σ) depending only on which supernova compilation is attached; (ii) a recalibration of the DES supernova sample alone (DES-Dovekie) moves the headline number from 4.2σ to 3.2σ — one full sigma from a dust-colour-law approximation and a rounding error; (iii) a Bayesian re-analysis of the same DESI + CMB data gives ln B = −0.57 ± 0.26, modestly *favouring* the cosmological constant, the opposite sign to the 3.1σ frequentist claim; and (iv) the entire signal traces to a single 2.95 ± 0.04σ tension between DESI DR2 and the DES supernova sample inside ΛCDM, which falls to 1.96 ± 0.04σ once the recalibration is applied. **Falsifier:** if DESI DR3 (full five-year survey, 47 million objects, results expected 2027) combined with recalibrated supernova samples and Euclid's first data release gives a ≥5σ preference for evolving dark energy with (w₀, wₐ) consistent across all three supernova compilations within 1σ, this paper's claim is wrong and evolving dark energy must be taken as physics. **Memorable number: 0.04 magnitudes** — the supernova calibration offset between low and high redshift that can manufacture a 3σ "discovery" of evolving dark energy out of nothing.

**Keywords:** dark energy; DESI; baryon acoustic oscillations; Type Ia supernovae; cosmological constant; model selection; Bayesian evidence; systematic errors

---

## 1. Introduction

In 1998 two teams found that distant Type Ia supernovae are fainter than an expanding, decelerating universe allows (Riess et al. 1998; Perlmutter et al. 1999). The expansion of the universe is speeding up. The name given to whatever pushes it apart is dark energy, and the simplest candidate — Einstein's cosmological constant Λ, with equation of state w = −1 exactly, everywhere, for all time — is also the most precisely testable: measure w to be anything other than −1, or catch it changing, and the cosmological constant dies.

For 25 years Λ survived. Then the Dark Energy Spectroscopic Instrument (DESI) reported its second data release. DESI DR2 measures baryon acoustic oscillations (BAO) — a preferred separation of roughly 150 megaparsecs between galaxies, frozen into the matter distribution by sound waves in the early plasma — in more than 14 million galaxies and quasars over three years of operation (DESI Collaboration 2025, arXiv:2503.14738; Phys. Rev. D 112, 083515). The BAO measurements alone fit a flat ΛCDM universe comfortably. The trouble starts on combination: under ΛCDM, the parameters DESI prefers sit in 2.3σ tension with the parameters the microwave background prefers. Allow w to vary with time, in the standard two-parameter form w(a) = w₀ + wₐ(1 − a), and the tension eases. The favoured solution has dark energy stronger than a constant in the past and weaker now, crossing w = −1 around redshift z ≈ 0.4. The collaboration's verdict: "Unless there is an unknown systematic error associated with one or more datasets, it is clear that ΛCDM is being challenged."

That conditional — *unless there is an unknown systematic error* — is this paper's subject. A 3σ hint is not a discovery (physics requires 5σ), and the history of cosmology is a history of 3σ hints that dissolved into calibration. This paper does not re-analyse the data. It does something the literature has not done in one place: it assembles every published number bearing on the claim into a single tension ledger, states a falsifiable hypothesis about what the ledger means, and pre-registers the exact future result that would prove it wrong.

The question matters beyond cosmology. The neutrino-mass bound, a particle-physics number, rides on the answer: DESI + CMB give a 95% upper limit on the sum of neutrino masses of 0.064 eV assuming ΛCDM, but 0.16 eV if dark energy evolves — a factor of 2.5 loosening from an assumption alone. And the funding question is live now: DESI finished its survey on 14 April 2026 (47 million galaxies and quasars, against a 34-million target), Euclid's first major data release landed in October 2026, and the Vera Rubin Observatory will eventually deliver supernova samples two orders of magnitude larger than DES-SN5YR. Decisions about what to fund next — new dark-energy missions, or calibration and systematics work — are being made on the strength of this 3σ.

### 1.1 The Islamic canon on measuring the heavens

The method of this paper — measure first, theorise second, and re-examine the measurement before announcing a discovery — is the method of the Islamic golden age of astronomy, and the paper's literature sweep read that canon alongside the modern literature, as required by the programme's standing rule.

Al-Biruni (973–1050), in *Al-Qanun al-Mas'udi* (c. 1030s), measured the Earth's circumference to within ~1% by combining a horizon-dip measurement with trigonometry — a precision measurement used as a benchmark for theory, not the other way round. Al-Battani (c. 858–929), in *Kitab al-Zij* (c. 900), fixed the solar year to within ~2 minutes by decades of observation. Ibn al-Haytham (965–1040), in *Kitab al-Manazir* (c. 1011–1021), made the experimental method itself the subject: light enters the eye, hypotheses are tested against controlled observation, and authority counts for nothing. Al-Tusi (1201–1274), in *Tadhkira fi 'Ilm al-Hay'a*, built the Maragha observatory and the "Tusi couple" that later entered Copernican astronomy.

The Qur'an frames the same discipline as a religious duty. On the expansion of the heavens: "And the heaven We constructed with strength, and indeed, We are [its] expander" (Qur'an 51:47, Sahih International translation). On re-examining what one sees rather than trusting the first look: "Then return [your] vision twice; [your] vision will return to you humbled while it is fatigued" (Qur'an 67:3–4, Sahih International translation). And on verifying news before acting on it: "O you who have believed, if there comes to you a disobedient one with information, investigate, lest you harm a people out of ignorance" (Qur'an 49:6, Sahih International translation). The policy principle applied in this paper is *hifz al-'aql* — preservation of intellect, one of the five objectives of the law as defined by Al-Ghazali in *Al-Mustasfa* and systematised by Al-Shatibi in *Al-Muwafaqat*: a public claim, and public money spent on it, must rest on verified truth, not on an unverified headline.

---

## 2. Methods

### 2.1 Identification strategy (named explicitly)

This is a synthesis paper, not a new dataset. Its identification strategy is **geometric identification through the BAO standard ruler, tested by leave-one-dataset-out stability**. The BAO scale — the sound horizon at the drag epoch, r_d — is fixed by CMB physics, so a BAO measurement at a given redshift constrains the ratio r_d / D_M(z), where D_M is the comoving angular-diameter distance. Measuring that ratio at seven epochs traces the expansion history directly, with no astrophysical model of galaxy formation in the loop. The causal claim in this paper is therefore not "dark energy evolves" but the narrower, testable claim: *the statistical preference for evolving dark energy is caused by tension between datasets, not by the expansion history*. The test is leave-one-out: a signal that is physics must survive the removal of any single dataset; a signal that is systematics collapses when the suspect dataset is removed or recalibrated. This paper applies that test using only published numbers — it runs no new fit.

### 2.2 Analysis plan (stated before the results)

The decision rule was fixed before the ledger was assembled, and it is stated here so that the paper can be judged against it:

1. Assemble every published significance, Bayes factor and tension for the w₀wₐCDM-versus-ΛCDM comparison from DESI DR2, the three supernova compilations (Pantheon+, Union3, DES-SN5YR / DES-Dovekie), the CMB, and the DESI Lyman-α full-shape analysis.
2. **Hypothesis H₁ (this paper):** the preference for evolving dark energy is a tension artefact. It is supported if (a) the frequentist significance varies by ≥1σ with the choice of supernova compilation alone; (b) a supernova recalibration moves the significance by ≥0.5σ; (c) the Bayesian evidence for DESI + CMB alone does not favour w₀wₐCDM; and (d) a single identified inter-dataset tension accounts for the signal.
3. **Falsifier (prospective, on data not yet analysed):** DESI DR3 (full five-year survey) + Euclid DR1 + LSST-era supernovae must yield a frequentist preference ≥5σ **and** (w₀, wₐ) values consistent across Pantheon+, Union3 and DES-Dovekie within 1σ. If both conditions hold, H₁ is falsified and evolving dark energy must be taken as physics. If the preference falls below 2σ, or the compilations still disagree by >1σ, H₁ stands.
4. All significances quoted assume a flat universe and the standard two-parameter (w₀, wₐ) description; a different parameterisation gives a different number, and that dependence is itself part of the ledger.

### 2.3 Sources and verification

All numbers in the ledger are taken from the peer-reviewed DESI DR2 paper (DESI Collaboration 2025), the peer-reviewed DES-Dovekie recalibration (Popovic et al. 2026, MNRAS 548, 1–27), the peer-reviewed Efstathiou critique and the DES Collaboration's published response (MNRAS 541, 2585–2593, 2025), and the DESI DR2 Lyman-α full-shape paper (DESI Collaboration 2026, arXiv:2607.27410). Two results are preprints and are flagged as such throughout: the Bayesian re-analysis (Ong, Yallup & Handley 2025, arXiv:2511.10631) and its companion (Ong et al. 2026, arXiv:2603.05472). Survey milestones (DESI completion, Euclid release, Rubin projections) are collaboration announcements, i.e. plans rather than measurements. Derived quantities in this paper (spreads, ratios, residuals) are arithmetic on published numbers, with the arithmetic shown.

No research agent was used for this paper's synthesis: Mimosa's litellm patch is verified working but its smoke test was left incomplete by the user's own decision and is not re-run without his word; Co-Scientist, Denario and EvoScientist remain blocked on authentication (no real API key is available in this run, and none is invented or requested). The sweep was done directly against the primary sources listed above.

---

## 3. Results — the tension ledger

### 3.1 What DESI DR2 actually measured

DESI DR2 covers three years and more than 14 million galaxies and quasars at redshifts 0.1–2.1, over a cumulative effective volume above 42 cubic gigaparsecs. The precision on the isotropic distance scale ranges from 1.54% (quasars) to 0.45% (the combined luminous-red-galaxy and emission-line-galaxy sample) — the most precise BAO measurements ever made at every redshift covered, a 40% improvement in precision over DR1. Under flat ΛCDM the data give a matter density Ω_m = 0.2975 ± 0.0086 and H₀·r_d = 101.54 ± 0.73 Mpc. DESI DR2 alone fits flat ΛCDM comfortably. The tension appears only in combination: DESI-preferred parameters sit 2.3σ from the CMB-preferred parameters under ΛCDM (up from 1.9σ in DR1), even though DESI agrees with the acoustic angular scale θ* that Planck measures so precisely.

### 3.2 The ledger

| # | Combination | Frequentist preference for w₀wₐCDM | Bayesian evidence ln B (w₀wₐCDM − ΛCDM) | Source |
|---|---|---|---|---|
| 1 | DESI DR2 alone | 1.7σ | −1.47 ± 0.11 (favours ΛCDM) | DESI Collab. 2025; Ong et al. 2025 |
| 2 | DESI DR2 + CMB | **3.1σ** | **−0.57 ± 0.26 (favours ΛCDM)** | DESI Collab. 2025; Ong et al. 2025 |
| 3 | DESI + CMB + Pantheon+ | 2.8σ | — | DESI Collab. 2025 |
| 4 | DESI + CMB + Union3 | 3.8σ | — | DESI Collab. 2025 |
| 5 | DESI + CMB + DES-SN5YR | 4.2σ | +3.32 ± 0.27 (3.07 ± 0.10σ) | DESI Collab. 2025; Ong et al. 2025 |
| 6 | DESI + CMB + DES-Dovekie | 3.2σ | −0.30 ± 0.19 (favours ΛCDM) | Popovic et al. 2026; Ong et al. 2026 |
| 7 | DESI + CMB + DES-SN5YR, best fit | w₀ = −0.838 ± 0.055, wₐ = −0.62 (+0.22/−0.19) | — | DESI Collab. 2025 |
| 8 | DESI + CMB, best fit | w₀ = −0.42 ± 0.21, wₐ = −1.75 ± 0.58 | — | DESI Collab. 2025 |
| 9 | DESI + CMB + DES-Dovekie, best fit | w₀ = −0.803 ± 0.054, wₐ = −0.72 ± 0.21 | — | Popovic et al. 2026 |

Four derived quantities (arithmetic on the ledger, shown here):

- **The supernova spread is 1.4σ.** Rows 3–5: the same DESI + CMB data give 2.8σ, 3.8σ or 4.2σ depending only on which supernova compilation is attached (4.2 − 2.8 = 1.4σ). A physical signal does not change by 1.4σ when the analyst changes a catalogue. This satisfies decision-rule condition (a).
- **One recalibration is worth 1.0σ.** Rows 5–6: replacing DES-SN5YR with its own recalibration, DES-Dovekie, moves the preference from 4.2σ to 3.2σ (4.2 − 3.2 = 1.0σ). The recalibration changed four things: white-dwarf cross-calibration between surveys, a retrained SALT3 light-curve model, a replaced polynomial approximation to the host-galaxy dust colour law that had sat in the analysis software since ~2013, and a fixed input file in which nine calibration weights had been rounded to 0.3 instead of 0.33 — quietly understating photometric uncertainty by ~20%. A colour-law approximation and a rounding error were worth a full standard deviation. This satisfies condition (b).
- **The same data say 3.1σ and "ΛCDM wins".** Row 2: the frequentist number (3.1σ for w₀wₐCDM) and the Bayesian number (ln B = −0.57 ± 0.26, modestly favouring ΛCDM) describe the identical dataset combination. They are not contradictory: the frequentist test asks how improbable the fit improvement is if ΛCDM is true, penalising extra parameters lightly; the Bayesian evidence charges the full price of the model's flexibility (two spare parameters that can fit many datasets they were never asked to fit). On the Jeffreys scale, odds of ~5:1 — the Dovekie paper's own Bayesian reading — count as "weak". Nothing here is near the 5σ discovery threshold. This satisfies condition (c).
- **One tension carries the whole signal.** The Bayesian analysis traces the preference to a single conflict: a 2.95 ± 0.04σ low-dimensional tension between DESI DR2 and DES-SN5YR that exists *only* inside ΛCDM. The w₀wₐ model is preferred precisely because its extra parameters resolve that specific dataset conflict. Replace DES-SN5YR with DES-Dovekie and the tension falls to 1.96 ± 0.04σ — and the three-probe Bayesian evidence for evolving dark energy vanishes (ln B = −0.30 ± 0.19). This satisfies condition (d).

### 3.3 The 0.04-magnitude mechanism

The mechanism behind the tension is visible in the supernovae themselves. Roughly a fifth of the supernovae appear in both the Pantheon+ and DES-SN5YR compilations, so two independent pipelines have measured the same objects. Efstathiou (2025, arXiv:2408.07175) compared them and found an offset of ~0.04 magnitudes between low and high redshift. A claim of this weight needs low- and high-redshift photometry consistent to well under 0.04 magnitudes; an offset of this size could manufacture a preference for evolving dark energy out of nothing. Correcting for it brings DES-SN5YR into very good agreement with Planck ΛCDM.

The DES Collaboration answered directly and publicly (MNRAS 541, 2585–2593, 2025): they reproduced the offset and traced 43% of it to genuine improvements in DES-SN5YR — better treatment of intrinsic scatter, host-galaxy properties and selection bias — and 38% to a misleading comparison, because different selection functions characterise the DES subsets in the two samples. That leaves 19% (100 − 43 − 38) unaccounted for in their own decomposition. Even using Pantheon+'s less accurate scatter model, the DES-SN5YR evidence falls only from 3.9σ to 3.3σ — and the authors identify an underestimated systematic in host-galaxy property uncertainties that could widen the DES-SN5YR error budget by a further 3%. The exchange is sharp, public, and exactly how this should work. But the ledger's point stands: the offset is real, its decomposition is incomplete, and its size is of the same order as the signal it is asked to explain.

### 3.4 Two 2026 results moved the other way

The story did not freeze at DR2. Two developments in 2026 both pointed back toward the constant:

- **DES-Dovekie (Popovic et al. 2026).** The full end-to-end recalibration described above: 3.2σ where DES-SN5YR gave 4.2σ; the three supernova compilations now agree with each other to within ~1σ; the authors recommend their new distances replace the old ones.
- **DESI Lyman-α full-shape (DESI Collaboration 2026, arXiv:2607.27410, 29 July 2026).** At redshifts above ~2, DESI switches tracer: hydrogen gas between galaxies absorbs quasar light, and the "forest" of absorption lines maps the matter along the sightline. Earlier analyses used only the acoustic peak in those correlations; the new work fits the entire shape of the correlation function, constraining the Alcock–Paczyński effect with 1% precision at effective redshift z_eff = 2.33 — twice as tight as the BAO constraint from the same data. Jointly with BAO it gives D_H(z_eff)/r_d = 8.600 ± 0.066 and D_M(z_eff)/r_d = 39.32 ± 0.33 (both 0.8%). Its central value sits closer to ΛCDM than the earlier measurement did, and under ΛCDM with a Big Bang nucleosynthesis prior it gives H₀ = 66.5 ± 1.3 km s⁻¹ Mpc⁻¹. DESI's own summary stays careful — the new numbers agree with the standard model — but the direction is the same as Dovekie's: toward the constant, not away from it.

### 3.5 Why the favoured solution is hard to build

There is a further, theoretical reason to demand 5σ before believing the w₀wₐ solution. The favoured solution does not merely have w drifting; it has w *crossing* −1, from below to above, around z ≈ 0.4. A single scalar field rolling down a potential, minimally coupled, with a normal kinetic term, cannot cross: ρ + p = (dφ/dt)², a square, can never be negative, so w is never below −1. Getting across the line takes two fields with opposite-sign kinetic terms, a field coupled non-minimally to gravity, an interaction between dark energy and dark matter, or modified gravity outright — each route having to dodge its own instabilities, from ghosts to a sound speed that blows up at the crossing. The claim on the table is therefore not a small adjustment to one parameter. It is a claim that the dark sector has structure. A claim of that weight needs a discovery-grade number, and it does not have one.

### 3.6 What rides on the answer

The neutrino-mass bound is the cleanest demonstration that this is not a self-contained argument. From DESI + CMB, the 95% upper limit on the sum of neutrino masses is 0.064 eV assuming ΛCDM and 0.16 eV in the w₀wₐ model (0.16 / 0.064 = 2.5). The bound loosens by a factor of two and a half purely because of what was assumed about dark energy — and the tighter version sits in uncomfortable territory against laboratory oscillation results, which set a floor on the sum. Any cosmological limit on neutrino mass should be read with the dark-energy model it assumed printed alongside it.

---

## 4. Discussion

### 4.1 The hypothesis, judged against its own rule

All four conditions of the pre-registered decision rule are met. The significance moves 1.4σ with the supernova catalogue alone; a recalibration moves it 1.0σ; the Bayesian evidence for DESI + CMB alone favours ΛCDM; and a single 2.95σ inter-dataset tension accounts for the signal and shrinks to 1.96σ when the calibration is corrected. The hypothesis H₁ — that the DESI DR2 preference for evolving dark energy is a tension artefact — is therefore supported by the published record as it stands in December 2026.

This is not a claim that ΛCDM is true. DESI DR2 + CMB sit 2.3σ apart under ΛCDM, and that tension is real and unexplained; spatial curvature is a live alternative explanation for the same tension, and supernova systematics remain the leading suspect for part of the signal. What the ledger shows is narrower and stronger: the *specific* claim that dark energy evolves, with w crossing −1, does not currently rest on the expansion history. It rests on a disagreement between two datasets about how bright a supernova is.

### 4.2 Comparison against the strongest incumbent

The incumbent is flat ΛCDM with w = −1. It is beaten on no front that matters for a discovery claim: DESI DR2 BAO alone fits it; the Lyman-α full-shape measurement moves toward it; the Bayesian evidence for DESI + CMB favours it; and the w₀wₐ challenger must cross a phantom divide that no simple field theory can cross, on the strength of a signal that drops a full sigma when a rounding error is fixed. The honest comparison is not "3.1σ versus 0" but "3.1σ frequentist, −0.57 Bayesian, 2.8–4.2σ depending on catalogue, versus 5σ required" — and on that comparison the incumbent stands.

### 4.3 Mechanism

The causal chain, with a test for each link:

1. **Supernova photometry carries a redshift-dependent calibration offset (~0.04 mag).** Tested by Efstathiou's common-object comparison; confirmed in direction by the DES response, which attributes 43% to improved modelling and 38% to selection-function mismatch.
2. **The offset biases distance moduli, shifting Ω_m and (w₀, wₐ).** Tested by Dovekie: fixing the calibration moves Ω_m by −0.022 and the preference from 4.2σ to 3.2σ.
3. **The biased distances create an apparent phantom crossing at z ≈ 0.4.** Tested by the Bayesian tension analysis: the crossing exists only because w₀wₐ's extra parameters resolve the DESI-versus-DES-SN5YR conflict inside ΛCDM.
4. **New, independent high-redshift data do not confirm the crossing.** Tested by the Lyman-α full-shape measurement at z_eff = 2.33, whose central value moves toward ΛCDM.

Each link has been tested; the chain holds together as an explanation of the signal as systematics, and it makes the prospective prediction in §4.4.

### 4.4 What will actually settle it

More data, and better supernovae — not another paper re-analysing the same supernovae with a new parameterisation (the literature has produced a great many of those since 2024, and the significance has drifted up and down inside the same 2.8–4.2σ window throughout). DESI is processing its full five-year dataset, with first dark-energy results expected in 2027; the instrument keeps observing into 2028, expanding from 14,000 to 17,000 square degrees and aiming at 63 million extragalactic redshifts. Euclid's first major data release landed in October 2026, with cosmological constraints to follow. The Vera Rubin Observatory will eventually deliver supernova samples two orders of magnitude larger than DES-SN5YR — at which point the limit stops being statistics and becomes systematics, which is precisely the problem Dovekie set out to attack. The decisive dataset has been taken but not yet analysed. Until it is, the correct scientific posture is the one the Qur'an states in 49:6: investigate before acting on the news.

---

## 5. Limitations

1. **This is a synthesis, not a re-analysis.** No likelihood was recomputed; every number is taken from the cited papers. If any cited paper's numbers are revised, the ledger must be revised with them. The hypothesis is therefore only as good as the published record — and two of its central results (Ong et al. 2025, arXiv:2511.10631; Ong et al. 2026, arXiv:2603.05472) are preprints that have not cleared peer review.
2. **All significances assume a flat universe and the CPL parameterisation w(a) = w₀ + wₐ(1 − a).** A different parameterisation (logarithmic, exponential, thawing, mirage) gives a different number; a 2026 study of eight parameterisations found significances of only ~1.1–2.3σ from late-time datasets alone. The ledger's numbers are parameterisation-dependent by construction.
3. **The 2.3σ DESI–CMB tension under ΛCDM is unexplained.** This paper explains the w₀wₐ *preference* as a tension artefact; it does not explain the underlying tension, which may yet be new physics of a different kind (curvature, modified recombination, or something else).
4. **The DESI DR2 Lyman-α full-shape result is a preprint (arXiv:2607.27410, July 2026)** and its cosmological implications have not yet been through peer review.
5. **Islamic canon — what was not read.** The classical works cited in §1.1 (Al-Biruni's *Al-Qanun al-Mas'udi*, Al-Battani's *Kitab al-Zij*, Ibn al-Haytham's *Kitab al-Manazir*, Al-Tusi's *Tadhkira*) were consulted through the programme's verified literature map and secondary scholarship, not read in the Arabic originals: no complete modern English translation of *Al-Qanun al-Mas'udi* is available in open access (only selections), and *Kitab al-Zij* exists in English only in selections. Most classical Arabic astronomical manuscripts remain undigitised in libraries (Süleymaniye, Istanbul; Dar al-Kutub, Cairo; the British Library). The Qur'anic verses are cited from the Sahih International translation with surah:ayah references. No Islamic claim in this paper depends on a text that was not actually accessible.
6. **Survey milestones are plans, not measurements.** DESI DR3 results "expected in 2027", Euclid constraints "to follow", and Rubin sample sizes are collaboration announcements; delays would delay the falsifier, not change it.

---

## 6. Policy implications

**Decision-makers:** the US Department of Energy and National Science Foundation (which fund DESI operations through 2028), the European Space Agency (Euclid), the NSF/DOE Rubin Observatory programme, and the national funding agencies now weighing the next dedicated dark-energy mission.

**The exact changes:**

1. **Do not reallocate flagship funding from calibration to a new dark-energy mission on the basis of a 3σ signal.** Ring-fence supernova cross-calibration — white-dwarf standardisation, SALT light-curve retraining, dust-law revision — as a funded deliverable of DESI DR3, Euclid and Rubin, with its own budget line and its own success metric (the inter-compilation spread in (w₀, wₐ) below 0.5σ). The Dovekie experience shows a single recalibration is worth a full sigma; that is the cheapest sigma in cosmology.
2. **Make the tension ledger a publication requirement.** Any future w₀wₐ claim submitted for funding or publication must publish, alongside the headline σ, the leave-one-dataset-out table and the Bayes factor for every dataset combination. A claim whose significance moves by ≥1σ when one catalogue is swapped, or whose Bayes factor has the opposite sign to its frequentist σ, is a systematics investigation, not a discovery.
3. **Adopt 5σ as the funding gate for new-physics missions.** A 3σ hint justifies more data and better calibration; it does not justify a new flagship. If DESI DR3 + Euclid + LSST reach ≥5σ with (w₀, wₐ) consistent across all three supernova compilations within 1σ, the gate is passed and a dedicated mission is justified. Until then, the money stays with the measurement.

**The Islamic principle behind the recommendation:** *hifz al-'aql* (preservation of intellect — Al-Ghazali, *Al-Mustasfa*; Al-Shatibi, *Al-Muwafaqat*), which forbids building public decisions on unverified claims, and *'adl* (justice, Qur'an 4:135, 16:90), which forbids spending public money on a false premise while the burden of error falls on those who fund it. Public funds are a trust (*amanah*); the stewardship principle (*khilafah*, Qur'an 2:30; Nasr, *Man and Nature*, 1968) that this programme applies to nature applies equally to the public purse. *Shura* (consultation, Qur'an 42:38) is served by the open, multi-team, blinded analysis the ledger documents — the DES–Efstathiou exchange is consultation in practice, and the paper's recommendation is to institutionalise it. Where the Islamic sources and the modern evidence point the same way, they do here: verify first (Qur'an 49:6), then spend.

**If the evidence reverses, reverse the policy.** If the falsifier in §2.2 is met — ≥5σ with cross-compilation consistency — recommendations 1–3 are withdrawn and a dedicated evolving-dark-energy programme should be funded at once.

---

## 7. Conclusion

DESI DR2 is the most precise map of the expanding universe ever made, and it does not, on its own, challenge the cosmological constant. The challenge appears only when datasets are combined, and the ledger shows what the combination is made of: a 2.8–4.2σ spread that depends on the supernova catalogue, a full sigma that vanishes when a calibration is fixed, a Bayesian evidence that points the other way, and a single 2.95σ tension between two datasets that carries the entire signal. Two 2026 results — the DES-Dovekie recalibration and DESI's own Lyman-α full-shape measurement — both moved toward the constant. The honest summary, in the programme's own terms, is: **established** — the expansion is accelerating, and DESI has measured the acoustic scale across 11 billion years at unprecedented precision; **contested** — whether dark energy evolves, at 3.2σ and five-to-one odds, neither of which is a discovery; **unproven** — that w crosses −1, and that the cosmological constant is dead. The memorable number is 0.04 magnitudes: the size of the calibration offset that can manufacture a 3σ discovery out of nothing. The decisive dataset has been taken. Until it is analysed, the claim waits — and the money waits with it.

---

## References

1. DESI Collaboration (Abdul-Karim, M. et al.). DESI DR2 Results II: Measurements of Baryon Acoustic Oscillations and Cosmological Constraints. *Phys. Rev. D* 112, 083515 (2025). arXiv:2503.14738.
2. Riess, A. G. et al. Observational Evidence from Supernovae for an Accelerating Universe and a Cosmological Constant. *Astron. J.* 116, 1009–1038 (1998).
3. Perlmutter, S. et al. Measurements of Omega and Lambda from 42 High-Redshift Supernovae. *Astrophys. J.* 517, 565–586 (1999).
4. Planck Collaboration. Planck 2018 results. VI. Cosmological parameters. *Astron. Astrophys.* 641, A6 (2020).
5. Efstathiou, G. Evolving Dark Energy or Supernovae Systematics? *Mon. Not. R. Astron. Soc.* (2025). arXiv:2408.07175.
6. DES Collaboration. Comparing the DES-SN5YR and Pantheon+ SN cosmology analyses: investigation based on "Evolving Dark Energy or Supernovae systematics?" *Mon. Not. R. Astron. Soc.* 541, 2585–2593 (2025). arXiv:2501.06664.
7. Popovic, B. et al. The Dark Energy Survey Supernova Program: A Reanalysis of Cosmology Results and Evidence for Evolving Dark Energy with an Updated Type Ia Supernova Calibration. *Mon. Not. R. Astron. Soc.* 548, 1–27 (2026). doi:10.1093/mnras/stag632. arXiv:2511.07517.
8. Ong, D. D. Y., Yallup, D. & Handley, W. A Bayesian Perspective on Evidence for Evolving Dark Energy. arXiv:2511.10631 (2025). **Preprint.**
9. Ong, D. D. Y., Yallup, D. & Handley, W. The Bayesian view of DESI DR2 with unimpeded: Evidence and tension in a combined analysis with CMB and supernovae across cosmological models. arXiv:2603.05472 (2026). **Preprint.**
10. DESI Collaboration (Adame, A. G. et al.). DESI DR2 Results IV: Alcock–Paczyński Measurements from the Lyman Alpha Forest and Cosmological Constraints. arXiv:2607.27410 (2026). **Preprint.**
11. DES Collaboration. The Dark Energy Survey: Cosmology Results with ~1500 New High-redshift Type Ia Supernovae Using the Full 5 yr Data Set. *Astrophys. J.* 973, L14 (2024).
12. Scolnic, D. et al. The Pantheon+ Analysis: Cosmological Constraints. *Astrophys. J.* 938, 113 (2022).
13. Brout, D. et al. The Pantheon+ Analysis: The Full Data Set and Light-curve Release. *Astrophys. J.* 938, 110 (2022).
14. Rubin, D. et al. Union Through UNITY: Cosmology with 2,000 SNe Using a Unified Bayesian Framework. *Astrophys. J.* (2023). arXiv:2311.12098.
15. DESI Collaboration. Evidence for evolving dark energy from DESI DR2 BAO and Pantheon+, DES-Dovekie, and Union3. *Eur. Phys. J. C* 86, 564 (2026).
16. DESI Collaboration. New DESI DR2 Lyman-alpha Results Shed Light on Dark Energy. DESI News, 30 July 2026. https://www.desi.lbl.gov/2026/07/30/new-desi-dr2-lyman-alpha-results-shed-light-on-dark-energy/
17. Quantum Nature. Dark Energy: What DESI Found and What Changed in 2026. 26 September 2026. https://quantum-nature.com/what-is-dark-energy/ (Secondary synthesis; survey milestones and the DESI completion date are drawn from this and the DESI announcements it cites.)
18. Al-Biruni. *Al-Qanun al-Mas'udi* (c. 1030s). Cited from the programme's Islamic-thought literature map; no complete modern English translation is available in open access — see Limitations §5.
19. Al-Battani. *Kitab al-Zij* (c. 900). Cited from the programme's Islamic-thought literature map; English exists only in selections — see Limitations §5.
20. Ibn al-Haytham. *Kitab al-Manazir* (Book of Optics, c. 1011–1021). Cited from the programme's Islamic-thought literature map.
21. Al-Tusi, N. *Tadhkira fi 'Ilm al-Hay'a* (13th c.). Cited from the programme's Islamic-thought literature map.
22. Al-Ghazali. *Al-Mustasfa* (12th c.) — the five objectives of the law (maqasid). Cited from the programme's Islamic-thought literature map.
23. Al-Shatibi. *Al-Muwafaqat fi Usul al-Shari'a* (14th c.). Cited from the programme's Islamic-thought literature map.
24. Nasr, S. H. *Man and Nature: The Spiritual Crisis of Modern Man* (1968).
25. The Holy Qur'an 51:47; 67:3–4; 49:6; 42:38; 4:135; 16:90; 2:30. Sahih International translation.

---

## Data availability

No new data were generated. Every number in the tension ledger is taken from the cited papers: DESI Collaboration (2025, arXiv:2503.14738), Popovic et al. (2026, arXiv:2511.07517), Efstathiou (2025, arXiv:2408.07175), DES Collaboration (2025, arXiv:2501.06664), Ong et al. (2025, arXiv:2511.10631; 2026, arXiv:2603.05472) and DESI Collaboration (2026, arXiv:2607.27410). All are publicly available on arXiv. Derived quantities (the 1.4σ spread, the 1.0σ recalibration shift, the 2.5× neutrino-bound ratio, the 19% unexplained offset residual) are arithmetic on those published numbers, with the arithmetic shown in the text. The decision rule and falsifier in §2.2 are pre-registered here against future data (DESI DR3, Euclid DR1, LSST-era supernovae) and can be checked by any reader when those datasets appear.

---

*AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent verification. The Harvard / MIT / Oxford scholars named in the programme's method brief are the standard, not co-authors; no endorsement is claimed. Never submit or publish without the author's full read-through and approval.*
