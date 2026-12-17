# The Comparator Gradient: Why GLP-1 Drugs Look Neuroprotective in Records but Null in evoke — a Falsifiable Timing-and-Comparator Synthesis

> AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent verification.
> Author: Zubair Ali, Pharm-D student, SMBBMU Larkana (ORCID 0009-0001-5921-7509). Drafting assistant: Lapis.
> Date: 17 December 2026. Field: Brain (neuroscience), daily rotation.

## Abstract

**Question.** Do glucagon-like peptide-1 receptor agonists (GLP-1 RAs) protect the brain, or does the apparent protection shrink as the comparator gets closer to the drug itself and vanish under randomisation after symptoms begin?

**Falsifiable claim.** The GLP-1–dementia association is primarily a *comparator-and-timing* phenomenon: effect estimates will move monotonically toward the null as the comparator changes from insulin → metformin → older GLP-1 RAs → placebo in symptomatic disease, and any true preventive effect, if it exists, acts before amyloid-confirmed symptoms, not after. **Named falsifier:** a randomised prevention trial in cognitively unimpaired people with type 2 diabetes showing no reduction in incident mild cognitive impairment/dementia despite adequate exposure would kill the timing half; a randomised trial in symptomatic Alzheimer's disease (AD) showing a CDR-SB benefit ≥0.5 points would kill the comparator half. The second falsifier has already been tested and failed to appear.

**Methods.** Pre-stated synthesis of (i) the two phase 3 evoke/evoke+ randomised trials of oral semaglutide 14 mg in early AD (n=3,808), pooled here by fixed-effect inverse-variance from published estimates; (ii) a 2026 meta-analysis of 7 GLP-1 RA trials in AD/MCI (n=4,132); and (iii) large observational/target-trial-emulation estimates in type 2 diabetes, ordered by comparator. E-values were computed for the observational hazard ratios. Causal identification: **RCT for symptomatic treatment; association only for prevention** (bold, per method brief).

**Results.** Pooled evoke/evoke+ CDR-SB difference at week 104 was **+0.01 points (95% CI −0.18 to +0.20)** — our computation from −0.08 (−0.35 to 0.20) and +0.10 (−0.17 to 0.38) — excluding a benefit larger than 0.18 points, i.e. <9% slowing of the ~2.2-point placebo decline. Harms were not null: treatment-emergent adverse events 91.2% vs 84.8% (number needed to harm ≈16) and weight-loss adverse events 36.5% vs 7.4% (NNH ≈3.4). Observational estimates formed a gradient by comparator: HR 0.54 vs insulin, 0.67 vs metformin, 0.80 vs older GLP-1 RAs in one emulation (n=1,710,995), and 0.63 vs other antidiabetic drugs and 0.86 in other cohorts — the closer the comparator, the smaller the "protection."

**Conclusion.** One clean number: **0.01** — the pooled CDR-SB difference. Semaglutide does not slow symptomatic AD. Prevention remains untested by randomisation and must not be sold as established.

**Keywords:** GLP-1 receptor agonists; semaglutide; Alzheimer's disease; evoke; dementia prevention; comparator bias; target trial emulation; maqasid

## Introduction

GLP-1 RAs transformed diabetes and obesity care. Animal work, cardiovascular-trial secondary analyses, and health-record studies then suggested dementia protection. That suggestion was strong enough for Novo Nordisk to run two phase 3 trials, evoke and evoke+, in amyloid-confirmed early AD. Both were discontinued for negative clinical outcome and published in *The Lancet* in 2026 (Cummings et al.). Meanwhile record-based studies in type 2 diabetes continue to report 14–46% lower dementia incidence among GLP-1 users.

These two literatures are often quoted as if they contradict each other. This paper argues they answer different questions, and that ordering the observational estimates by comparator reveals the mechanism of the apparent contradiction. The incumbent claim to beat is not "GLP-1s do nothing anywhere" — it is the stronger, commercially attractive claim "GLP-1s are neuroprotective, full stop."

The Islamic canon relevant to a brain paper is hypothesis-generating, not proof: Al-Ghazali's *Ihya Ulum al-Din* (c. 1096–1106) treats qalb, ruh, nafs and 'aql as distinct terms of the self, and his *Al-Mustasfa* systematised the five necessities (din, nafs, 'aql, nasl, mal), including preservation of intellect (hifz al-'aql); Al-Shatibi's *Al-Muwafaqat* (d. 1388) later systematised maqasid al-shariah. Ibn Sina's *Kitab al-Shifa* (c. 1027) contains his psychology of the soul. We use hifz al-'aql only as the policy value at stake — protecting intellect is a legitimate end; it does not license claiming a drug achieves it without evidence. Indeed maslaha reasoning in Al-Ghazali requires benefit to be definite, not imagined, before it can ground action — a classical analogue of demanding randomised evidence.

## Methods

**Analysis plan (stated before results).** (1) Pool evoke and evoke+ primary CDR-SB estimates by fixed-effect inverse-variance; derive SEs from published 95% CIs. (2) Express the pooled bound as a percentage of placebo decline. (3) Compute absolute risk differences and NNH for published adverse-event percentages. (4) Order published observational HRs by comparator pharmacologic distance and compute E-values (the minimum strength of unmeasured confounding, on the risk-ratio scale, needed to explain away the estimate). (5) Compare against the strongest incumbent: the 2026 seven-trial meta-analysis.

**Sources.** Cummings et al., *Lancet* 2026;407:2167–2179 (DOI 10.1016/S0140-6736(26)00459-9; NCT04777396, NCT04777409). Siqueira et al., *Alzheimers Dement (N Y)* 2026, PMID 42890838 (7 trials, n=4,132). Target-trial emulation in *J Alzheimers Dis* 2025;106(4):1509–1522 (DOI 10.1177/13872877251351329; n=1,710,995). Lin et al., *JAMA Network Open* 2025;8(7):e2521016 (DOI 10.1001/jamanetworkopen.2025.21016; n=60,860 matched). A 2026 Clalit cohort (n=46,962; HR 0.86) as reported in the literature sweep. No unpublished data were used. Research agents (Mimosa/Co-Scientist/Denario/EvoScientist) were not used: per install log they remain blocked on API-key auth, and no key was requested or invented.

**Causal identification.** Symptomatic treatment: randomised, double-blind, placebo-controlled — causal. Prevention in diabetes: observational/emulated — **association only**.

## Results

### 1. The randomised bound is tight and centred on zero
evoke (n=1,855): CDR-SB change 2.3 (SE 0.1) semaglutide vs 2.3 (0.1) placebo; difference −0.08 (95% CI −0.35 to 0.20), p=0.57. evoke+ (n=1,953, including significant small-vessel pathology in 2.8%): 2.2 vs 2.1; difference +0.10 (−0.17 to 0.38), p=0.46. Mean age 72.2 years; mean baseline CDR-SB 3.7. Our pooled estimate: **+0.01 (95% CI −0.18 to +0.20)**, z=0.10. This excludes the ≥0.5-point benefit commonly treated as clinically meaningful in early AD and excludes even a 0.2-point benefit. Against a ~2.2-point two-year placebo decline, the most favourable bound is <9% slowing.

The seven-trial 2026 meta-analysis (n=4,132) agrees: ADAS-Cog SMD −0.05 (95% CI −0.12 to 0.02); CDR-SB mean difference +0.09 (−0.10 to 0.28); adverse events RR 1.07 (1.04–1.10); weight loss RR 5.01 (3.99–6.27).

### 2. Harms are real where benefit is not
Any treatment-emergent adverse event: 91.2% vs 84.8% (ARD 6.4 percentage points; NNH ≈16). Weight-loss adverse events: 36.5% vs 7.4% (ARD 29.1 points; NNH ≈3.4; RR ≈4.9, our computation). In a frail early-AD population, weight loss is not a cosmetic endpoint; it tracks sarcopenia and frailty risk. A null benefit with NNH 3.4 for weight loss is a negative therapeutic index for this indication.

### 3. The comparator gradient
Within a single emulation using one database and one design, semaglutide's association with incident Alzheimer-related dementia depended on what it was compared with: **HR 0.54 (0.49–0.59) vs insulin; 0.67 (0.61–0.74) vs metformin; 0.80 (0.72–0.89) vs older-generation GLP-1 RAs.** Other cohorts: HR 0.63 (0.50–0.81) vs other antidiabetic drugs (Lin et al.); HR 0.86 (0.75–0.99) vs other oral agents in Clalit. Ordered by comparator similarity, log-HRs march toward zero: −0.62, −0.40, −0.22, then randomised symptomatic ≈0. This is exactly the signature expected if much of the signal is (a) comparator harm/confounding by indication (insulin users are sicker), (b) healthy-user and access bias, and (c) any true effect being preventive/metabolic rather than disease-modifying after amyloid symptoms. E-values: HR 0.54 → 3.11; HR 0.63 → 2.55; HR 0.86 → 1.60. The Clalit estimate could be erased by modest unmeasured confounding (frailty, education, income — all plausibly ≥1.6-fold associated with both prescribing and dementia diagnosis).

## Discussion

**Mechanism.** Three links must all hold for symptomatic benefit: drug reaches relevant brain targets at sufficient exposure; GLP-1 signalling modifies amyloid/tau/neuroinflammation in humans; that modification changes clinical trajectory within 104 weeks. evoke breaks the chain somewhere — oral 14 mg exposure, late timing, or mechanism irrelevance in established disease. Biomarker movement without clinical benefit (reported in secondary analyses) would localise the break to link 3: target engagement ≠ disease modification. For prevention, the plausible mechanism is different and indirect: better glycaemia, weight, blood pressure and stroke reduction over years — the same vascular pathway behind the Lancet Commission's modifiable-risk framework — which predicts benefit only with long pre-symptomatic exposure in metabolically at-risk people, and predicts the comparator gradient we observe.

**Comparison vs strongest incumbent.** The incumbent "neuroprotection" claim rests on observational HRs. Our synthesis beats it on its own data: the gradient *within* one study cannot be explained by between-study differences, and randomisation — the design the method brief (Banerjee & Duflo) treats as the default arbiter — returns 0.01. The honest null replication is the headline, as with Urbach 2014 after Haynes & Gawande 2009.

**What would change our mind.** A prevention RCT (cognitively unimpaired, type 2 diabetes/obesity, ≥4 years, incident MCI/dementia primary endpoint) with HR ≤0.85 and CI excluding 1; or a symptomatic trial of a brain-penetrant GLP-1 agent with CDR-SB benefit ≥0.5. Either would falsify the relevant half of our claim. We state this in advance so the claim can die cleanly.

## Limitations

1. Our pooling is of two published summary estimates, not individual-participant data; fixed-effect assumes a common effect (defensible for twin trials, but evoke+ deliberately included small-vessel pathology — only 2.8% had it, so the vascular subgroup test was underpowered).
2. Oral semaglutide 14 mg may under-dose the brain relative to injectable agents; the null strictly binds this drug, dose, route and stage — not every GLP-1 molecule forever.
3. Observational HRs come from different populations and follow-ups (emulation follow-up ≤3 years); the gradient is a synthesis pattern, not a randomised comparison of comparators.
4. Islamic canon: we cite Al-Ghazali (*Al-Mustasfa*, *Ihya*) and Al-Shatibi (*Al-Muwafaqat*) from the verified literature map and secondary verification; full critical editions were not read in Arabic in this run, Ibn Sina's *Shifa* psychology was not read in full, and undigitised manuscripts named in the map's gap list were unavailable. No Islamic quotation is reproduced from memory.
5. No patient-level harm data (sarcopenia, falls) were available; NNH uses reported percentages.

## Policy implications

**Decision-maker 1 — national drug regulators and formulary committees (e.g. DRAP Pakistan, FDA, EMA):** do not approve or reimburse GLP-1 RAs for Alzheimer's treatment or dementia prevention on current evidence; require the prevention RCT above before any brain indication. If that RCT shows HR ≤0.85, reverse this.
**Decision-maker 2 — clinicians and pharmacists counselling patients:** state plainly that semaglutide did not slow early AD in 3,808 randomised patients and caused weight-loss adverse events in about 1 in 3 extra patients (NNH ≈3.4); do not present diabetes-cohort associations as brain protection.
**Decision-maker 3 — research funders:** fund one adequately powered prevention RCT in metabolically at-risk, cognitively unimpaired adults rather than further symptomatic-AD GLP-1 trials or further record-linkage replications of the same gradient.
**Islamic principle:** hifz al-'aql (preservation of intellect) and hifz al-nafs (preservation of life) from Al-Ghazali's five necessities in *Al-Mustasfa*, systematised by Al-Shatibi in *Al-Muwafaqat*; maslaha requires definite benefit before exposing patients to definite harm and cost (hifz al-mal). Protecting intellect is the goal; selling an unproven protector violates the same maqasid it invokes. Qur'an 4:135 and 16:90 ('adl) additionally require that scarce health budgets not be diverted to null indications while proven dementia-risk reduction (hearing, blood pressure, education) remains underfunded.

## Conclusion

GLP-1 drugs may yet prevent dementia through years of metabolic risk reduction — that trial has not been run. What has been run shows, with a pooled difference of **0.01 CDR-SB points**, that oral semaglutide does not treat symptomatic Alzheimer's disease, while weight-loss harm is common. The comparator gradient explains why records looked promising. Prescribe for diabetes and obesity where benefit is proven; do not prescribe for the brain until randomisation says so.

## References

1. Cummings JL, Atri A, Sano M, et al. Efficacy and safety of oral semaglutide 14 mg (flexible dose) in early-stage symptomatic Alzheimer's disease (evoke and evoke+): two phase 3, randomised, placebo-controlled trials. *Lancet*. 2026;407:2167–2179. DOI:10.1016/S0140-6736(26)00459-9. NCT04777396; NCT04777409.
2. Siqueira RGP, et al. GLP-1 receptor agonists in Alzheimer's disease and MCI: a meta-analysis. *Alzheimers Dement (N Y)*. 2026;12(4):e70334. PMID:42890838.
3. Associations of semaglutide with Alzheimer's disease-related dementias in patients with type 2 diabetes: a real-world target trial emulation study. *J Alzheimers Dis*. 2025;106(4):1509–1522. DOI:10.1177/13872877251351329.
4. Lin HT, Tsai YF, Liao PL, Wei JC. Neurodegeneration and stroke after semaglutide and tirzepatide in patients with diabetes and obesity. *JAMA Network Open*. 2025;8(7):e2521016. DOI:10.1001/jamanetworkopen.2025.21016.
5. Livingston G, et al. Dementia prevention, intervention, and care: 2024 report of the Lancet standing Commission. *Lancet*. 2024. DOI:10.1016/S0140-6736(24)01296-0.
6. Al-Ghazali, Abu Hamid. *Al-Mustasfa min 'Ilm al-Usul* (five necessities: din, nafs, 'aql, nasl, mal); *Ihya Ulum al-Din* (c. 1096–1106).
7. Al-Shatibi, Abu Ishaq. *Al-Muwafaqat fi Usul al-Shari'a* (d. 1388; English trans. Nyazee, Garnet, 2012) — systematisation of maqasid al-shariah.
8. Ibn Sina. *Kitab al-Shifa* (c. 1027) — psychology of the soul (cited via literature map; not read in full this run).

## Data availability

All inputs are published summary statistics cited above. Pooled estimate, NNH and E-value computations were performed for this draft from those published numbers and are fully reproducible from the Methods section. No new patient data were collected. AI assistance (Lapis) was used for literature synthesis, computation and drafting; the author is responsible for verification before any use.
