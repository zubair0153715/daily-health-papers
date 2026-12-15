# The Default Is the Intervention: Why Opt-In Appointment Reminders Dilute Their Own Effect in Pakistani Clinics, and the Trial That Would Prove It

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent verification.**

Author: Zubair Ali, Pharm-D student, SMBBMU Larkana. Drafting assistant: Lapis (AI).
Date: 15 December 2026. Field: Social Science (health policy / behavioural economics).

## Abstract

Appointment reminders work, but the way patients are enrolled into them may
waste most of the effect. A meta-analysis of 21 randomised studies found text
notifications cut no-shows by 25% relative (risk ratio 0.75; 15% vs 21%) [1],
and a Cochrane review found attendance rose with text reminders (RR 1.14,
95% CI 1.03–1.26) [2]. Yet in a large safety-net system where patients had to
opt in by replying to an invitation, only 18,138 of 47,390 invited patients
(38.3%) ended up enrolled [3]. This paper's own computation shows what that
dilution costs: at a 25% baseline no-show rate, a reminder with RR 0.75
delivers a 6.25-percentage-point reduction if everyone receives it, but only
2.39 points under 38.3% opt-in uptake — and the trial needed to detect the
diluted effect needs 4,975 patients per arm instead of 686. **Falsifiable
claim:** in Pakistani public outpatient clinics, default enrolment (reminder
sent unless the patient opts out) will cut no-shows at least twice as much, in
percentage points, as opt-in enrolment of the identical reminder.
**Falsifier:** a randomised trial in which the default arm's intention-to-treat
reduction is less than twice the opt-in arm's, or in which default enrolment
raises complaints/opt-outs enough to offset attendance gains. **Association
only** for the transport of foreign effect sizes to Pakistan; causality for
Pakistan requires the trial specified here. One clean number: **38.3%** — the
share of invited patients an opt-in system actually reaches.

## Keywords

appointment reminders; no-show; default enrolment; nudge; Pakistan; health
policy; randomised trial design; maqasid al-shariah

## Introduction

A missed appointment is a slot that cannot be given to another patient. In
Karachi, Aga Khan University Hospital's paediatric consultancy clinic recorded
about 70,000 appointments in 2016, of which 21,150 (30.21%) were no-shows —
despite an existing SMS and phone-call reminder system [4]. That figure is a
warning against two opposite errors: assuming reminders solve the problem, and
assuming they do nothing. The randomised evidence says reminders help on
average [1,2]; the Karachi figure says a high no-show rate can persist where
reminders already exist, because the remaining causes (travel cost, distance,
work, forgetting despite a message) are not all informational.

This paper asks a narrower, testable question that the existing literature
leaves open for Pakistan: not *whether* to remind, but *how enrolment is
structured*. Behavioural economics predicts defaults matter — Thaler and
Sunstein's central finding is that opt-out enrolment reaches far more people
than opt-in [5] — but reminder systems are usually evaluated as if everyone
assigned actually receives the message. Where enrolment itself requires a
reply, the intention-to-treat effect is the per-recipient effect multiplied by
uptake, and uptake is where the loss occurs.

The Islamic policy lens points the same way. Preservation of life (hifz
al-nafs) is one of the five objectives of the law in Al-Ghazali's *Al-Mustasfa*,
systematised by Al-Shatibi in *Al-Muwafaqat fi Usul al-Shari'a* [6,7]; a wasted
clinic slot is a harm (darar) to the patient who could have used it. Justice
('adl, Qur'an 4:135 and 16:90) asks who an opt-in system excludes: plausibly
the poorest, least literate, and those sharing a phone — exactly the patients
public clinics exist for. Consultation (shura, Qur'an 42:38) requires that the
design be tested with patients, not imposed silently; a default with a clear,
free opt-out respects that better than either silent enrolment or an opt-in
gate that quietly filters out the vulnerable.

## Methods

**Design of this paper.** A transportability and trial-design computation, not
a new field study. Three published inputs are combined, each traced to its
source: (i) the per-recipient effect of text reminders from randomised
evidence [1,2]; (ii) a Pakistani baseline no-show rate [4]; (iii) observed
opt-in uptake from a large safety-net implementation [3]. No new patient data
were collected; no number below is invented — scenario inputs are labelled as
scenarios.

**Causal identification.** The reminder effect in [1,2] is identified by
randomisation in the underlying trials. Its transport to Pakistani public
clinics is **association only** until tested locally. The proposed local test
is a three-arm individually randomised trial (usual care / opt-in reminder /
default reminder with free opt-out), primary outcome no-show (did not attend
and did not cancel in advance), analysed intention-to-treat. A cluster variant
(randomising clinic-days) is costed in the sensitivity analysis.

**Analysis plan, stated before results.** Primary computation: intention-to-treat
absolute risk reduction = baseline × (1 − RR) × uptake, for baselines 20%,
25% and 30.21%, RR 0.75 (point estimate [1]) with 0.85 and 0.90 as
conservative sensitivities (the Cochrane attendance CI, 1.03–1.26 [2], warns
the true effect may be much smaller). Uptake: 38.3% observed opt-in [3];
70% and 90% as labelled default-enrolment scenarios, not data. Sample sizes:
two-sided α = 0.05, power 80%, normal approximation for two proportions,
computed in Python (statistics.NormalDist); code logic is reproduced in Data
availability. Number needed to treat = 1 / absolute risk reduction.

**Islamic canon sweep.** Relevant named works from the programme's literature
map: Al-Ghazali, *Al-Mustasfa* (five necessities); Al-Shatibi, *Al-Muwafaqat*
(maqasid, maslaha); Al-Mawardi, *Al-Ahkam al-Sultaniyya* (public administration
as a trust); Ibn Khaldun, *Muqaddimah* (institutions and social cohesion);
M. Umer Chapra, *Islam and the Economic Challenge* (1992) (welfare and public
interest). Qur'anic references are cited by surah:ayah only (4:135, 16:90,
42:38), with no paraphrased quotation. Works not available in digitised form
in this run are named in Limitations.

## Results

**1. The per-recipient effect is real but modest.** Robotham et al. pooled 21
randomised studies (8,345 notified, 7,731 not): attendance 67% vs 54%
(RR 1.23), no-shows 15% vs 21% (RR 0.75) [1]. Cochrane's 7 trials (5,841
participants) found attendance RR 1.14 (95% CI 1.03–1.26), 78.6% vs 67.8%
[2]. Multiple notifications beat single ones [1]. Against this, a 2023
cluster-randomised VA trial found behavioural nudge wording added to reminder
letters did nothing (primary care OR 1.14, 95% CI 0.96–1.36; mental health
OR 1.20, 95% CI 0.90–1.60) [8] — message *content* nudges are not a reliable
lever; the reminder itself, and who receives it, are the levers with evidence.

**2. Opt-in uptake dilutes the effect by roughly three-fifths.** In the Denver
Health safety-net implementation, 47,390 patients were invited by SMS, 20,724
(43.7%) responded, and 18,138 opted in — 38.3% of those invited [3]. Applying
the dilution formula at a 25% baseline and RR 0.75:

| Enrolment | Uptake | ITT no-show reduction | Resulting no-show rate | Patients/arm to detect (80% power) |
|---|---|---|---|---|
| Everyone reached | 100% | 6.25 pp | 18.75% | 686 |
| Default (scenario) | 90% | 5.62 pp | 19.38% | 856 |
| Default (scenario) | 70% | 4.38 pp | 20.62% | 1,443 |
| Opt-in (observed [3]) | 38.3% | 2.39 pp | 22.61% | 4,975 |

The opt-in design needs about 5.8 times the sample of the 90%-default design
to detect its own smaller effect — or, read the other way, a clinic that
switches from opt-in to default enrolment more than doubles recovered slots
from the same reminder text, if uptake behaves as the scenarios assume.

**3. Sensitivity: baseline and effect size.** Patients per arm (individual
randomisation, everyone reached):

| Baseline no-show | RR 0.75 | RR 0.85 | RR 0.90 |
|---|---|---|---|
| 20% | 906 (ARR 5.00 pp, NNT 20) | 2,629 | 6,039 |
| 25% | 686 (ARR 6.25 pp, NNT 16) | 1,984 | 4,548 |
| 30.21% [4] | 534 (ARR 7.55 pp, NNT 13) | 1,539 | 3,519 |

If randomisation is by clinic-day with 100 appointments per cluster, the
design effect 1 + 99×ICC multiplies these by 1.99 (ICC 0.01), 2.98 (0.02) or
5.95 (0.05) — clustering, not the reminder, becomes the binding constraint,
which argues for individual randomisation where the booking system allows it.

**4. What the Karachi baseline does and does not license.** The 30.21% AKUH
figure [4] was recorded *with* reminders already running, in a private
tertiary paediatric clinic. It therefore cannot be used as a no-reminder
baseline, and multiplying it by RR 0.75 (which would imply ~5,288 recovered
slots per 70,000 appointments) would double-count. It is used here only as an
upper-bound planning baseline for sample size, and as evidence that reminder
presence alone does not guarantee low no-shows.

## Discussion

**Mechanism.** Three links, each testable: (a) enrolment architecture →
uptake (Denver: 38.3% opt-in [3]; default uptake in Pakistan is the key
unknown the trial measures first); (b) receipt → remembering / rescheduling in
advance (the randomised effect [1,2]; multiple messages help [1]); (c)
recovered slot → another patient seen (requires the clinic to backfill from a
waitlist — without backfilling, attendance gains do not become access gains).
Link (c) is where many reminder programmes silently fail, and the trial must
measure backfilled slots, not only attendance.

**Comparison against the strongest incumbent.** The incumbent is not "no
reminder" but the current mix: opt-in SMS, staff phone calls, or nothing.
Cochrane found text and phone reminders similar in effect (attendance 78.6%
vs 80.3%) with text cheaper per attended appointment in the two studies that
costed it [2]. Staff calls cannot scale to every public-clinic appointment;
default SMS can. The honest competitor to beat is therefore opt-in SMS, and
the claim is specifically that default beats opt-in on intention-to-treat
reduction — not that reminders beat nothing, which is already established
elsewhere [1,2].

**Equity.** Opt-in enrolment selects for literacy, phone ownership, and
confidence in replying — a regressive filter. Under 'adl (Qur'an 4:135;
16:90), a design whose benefits flow mainly to the already-advantaged is the
wrong design even if its average effect is positive. Default enrolment with a
free, one-word opt-out, messages in Urdu and the regional language, and a
voice-call fallback for patients who cannot read SMS, is the equity-correct
version. Privacy is the counterweight: a reminder on a shared phone can
disclose a clinic visit. The message must therefore name the facility and
time only, never the diagnosis or clinic type where that is sensitive, and
opt-out must be honoured immediately. Shura (Qur'an 42:38) is operationalised
as pre-trial consultation with patient representatives on message wording —
the VA trial's null result for expert-written nudges [8] is a further reason
to let patients, not officials, judge the wording.

**Where Islamic and modern evidence agree and differ.** They agree on the
direction: maslaha (public interest, Al-Shatibi [7]) and the RCT literature
both favour the design that recovers more slots for the worse-off. They
differ in what counts as success: the trial counts attendance; maqasid also
counts dignity and privacy (hifz al-nafs broadly, and protection from harm),
so a default system that raised attendance but exposed patients' visits on
shared phones would pass the trial and fail the maqasid test. Both criteria
are therefore pre-specified outcomes here.

## Limitations

1. **Transportability.** RR 0.75 comes mostly from European and Asian trials
   in Robotham et al. [1]; Pakistani public clinics differ in travel burden,
   phone sharing, and booking systems. The effect could be far smaller —
   hence the RR 0.85/0.90 sensitivities, under which required samples roughly
   triple to septuple.
2. **Default uptake is a scenario, not a measurement.** 70%/90% are labelled
   assumptions. If Pakistani default uptake (correct numbers on file, messages
   delivered and read) is only ~40%, the default advantage vanishes. Measuring
   delivered-and-read rates is the trial's first job.
3. **The Karachi baseline is not a public-sector baseline** [4]: private,
   tertiary, paediatric, already reminded. A Sindh public-clinic baseline must
   be measured before the trial is powered definitively.
4. **Null results exist.** Nudge wording added to reminders failed in a large
   VA cluster trial [8]; reminder effects are not automatic and implementation
   quality decides, as with the surgical-checklist literature's null
   replication.
5. **Canon gaps.** In this run the Islamic sources were used via the
   programme's verified literature map and standard references; the full
   Arabic texts of Al-Ghazali's *Al-Mustasfa* and Al-Mawardi's *Al-Ahkam
   al-Sultaniyya* were not read in digitised form, the Rosenthal *Muqaddimah*
   translation was not accessible, and undigitised classical manuscripts
   (e.g. in the Süleymaniye and Dar al-Kutub collections) were not consulted.
   No Qur'anic text is quoted; references are by surah:ayah for verification.
6. **No cost data.** No Pakistani SMS unit price is asserted; the break-even
   condition is stated as a formula in Policy implications instead.

## Policy implications

**Decision-maker:** the Secretary, Sindh Health Department (and, by extension,
provincial health departments and district health officers running public
outpatient clinics with appointment booking).

**Exact change:** replace opt-in reminder enrolment with default enrolment in
public outpatient clinics that take appointments: every booked patient with a
mobile number on file receives two SMS reminders (e.g. 3 days and 1 day
before, per the multiple-notification finding [1]) in Urdu/regional language,
stating facility, date, time and a free opt-out word; no diagnosis in the
message; voice-call fallback for patients recorded as unable to read SMS;
waitlist backfilling of cancelled slots. **But first run the trial**: a
three-arm randomised trial (usual care / opt-in / default), individually
randomised, ~700–1,000 patients per arm at a 25% baseline if the full effect
holds, up to ~5,000 per arm to detect the diluted opt-in effect — a single
large hospital's outpatient volume can supply this. Pre-specify attendance,
backfilled slots, opt-outs, complaints, and effects by sex, literacy proxy
and distance.

**Reversal rule:** if the default arm's intention-to-treat reduction is less
than twice the opt-in arm's, or opt-out/complaint rates exceed pre-set
thresholds, revert to opt-in and publish the null.

**Break-even:** the system pays for itself if (cost per message × messages
sent) < (value of a recovered slot × slots recovered). With NNT 16 at a 25%
baseline and RR 0.75, two messages per patient means 32 messages per
recovered slot; the department can insert its own SMS price and slot value —
this paper asserts neither.

**Islamic principle:** hifz al-nafs and maslaha (Al-Ghazali, *Al-Mustasfa*;
Al-Shatibi, *Al-Muwafaqat* [6,7]) — recovered slots are care delivered to
patients who would otherwise wait; 'adl (Qur'an 4:135, 16:90) — default
enrolment stops the benefit filtering to the literate and phone-owning;
shura (Qur'an 42:38) — patient consultation on wording and a free opt-out
keep the default a service, not an imposition.

## Conclusion

Reminders work; enrolment decides how much of that work survives. At observed
opt-in uptake of 38.3%, three-fifths of a proven effect is discarded before a
single message is read. Default enrolment with a free opt-out is the
falsifiable, equity-correct alternative, and a trial of a few thousand
patients in one large Pakistani hospital can settle it. The clean number to
remember is 38.3%: design for the other 61.7%.

## References

1. Robotham D, Satkunanathan S, Reynolds J, Stahl D, Wykes T. Using digital
   notifications to improve attendance in clinic: systematic review and
   meta-analysis. *BMJ Open*. 2016;6(10):e012116.
   https://bmjopen.bmj.com/content/6/10/e012116
2. Gurol-Urganci I, de Jongh T, Vodopivec-Jamsek V, Atun R, Car J. Mobile
   phone messaging reminders for attendance at healthcare appointments.
   *Cochrane Database of Systematic Reviews*. 2013;(12):CD007458.
   DOI: 10.1002/14651858.CD007458.pub3. PMID: 24310741.
3. Appointment reminders by text message in a safety net health care system: a
   pragmatic investigation. *eGEMs*. 2017. DOI: 10.5334/egems.215.
   (Denver Health: 47,390 invited; 20,724 responded; 18,138 opted in.)
4. Saeed S, Somani N, Sharif F, Kazi AM. Evaluating the effectiveness of text
   messaging and phone call reminders to minimize no show at pediatric
   outpatient clinics in Pakistan: protocol for a mixed-methods study.
   *JMIR Research Protocols*. 2018;7(4):e91. DOI: 10.2196/resprot.9294.
   PMID: 29636321. PMCID: PMC5915671.
5. Thaler RH, Sunstein CR. *Nudge: Improving Decisions about Health, Wealth,
   and Happiness*. Yale University Press; 2008. (Default/opt-out enrolment;
   cited via the programme method brief.)
6. Al-Ghazali. *Al-Mustasfa* (11th c.) — five necessities of the law (din,
   nafs, 'aql, nasl, mal). Via programme literature map; full Arabic text not
   read in this run (see Limitations).
7. Al-Shatibi (d. 1388). *Al-Muwafaqat fi Usul al-Shari'a* — systematisation
   of maqasid al-shariah and maslaha. English trans. Nyazee, Garnet, 2012.
8. Teo AR, et al. Using nudges to reduce missed appointments in primary care
   and mental health: a pragmatic trial. *Journal of General Internal
   Medicine*. 2023;38(Suppl 3):894–904. DOI: 10.1007/s11606-023-08131-5.
   PMID: 37340264.
9. Qur'an 4:135; 16:90 ('adl); 42:38 (shura). Cited by reference only; no
   quotation reproduced.
10. Chapra MU. *Islam and the Economic Challenge*. 1992. (Maslaha and welfare;
    via programme literature map.)

## Data availability

All inputs are published sources cited above. Computations were performed in
Python 3: uptake = 18138/47390 = 0.3827; intention-to-treat ARR = baseline ×
(1 − RR) × uptake; per-arm sample size by the standard two-proportion normal
approximation, n = [z₀.₉₇₅√(2p̄(1−p̄)) + z₀.₈₀√(p₁(1−p₁)+p₂(1−p₂))]² / (p₁−p₂)²,
rounded up; design effect = 1 + (m−1)×ICC. No patient-level data were used.
The latest daily research digest available to this run was 2026-11-14
(~/workspace/research-team/digests/2026-11-14.md); it contained no
appointment-reminder items, so the sweep relied on targeted PubMed/journal
checks on 15 December 2026. Research agents (Mimosa/Co-Scientist/Denario/
EvoScientist) were not used: per programme records they remain blocked on API
auth in this environment, and no key was requested or invented.
