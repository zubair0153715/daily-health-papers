# 1.25 Kilogauss Is a Floor, Not a Measurement: Band-Edge Censoring and the Dipole-Altitude Correction for β Pictoris b

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent verification.**

**Author:** Zubair Ali, Pharm-D student, SMBBMU Larkana
**Drafting assistant:** Lapis (AI)
**Date:** 2 January 2027
**Field:** Space (astronomy / space) — daily rotation paper

## Abstract

Ortiz Ceballos, Berger & Cendes (arXiv:2609.16720) report the first radio
emission astrometrically localized to a directly imaged exoplanet,
β Pictoris b: rapid, recurring, 40–70% circularly polarized bursts plus
persistent emission at 0.85–3.5 GHz with MeerKAT, localized to the planet
(host star excluded at 4.4σ, planet c at 4.8σ), and interpreted as electron
cyclotron maser instability (ECMI) emission implying a magnetic field
B ≳ 1.25 kG. This paper audits what that number actually is. The 3.5 GHz
maximum is exactly the top of the MeerKAT S-band observing window
(1.75–3.5 GHz), and the burst spectra are reported flat and broadband
across the full band. The cutoff frequency is therefore **right-censored**:
ν_max ≥ 3.5 GHz, with no observed upper bound. 1.25 kG is a floor at the
emission site, not a measurement of the field, and two further corrections
only raise it: if the emission arises at altitude h above the surface of a
dipole, the polar surface field is B_site(1 + h/R)³, i.e. ≥1.66 kG at
h = 0.1R, ≥4.22 kG at h = 0.5R, and ≥10 kG at h = 1R; the one correction
that lowers it, second-harmonic emission, gives ≥0.63 kG and is the named
alternative. **Falsifiable claim:** a follow-up observation covering
3.5–7 GHz at comparable sensitivity will either (a) detect polarized bursts
above 3.5 GHz, raising the floor to B ≥ 2.5 kG at 7 GHz and falsifying any
reading of 1.25 kG as the field value, or (b) find a sharp cutoff below
7 GHz, converting the floor into the first bounded field estimate.
**Named falsifier:** a sensitive 3.5–7 GHz non-detection during a
rotational phase when L/S-band bursts are simultaneously present would
falsify the claim that the cutoff is merely censored and would instead
bound B_site between 1.25 and 2.5 kG. **Causal identification:
association only** for the dynamo-scaling interpretation; the localization
itself is an astrometric identification, not a causal design. The one
clean number: **the celebrated field was measured at the edge of the
instrument, so the true value is unknown by a factor that only a wider
band can close.**

## Keywords

β Pictoris b; exoplanet magnetic fields; electron cyclotron maser;
MeerKAT; censoring; dynamo scaling; auroral radio emission

## 1. Introduction

Planetary magnetic fields govern atmospheric escape, stellar-wind
interaction, and interior structure, yet until now none had been directly
measured beyond the Solar System (Brain, Kao & O'Rourke 2024, cited in
Ortiz Ceballos et al.). ECMI auroral emission is the one direct probe:
its frequency is the electron cyclotron frequency at the source,
ν_c ≈ 2.8 (B/1 kG) GHz, so the highest observed frequency sets a lower
bound on B at the emission site (Treumann 2006, cited ibid.).

β Pictoris b is an unusually clean target: a ~11.9 M_Jup planet at
9.93 AU from a magnetically quiet A6V star 19.63 ± 0.06 pc away, in a
~23 Myr system, rotating in 9.00 ± 0.13 hr (values as tabulated in Ortiz
Ceballos et al., Extended Data Table 3). Four MeerKAT epochs in
2025–2026 (L band 0.856–1.712 GHz; S band 1.75–3.5 GHz) detected a source
in every epoch; after a Gaia-frame astrometric tie, it coincides with
planet b (p ≈ 0.53) and excludes the star (4.4σ) and planet c (4.8σ),
with systematics included. The host star's dipole is independently
limited to ≲0.3 kG, a factor of about 4.2 below the field the S-band
emission requires at the fundamental — so the stellar alternative fails
on both position and physics.

This paper does not dispute the detection. It asks a narrower,
measurement-theoretic question the discovery paper leaves implicit: what
kind of number is "≳1.25 kG", and what observation would turn it into a
bounded estimate? The answer matters because the value is already being
placed on the Christensen, Holzwarth & Reiners (2009) dynamo scaling
relation as a test of that relation, and because seven more directly
imaged giants within 45 pc are proposed as follow-up targets needing a
~5–7× sensitivity gain. If the anchor point is a censored floor, the
scaling test is one-sided, and target selection should be designed
around band coverage, not sensitivity alone.

## 2. Methods

**Analysis plan (stated before results).** (1) Recompute the field floor
from the reported band edges using ν_c ≈ 2.8 (B/1 kG) GHz, at the
fundamental and at the second harmonic. (2) Apply the dipole-altitude
correction B_pole = B_site(1 + h/R)³ for h/R ∈ {0, 0.1, 0.25, 0.5, 1},
the standard dipole falloff, to convert a site field into a surface
polar field. (3) Check whether any reported spectral feature bounds
ν_max from above (a rolloff, a cutoff channel, a non-detection band).
(4) Compute the quiescent radio luminosity from the reported 48 μJy
S-band flux and 19.63 pc distance as a scale check. No new observations
were taken; every input traces to Ortiz Ceballos et al.
(arXiv:2609.16720), including its Extended Data tables. Research agents
(Co-Scientist / Denario / EvoScientist / Mimosa) were not used: they
remain blocked on API-key authentication in this workspace, and no key
was requested or invented for this run.

**Literature sweep.** Modern leg: the latest local daily digest
(2026-11-14, which is pharmacy-focused and contains no space items — a
stated gap) plus targeted arXiv/web checks on 2 January 2027, which
surfaced the β Pic b preprint (posted September 2026, reported in the
press 26 December 2026), the DS Tucanae A b magnetic-siphoning paper
(Nature Astronomy, 24 December 2026), and the PROTEUS interior–atmosphere
framework (arXiv:2612.49162, 30 December 2026). β Pic b was chosen
because it is the only one of the three whose headline number is a
censored bound, which is testable by a single named observation.
Islamic-canon leg: for space/astronomy the map names Al-Biruni
(*Kitab al-Hind*, c. 1030; *Al-Qanun al-Mas'udi*, c. 1030s), Al-Battani
(*Kitab al-Zij*, c. 900), Ibn al-Haytham (*Kitab al-Manazir*,
c. 1011–1021), and Al-Tusi (*Tadhkira fi 'Ilm al-Hay'a*). The relevant
inheritance here is methodological: Ibn al-Haytham's experimental
programme in the *Manazir* — vary one condition, observe, and let the
observation arbitrate — is exactly the discipline a band-edge audit
applies to a modern instrument. Works not consulted in full are named
in Limitations; no Islamic text is quoted.

## 3. Results

**3.1 The floor is set by the instrument, not the planet.** The most
polarized burst (~70%) was detected "up to 3.5 GHz, the top of the
observing band" (Ortiz Ceballos et al.), and "the spectra for all bursts
are flat and broadband, with emission present across the full band."
There is no reported rolloff, cutoff channel, or higher-frequency
non-detection. Statistically, ν_max is right-censored at 3.5 GHz: the
data are consistent with a cutoff at 3.51 GHz and equally consistent
with one at 10 GHz. The corresponding floors are:

| Frequency reached | B_site floor (fundamental) | B_site floor (2nd harmonic) |
|---|---|---|
| 0.856 GHz (L-band bottom) | 0.31 kG | 0.15 kG |
| 1.712 GHz (L-band top) | 0.61 kG | 0.31 kG |
| 3.5 GHz (S-band top, observed) | **1.25 kG** | 0.63 kG |
| 5 GHz (proposed) | 1.79 kG | 0.89 kG |
| 7 GHz (proposed) | 2.50 kG | 1.25 kG |
| 10 GHz (proposed) | 3.57 kG | 1.79 kG |

**3.2 Altitude only raises the surface field.** ECMI sources in Solar
System and ultracool-dwarf aurorae sit above the surface along auroral
field lines. For a dipole, B falls as (R/(R+h))³, so a site floor of
1.25 kG implies a polar surface floor of 1.25 kG (h = 0), 1.66 kG
(h = 0.1R), 2.44 kG (h = 0.25R), 4.22 kG (h = 0.5R), or 10.0 kG
(h = 1R). The discovery paper's dynamo-scaling placement already
converts to an internal-field convention with an upward arrow; this
audit adds that the arrow's length is unconstrained by the radio data
alone, because neither ν_max nor h is measured. **Effect size with
uncertainty:** the defensible statement is B_site ≥ 1.25 kG
(fundamental) or ≥ 0.63 kG (second harmonic), with no data-driven upper
bound; quoting "1.25 kG" without the inequality understates the field
by an unknown factor ≥ 1.

**3.3 Scale check.** The quiescent S-band flux of 48 μJy at 19.63 pc
gives L_ν = 4πd²S ≈ 2.2 × 10¹³ erg s⁻¹ Hz⁻¹, consistent with the
radio-overluminous ultracool-dwarf regime the authors report (3.1 dex
above the Güdel–Benz relation if the system's soft X-rays,
log L_X = 26.5, share the radio origin). This confirms the source is in
the auroral, rotation-powered class rather than a wind-driven one; the
authors separately show wind-driven power under-predicts the emission
by ~3 orders of magnitude and a planet–moon Alfvénic driver by more
than one order of magnitude.

**3.4 Comparison against the strongest incumbent interpretation.** The
incumbent reading is "first direct measurement, B ≳ 1.25 kG, consistent
with dynamo scaling." The audit's reading is strictly weaker and
therefore safer: a one-sided bound that is *consistent with* dynamo
scaling for any true field above the floor, including fields several
times larger that would sit above the scaling line. A one-sided test
cannot confirm a scaling relation; it can only fail to falsify it from
below. The incumbent is not wrong — it is incomplete in a way that
matters for the next observation.

## 4. Discussion

**Mechanism.** The proposed chain is magnetosphere–ionosphere coupling:
rapid rotation (P ≈ 9 hr) plus a kilogauss field plus plasma loading
drives field-aligned currents, precipitating electrons, and ECMI bursts
modulated by rotation — the ~8 hr separation between L-band bursts is
comparable to the rotation period, and the polarization handedness
flips between epochs as expected when opposite magnetic hemispheres
rotate into view. Each link has a test: rotation modulation predicts
burst recurrence at P_rot in a longer campaign; handedness flips predict
a tilted dipole geometry; and the ECMI identification itself predicts a
sharp high-frequency cutoff at ν_c(B_max), because no field line in the
magnetosphere exceeds the polar surface field. That last prediction is
the one the current band cannot test, because the band ends first.

**Why censoring is the binding constraint.** Sensitivity improvements
(the proposed 5–7× for next-generation arrays) will find more planets,
but for β Pic b itself the unknown is not flux — bursts are detected at
high significance across the full band — it is frequency coverage. A
single epoch spanning 3.5–7 GHz, simultaneous with L/S-band monitoring
to control for rotational phase and burst intermittency, would either
raise the floor to 2.5 kG or bound the field between 1.25 and 2.5 kG
(fundamental). Either outcome is a publishable, decision-changing
result; neither is obtainable by longer integration inside 0.85–3.5 GHz.
The same logic applies to the seven proposed follow-up giants: a survey
that only covers up to 3.5 GHz will manufacture a pile-up of
"≥1.25 kG" floors that looks like a physical clustering at 1.25 kG and
is in fact the instrument's edge — the classic censoring artefact.

**Relation to the Islamic canon.** Ibn al-Haytham's *Kitab al-Manazir*
(c. 1011–1021) is the methodological ancestor of this audit: his optics
advanced by constructing situations where rival accounts predicted
different observations and then looking. Al-Biruni's geodesy likewise
reported a measured quantity with its method exposed so others could
check it. The modern equivalent is reporting a bound as a bound and
designing the observation that converts it into a measurement. Nothing
in the canon bears on β Pic b's field value itself, and this paper
claims no such bearing; the canon leg contributes method and the policy
frame below, not astrophysical evidence.

## 5. Limitations

1. **Single preprint source.** All inputs come from Ortiz Ceballos,
   Berger & Cendes (arXiv:2609.16720), which had not completed peer
   review at the time of writing. If the localization or the ECMI
   identification falls, this audit falls with it.
2. **No access to visibility data.** The MeerKAT data are in the SARAO
   archive under capture blocks listed by the authors, some possibly
   still proprietary; this paper re-analysed published numbers only and
   could not inspect channel-level spectra near 3.5 GHz for a partial
   rolloff the text does not report.
3. **Harmonic ambiguity.** If the emission is at the second harmonic,
   every floor in this paper halves (≥0.63 kG at the site). The
   discovery paper argues the fundamental; this audit carries both.
4. **Dipole assumption.** The altitude correction assumes a centred
   dipole; multipolar surface fields would change the (1 + h/R)³ factor
   in either direction.
5. **Digest gap.** The latest local research digest is dated
   2026-11-14 and is pharmacy-focused; the space sweep therefore rests
   on targeted arXiv/web checks of 2 January 2027, not a systematic
   survey.
6. **Islamic canon gaps.** Ibn al-Haytham's *Kitab al-Manazir* and
   Al-Biruni's *Al-Qanun al-Mas'udi* were used via the verified
   literature map's bibliographic record, not read in full in Arabic;
   Al-Tusi's *Tadhkira* was not consulted. Many classical Arabic
   manuscripts remain undigitised (e.g. in the Süleymaniye and Dar
   al-Kutub collections); no claim to have read the full canon is made.

## 6. Policy implications

**Decision-maker:** the time-allocation committees of MeerKAT/SARAO and
of the next-generation radio observatories that will survey the seven
remaining directly imaged giants within 45 pc, and the editors who set
reporting standards for exoplanet magnetic-field claims.

**Exact change requested:** (i) approve one simultaneous
0.85–7 GHz epoch on β Pictoris b (full rotation, ≥9 hr) before further
same-band monitoring, with the pre-registered decision rule in the
Abstract — detection above 3.5 GHz raises the floor, a phase-controlled
non-detection bounds the field; (ii) require any survey proposal for
auroral exoplanet emission to state its band top as an explicit
censoring limit on B, so that floors are never plotted as measurements
on dynamo-scaling diagrams. If the 3.5–7 GHz epoch finds a cutoff, this
recommendation reverses: same-band monitoring for obliquity and
rotation geometry then becomes the priority.

**Islamic principle:** *khilafah* (stewardship/trusteeship, Qur'an
2:30) applied to shared scientific infrastructure — telescope time and
the published record are a trust, and spending scarce hours re-measuring
inside a band that cannot answer the open question, while reporting a
floor in language readers take as a value, is a stewardship failure;
*shura* (consultation, Qur'an 42:38) supports the open, pre-registered
decision rule, so the community agrees in advance what each outcome
will mean. Primary sources: Qur'an 2:30 and 42:38, as catalogued in the
programme's Islamic-thought literature map; the maqasid framing follows
Al-Shatibi's *Al-Muwafaqat fi Usul al-Shari'a* (systematising
Al-Ghazali's *Al-Mustasfa*), here hifz al-'aql, preservation of
intellect, through an honest public record. No verse is quoted from
memory; references are given for verification.

## 7. Conclusion

β Pictoris b's auroral radio detection is a genuine first, and its
1.25 kG field is a genuine floor — set by the top of the MeerKAT S
band, raised by any emission altitude, and halved only under the
second-harmonic alternative. The field's true value is unknown by a
factor of at least one and plausibly several. One wider-band,
phase-controlled epoch converts the floor into either a higher floor
or the first bounded exoplanet magnetic-field estimate. Until then,
the honest number carries its inequality sign.

## References

1. Ortiz Ceballos, K. N., Berger, E. & Cendes, Y. Discovery of radio
   emission from the exoplanet β Pictoris b. arXiv:2609.16720 (2026).
   Preprint, not peer-reviewed at time of writing.
2. Christensen, U. R., Holzwarth, V. & Reiners, A. Energy flux
   determines magnetic field strength of planets and stars. *Nature*
   457, 167–169 (2009). doi:10.1038/nature07626.
3. Treumann, R. A. The electron-cyclotron maser for astrophysical
   application. *Astronomy and Astrophysics Review* 13, 229–315 (2006).
   doi:10.1007/s00159-006-0001-y.
4. Brain, D. A., Kao, M. M. & O'Rourke, J. G. Exoplanet Magnetic
   Fields. *Reviews in Mineralogy and Geochemistry* 90, 375–410 (2024).
   doi:10.2138/rmg.2024.90.11.
5. Kao, M. M. et al. The Strongest Magnetic Fields on the Coolest Brown
   Dwarfs. *Astrophysical Journal Supplement Series* 237, 25 (2018).
   doi:10.3847/1538-4365/aac2d5.
6. Cendes, Y., Williams, P. K. G. & Berger, E. A Pilot Radio Search
   for Magnetic Activity in Directly Imaged Exoplanets. *Astronomical
   Journal* 163, 15 (2022). doi:10.3847/1538-3881/ac32c8.
7. Shiohira, Y. et al. A search for auroral radio emission from
   β Pictoris b. *Monthly Notices of the Royal Astronomical Society*
   528, 2136–2144 (2024). doi:10.1093/mnras/stad3990.
8. Lichtenberg, T. et al. PROTEUS: simulating the coupled
   interior-atmosphere evolution of rocky planets through deep time.
   arXiv:2612.49162 (2026); *Journal of Open Source Software* 11, 9917
   (2026). (Sweep context; not used in the analysis.)
9. Ibn al-Haytham. *Kitab al-Manazir* (Book of Optics), c. 1011–1021.
10. Al-Biruni. *Kitab al-Hind*, c. 1030; *Al-Qanun al-Mas'udi*,
    c. 1030s.
11. Al-Shatibi. *Al-Muwafaqat fi Usul al-Shari'a* (8th c. AH; English
    trans. Nyazee, Garnet, 2012) — maqasid al-shariah.
12. Qur'an 2:30 (khilafah); Qur'an 42:38 (shura). Cited by reference
    for verification; not quoted.

## Data availability

All numerical inputs are taken from reference 1 (arXiv:2609.16720),
including Extended Data Tables 1 and 3; the MeerKAT visibility data are
archived by SARAO under the capture-block IDs listed there. The
arithmetic in §3 (cyclotron floors, dipole-altitude factors, radio
luminosity) is reproducible from the formulae stated in §2. No new data
were collected, and nothing in this draft has been submitted or
published anywhere.
