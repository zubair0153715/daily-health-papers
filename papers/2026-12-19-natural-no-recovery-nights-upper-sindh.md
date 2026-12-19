# The Heat Is Moving Into the Night: Compound 45 °C Days with 30 °C Nights Fell in Upper Sindh, 1980–2025, While Warm Nights Rose

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent verification.**

**Author:** Zubair Ali, Pharm-D student, SMBBMU Larkana (ORCID 0009-0001-5921-7509)
**Drafting assistant:** Lapis (AI)
**Date:** 19 December 2026
**Field:** Natural Science

## Abstract

**Question.** In upper Sindh, are "no-recovery" heat days — a day reaching at least 45 °C whose night never falls below 30 °C — becoming more frequent, as a simple warming story predicts?

**Falsifier, stated before the results.** If the annual count of such compound days in Larkana, Jacobabad and Sukkur shows a zero or negative 1980–2025 trend in ERA5 reanalysis, the claim "compound extreme heat is increasing in upper Sindh" is rejected for this metric and this dataset, however warm the nights alone become.

**Method.** Daily maximum and minimum 2 m temperature, 1 January 1980 to 31 December 2025 (16,802 days per site), were retrieved from the Open-Meteo Historical Weather API pinned to the ERA5 model (`models=era5`), for Larkana, Jacobabad, Sukkur, Karachi (coastal comparator) and Multan (Punjab comparator). Annual counts of days ≥45 °C, nights ≥30 °C, and compound days meeting both were computed, with ordinary least-squares trends and 95% confidence intervals, plus threshold sensitivity checks. **Association only** — this is a descriptive trend analysis of reanalysis data, not a causal attribution design.

**Results.** The claim is rejected. In Larkana, compound days fell from 13.7 per year (1980–1999) to 8.2 per year (2016–2025), a trend of −2.3 days per decade (95% CI −3.5 to −1.1). Jacobabad fell from 9.4 to 4.6 per year (−2.0 per decade, 95% CI −2.8 to −1.2) and Sukkur from 7.4 to 2.7 (−1.7 per decade, 95% CI −2.5 to −0.9). Over the same record, nights ≥30 °C rose in all three cities (Larkana 53.3 → 61.8 per year; +2.3 per decade, 95% CI −0.4 to +4.9), mean minimum temperature rose by about 0.5 °C between the first and last periods, and mean maximum temperature slightly fell. Karachi never recorded a compound day in 46 years, yet its nights ≥30 °C rose from 0.5 to 6.5 per year (+1.6 per decade, 95% CI +0.7 to +2.5).

**Conclusion.** Upper Sindh's heat risk is not simply intensifying on the hottest afternoons; in ERA5 it is shifting into the night. A heat-action trigger set only at 45 °C daytime temperature will fire *less* often over time even as night-time recovery worsens. The one clean number: **Larkana lost about 2.3 no-recovery days per decade while gaining warm nights** — the trigger, not just the temperature, needs redesign.

## Keywords

extreme heat; warm nights; diurnal temperature range; ERA5; Larkana; Jacobabad; Sindh; Pakistan; heat action plan; climate adaptation

## Introduction

Jacobabad in upper Sindh is routinely described as one of the hottest inhabited places on Earth. Laboratory work on moist-heat tolerance notes that during the spring 2022 heatwave, wet-bulb temperatures there reached about 33 °C on multiple days alongside dry-bulb temperatures near 50 °C (Vecellio et al., 2023). Station-based analysis has shown that wet-bulb temperatures above 35 °C — the theoretical upper limit for human thermoregulation — have already been reported briefly at a small number of subtropical stations, and that extreme humid heat has more than doubled in frequency since 1979 (Raymond, Matthews & Horton, 2020). The natural expectation for a place like Larkana or Jacobabad is therefore "more of everything": hotter days, hotter nights, and more days on which the two coincide, leaving the body no night-time recovery.

That expectation is testable, and it is the claim this paper tests. It matters because heat policy in Pakistan is commonly keyed to daytime maximum temperature. If the compound day–night extreme is moving in the opposite direction to warm nights, a daytime-only trigger will systematically under-fire precisely as night-time risk grows.

Recent work makes this a live question rather than a foregone conclusion. A 1980–2025 ERA5 analysis of Pakistan reported asymmetric day–night warming: in Sindh, minimum temperature rose about +0.28 °C per decade while maximum temperature was essentially flat (+0.02 °C per decade), compressing the diurnal temperature range (Research Square preprint, posted 15 October 2026; not peer-reviewed). Pakistan Meteorological Department reporting of its 1981–2025 assessment likewise describes night-time temperatures rising faster than daytime temperatures nationally (+0.26 vs +0.20 °C per decade), with upper Sindh among the regions recording 20–30 nights per year above 30 °C. Neither source, however, counts the compound event itself — the specific day that is both extremely hot and followed by a night with no recovery — city by city. That count is this paper's contribution.

The Islamic canon relevant to this question is not decorative. Seyyed Hossein Nasr's *Man and Nature: The Spiritual Crisis of Modern Man* (1968) argued that the ecological crisis is rooted in a loss of the sense of nature as sacred — a trust rather than a possession. The Qur'anic term at the centre of that ethic is *khalifah* (Qur'an 2:30), read by modern Muslim environmental writers as trusteeship/stewardship of the earth. Section 7 applies that principle, with *hifz al-nafs* (preservation of life, one of the five objectives of the law systematised by Al-Ghazali in *Al-Mustasfa* and Al-Shatibi in *Al-Muwafaqat*), to the specific policy decision this result creates.

## Methods

### Analysis plan (stated before results)

1. **Primary claim:** annual compound days (Tmax ≥45 °C and same-calendar-day Tmin ≥30 °C) increased over 1980–2025 in Larkana, Jacobabad and Sukkur.
2. **Falsifier:** a zero or negative trend, or a lower mean in 2016–2025 than in 1980–1999, in these cities rejects the claim for this metric/dataset.
3. **Comparators:** Karachi (coastal, humid, lower Tmax) and Multan (Punjab plains) test whether any pattern is specific to upper Sindh.
4. **Sensitivity:** repeat the compound count at 44/29 °C, 46/30 °C and 45/29 °C thresholds; repeat with the *following* night's minimum (Tmax on day *i* ≥45 °C and Tmin on day *i+1* ≥30 °C); compute the share of ≥45 °C days that are compound.
5. **Uncertainty:** report effect sizes with 95% confidence intervals from the trend regression; no p-values alone.

### Data

Daily `temperature_2m_max` and `temperature_2m_min` were retrieved on 19 December 2026 from the Open-Meteo Historical Weather API, which serves ERA5 reanalysis (0.25°, ~25 km, from 1940) and advises using ERA5 or ERA5-Land exclusively for multi-decadal climate study. The query pinned `models=era5` so a single model covers the whole record (the default blend switches models in 2017 and can introduce steps). Coordinates requested and grid cells returned: Larkana (27.56, 68.21 → 27.50, 68.25), Jacobabad (28.28, 68.44 → 28.25, 68.50), Sukkur (27.71, 68.86 → 27.75, 68.75), Karachi (24.86, 67.00 → 25.00, 67.00), Multan (30.16, 71.52 → 30.25, 71.50). Each series contains 16,802 days, 1980-01-01 to 2025-12-31, timezone Asia/Karachi. Annual counts were computed directly from the daily series; trends are OLS slopes of annual count on year, expressed per decade.

**Causal identification: association only.** No counterfactual, instrument or natural experiment is claimed. ERA5 is a reanalysis — a model constrained by observations — not a station record, and it is known to underestimate highly localised humid-heat extremes (Raymond et al., 2020). Trends here describe what ERA5 shows at ~25 km resolution; attribution to greenhouse gases, irrigation, aerosols or urbanisation is discussed as mechanism hypotheses, not identified effects.

Research agents (Mimosa, Co-Scientist, Denario, EvoScientist) were not used: per the install log they remain blocked on API-key authentication in this environment, and no key was requested or invented for this run. The daily research digest series ends 14 November 2026, so the literature sweep used targeted web checks instead.

## Results

### Compound days fell in all three upper-Sindh cities

| City | Compound days/yr 1980–1999 | 2000–2015 | 2016–2025 | Trend/decade (95% CI) |
|---|---|---|---|---|
| Larkana | 13.7 | 9.1 | 8.2 | −2.3 (−3.5, −1.1) |
| Jacobabad | 9.4 | 5.4 | 4.6 | −2.0 (−2.8, −1.2) |
| Sukkur | 7.4 | 4.3 | 2.7 | −1.7 (−2.5, −0.9) |
| Multan | 3.4 | 2.9 | 3.3 | −0.2 (−0.8, +0.5) |
| Karachi | 0.0 | 0.0 | 0.0 | 0.0 |

The decline is driven by the daytime side. Days ≥45 °C fell from 22.1 to 13.0 per year in Larkana (trend −3.6/decade, 95% CI −5.2 to −1.9), 19.5 to 13.0 in Jacobabad (−3.1/decade, 95% CI −4.7 to −1.6), and 14.9 to 7.3 in Sukkur (−3.0/decade, 95% CI −4.5 to −1.6). Mean annual Tmax eased slightly (Larkana 34.56 °C in 1980–1999 → 34.31 °C in 2016–2025), consistent with the flat Sindh Tmax trend in the 2026 preprint cited above.

### Warm nights rose everywhere

| City | Nights ≥30 °C/yr 1980–1999 | 2016–2025 | Trend/decade (95% CI) | Mean Tmin 1980–1999 → 2016–2025 |
|---|---|---|---|---|
| Larkana | 53.3 | 61.8 | +2.3 (−0.4, +4.9) | 21.12 → 21.60 °C |
| Jacobabad | 60.4 | 67.7 | +1.2 (−1.5, +3.9) | 20.96 → 21.38 °C |
| Sukkur | 42.5 | 49.8 | +1.8 (−0.9, +4.4) | 21.00 → 21.49 °C |
| Multan | 49.4 | 54.2 | +0.4 (−2.3, +3.1) | 19.92 → 20.81 °C |
| Karachi | 0.5 | 6.5 | +1.6 (+0.7, +2.5) | 21.96 → 23.00 °C |

The night-side trends in upper Sindh are positive but individually imprecise (confidence intervals include zero); the direction is consistent across all five cities and matches the published Sindh Tmin trend of about +0.28 °C/decade. Karachi is the cleanest signal: a thirteen-fold rise in ≥30 °C nights from a near-zero base, with a trend interval excluding zero — in a city that never once reaches the compound threshold.

### Robustness

- **Thresholds:** the compound decline holds at every threshold pair tested. Larkana 1980–1999 → 2016–2025: 44/29 °C, 26.8 → 19.9/yr; 46/30 °C, 8.2 → 5.0/yr; 45/29 °C, 17.6 → 10.8/yr. Jacobabad and Sukkur show the same pattern (e.g. Sukkur 46/30 °C: 4.5 → 1.1/yr).
- **Following-night definition:** using the next calendar day's Tmin barely changes the counts (Larkana 13.1 → 8.7/yr; trend −2.0/decade, 95% CI −3.1 to −0.8).
- **Share:** the fraction of ≥45 °C days that are also ≥30 °C nights was roughly stable in Larkana (61.8% in 1980–1999, 63.1% in 2016–2025) and fell in Jacobabad (48.1% → 35.4%) and Sukkur (49.7% → 37.0%). The compound decline is therefore not an artefact of nights cooling — nights warmed; there were simply fewer extreme afternoons for them to coincide with.
- **Season and runs:** compound days are concentrated in May–June (Larkana: 138 in May, 331 in June, 30 in July, 2 in August, over 46 years). The longest Larkana compound run was 15 consecutive days; its worst single year was 2016 (24 compound days), a reminder that a falling mean does not remove episodic extremes.

## Discussion

### Mechanism

Three links explain how nights can warm while compound extremes fall, each testable:

1. **Diurnal-range compression in irrigated plains.** The 2026 Pakistan preprint links plains DTR compression to declining surface solar radiation and rising water vapour (detrended correlations), strongest in monsoon/post-monsoon. More atmospheric moisture and cloud raise night minima while capping afternoon maxima. *Test:* regress Larkana June Tmax/Tmin on ERA5 humidity and cloud cover by decade.
2. **Irrigation and land-surface change.** Upper Sindh is canal-irrigated; expanded irrigation and cropping raise evapotranspiration, cooling days and humidifying nights. *Test:* compare compound-day trends in irrigated grid cells against nearby non-irrigated Thar cells at the same latitude.
3. **Reanalysis behaviour.** ERA5 assimilates a changing observing network; some of the Tmax decline could be assimilation artefact rather than climate. *Test:* repeat the count on Pakistan Meteorological Department station records for Jacobabad/Larkana and on ERA5-Land (0.1°). If stations show flat or rising ≥45 °C days, the ERA5 result must be revised — this is the single most important check, because Raymond et al. (2020) showed reanalysis underestimates localised extremes.

### Comparison against the strongest incumbent

The incumbent account is "Pakistan is getting hotter in every way that matters, so existing daytime thresholds will trigger more often." The PMD 1981–2025 assessment supports rising national means and more hot days in parts of the south, and station records support Jacobabad's extreme reputation. This paper does not contradict those findings; it shows they do not imply a rising compound day–night count in ERA5 for upper Sindh. The incumbent metric (daytime Tmax alone) and the compound metric now move in opposite directions, which is exactly the situation in which trigger design, not just temperature, determines whether warnings fire.

A second incumbent — wet-bulb temperature as the sole health metric — is also incomplete here: Vecellio et al. (2023) show empirically determined moist-heat tolerance limits are lower than the classic 35 °C, and night-time minima govern recovery, sleep and next-day labour capacity in ways a peak wet-bulb hour does not capture. Compound day–night counts and warm-night counts are complements to wet-bulb monitoring, not replacements.

## Limitations

1. **Reanalysis, not stations.** ERA5 at 0.25° smooths urban heat islands and local extremes; absolute counts (e.g. Larkana 13.0 days ≥45 °C/yr in 2016–2025) will differ from station counts. Trend signs are the claim, and they need station confirmation.
2. **Dry-bulb only.** Humidity is not in the primary metric; a 44 °C humid day can be more dangerous than a 46 °C dry one. Wet-bulb compound counts are the obvious extension.
3. **Imprecise night trends.** Upper-Sindh warm-night trend intervals include zero; the paper claims consistency of direction across cities and with published Tmin trends, not city-level significance.
4. **No causal attribution.** Irrigation, aerosols, circulation and assimilation changes are hypotheses with named tests, not identified effects. **Association only.**
5. **Islamic canon gaps.** Nasr (1968) was consulted via the digitised copy and secondary verification; Al-Ghazali's *Al-Mustasfa* and Al-Shatibi's *Al-Muwafaqat* are cited for the maqasid framework as catalogued in the programme's literature map, not from a full reading of the Arabic texts in this run. Classical works on water, land and public welfare that exist only in undigitised manuscripts (e.g. in the Süleymaniye and Dar al-Kutub collections) were not available and are not claimed.
6. **Single-model, single-query reproducibility.** Results depend on Open-Meteo's ERA5 serving; the exact query is given in Data Availability so anyone can re-run it.

## Policy implications

**Decision-maker:** the Provincial Disaster Management Authority (PDMA) Sindh, with the Pakistan Meteorological Department (PMD) as technical authority, and district administrations of Larkana, Jacobabad and Sukkur as implementers.

**Exact change recommended:** replace any heat-action trigger keyed solely to forecast Tmax ≥45 °C with a two-key trigger for upper Sindh, effective from the 2027 heat season: (a) forecast Tmax ≥44 °C, **or** (b) forecast Tmin ≥30 °C for two consecutive nights following a ≥42 °C day — with the night key activating cooling centres staying open overnight, hospital heat-ward staffing, and load-shedding exemption for water pumping in the affected district. Publish, each June, the count of trigger days under both the old and new rules so the change is auditable.

**Why:** under the old rule, Larkana's trigger would have fired on 22.1 days/yr in 1980–1999 but only 13.0 days/yr in 2016–2025 in ERA5 — a 41% fall in warnings — while ≥30 °C nights rose from 53.3 to 61.8/yr. The old trigger increasingly certifies "no emergency" on nights when recovery is worst.

**Reversal condition:** if PMD station records for Larkana/Jacobabad show ≥45 °C days flat or rising over 1980–2025 (contradicting ERA5), retain the 45 °C day key at full weight and treat the night key as additional, not substitutive. If station and ERA5 agree, the two-key design stands.

**Islamic principle.** This is *hifz al-nafs* — preservation of life, the second of the five objectives of the law in Al-Ghazali's *Al-Mustasfa*, systematised by Al-Shatibi in *Al-Muwafaqat fi Usul al-Shari'a* — applied through *khilafah*, stewardship of the earth as a trust (Qur'an 2:30), the ethic Nasr (1968) recovered for the environmental crisis. A warning system that fires less as night risk grows fails that trust in a measurable way; *maslaha* (public interest) requires the trigger to track the harm, not the habit. The modern evidence and the Islamic principle point the same way here: protect life where the risk actually is — increasingly, at night, and disproportionately for those without cooling, which is also the *'adl* (justice, Qur'an 4:135; 16:90) test of who bears the burden.

## Conclusion

The falsifiable claim failed, and the failure is the finding. In ERA5, upper Sindh's no-recovery days — 45 °C afternoons with 30 °C nights — fell by roughly 40–60% between 1980–1999 and 2016–2025 (Larkana 13.7 → 8.2/yr; Jacobabad 9.4 → 4.6; Sukkur 7.4 → 2.7), because extreme afternoons became rarer even as warm nights became more common. Heat risk in Larkana, Jacobabad and Sukkur is shifting into the night. Policy keyed only to the afternoon will miss it. The next step is not another reanalysis paper; it is the station-record check named above, and a two-key trigger piloted in one district for one season with published counts.

## References

1. Raymond, C., Matthews, T. & Horton, R. M. (2020). The emergence of heat and humidity too severe for human tolerance. *Science Advances*, 6(19), eaaw1838. doi:10.1126/sciadv.aaw1838 (PMID 32494693).
2. Vecellio, D. J. et al. (2023). Greatly enhanced risk to humans as a consequence of empirically determined lower moist heat stress tolerance. *Proceedings of the National Academy of Sciences*, 120(42), e2305427120. doi:10.1073/pnas.2305427120.
3. Asymmetric day–night warming across Pakistan, 1980–2025: diurnal temperature range compression in the irrigated Indus plains and expansion in the Karakoram. *Research Square* preprint, posted 15 October 2026. https://www.researchsquare.com/article/rs-11084129/latest.pdf (not peer-reviewed; cited for its Sindh Tmin/Tmax trends).
4. Pakistan Meteorological Department assessment, "How the Climate of Pakistan has Changed: Evidence from 45-year Data Record" (1981–2025), as reported in *The News*, "Pakistan faces frequent climate extremes". https://www.thenews.pk/print/1435219-pakistan-faces-frequent-climate-extremes
5. Open-Meteo. Historical Weather API documentation (ERA5 0.25° from 1940; ERA5-Land 0.1° from 1950; advice to use ERA5/ERA5-Land for multi-decadal study). https://open-meteo.com/en/docs/historical-weather-api
6. Nasr, S. H. (1968). *Man and Nature: The Spiritual Crisis of Modern Man*. George Allen & Unwin.
7. Qur'an 2:30 (khalifah); 4:135 and 16:90 ('adl). Cited by surah:ayah; no translation quoted.
8. Al-Ghazali (1058–1111). *Al-Mustasfa* (five necessities of the law). Al-Shatibi (d. 1388). *Al-Muwafaqat fi Usul al-Shari'a* (maqasid systematisation; English trans. Nyazee, Garnet, 2012). As catalogued in the programme's Islamic-thought literature map.
9. Allen, M. R. (2009). Warming caused by cumulative carbon emissions. *Nature*, 458, 1163–1166. (Method standard: one clean quantitative relationship.)
10. Pacala, S. & Socolow, R. (2004). Stabilization wedges: solving the climate problem for the next 50 years with current technologies. *Science*, 305(5686), 968–972. (Method standard.)

## Data availability

All numbers derive from the Open-Meteo Historical Weather API query: `https://archive-api.open-meteo.com/v1/archive?latitude=<lat>&longitude=<lon>&start_date=1980-01-01&end_date=2025-12-31&daily=temperature_2m_max,temperature_2m_min&timezone=Asia%2FKarachi&models=era5` with coordinates as listed in Methods, retrieved 19 December 2026. Annual counts computed in this run are saved at `hidden_files/2026-12-19-natural-heat-annual-counts.json` in the goal workspace. ERA5 is produced by ECMWF for the Copernicus Climate Change Service; Open-Meteo data are CC BY 4.0. No other datasets were used. No data were invented; every number above traces to that query or to a cited reference.
