# The Pupil–Teacher Ratio Is Lying: Single-Teacher Schools and Foundational Learning in Pakistan

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent verification.**

Author: Zubair Ali, Pharm-D student, SMBBMU Larkana (ORCID 0009-0001-5921-7509)
Drafting assistant: Lapis
Date: 25 December 2026 · Field: Social Science (daily rotation)

## Abstract

Pakistan reports a national public-school pupil–teacher ratio (PTR) of 32 in
2023–24, a number that looks merely strained. This paper argues the average
conceals the binding constraint: the share of public primary schools run by a
single teacher more than doubled, from 11% in 2018–19 to 24% in 2023–24
(2.18×, +13 percentage points), reaching 45% in Sindh and 41% in Balochistan.
Balochistan exposes the paradox — it has the *lowest* provincial PTR (20,
versus 36 in Punjab) and simultaneously 41% single-teacher schools, so PTR
ranks it best-staffed while its schools are among the thinnest. Set against
ASER Pakistan 2023, Sindh — the province with the most single-teacher schools
— is also the worst learning performer: only 22% of Grade 5 children can do
two-digit division, versus 67% in Punjab, a 45-percentage-point gap (3.05×).
**Claim:** at district level, the single-teacher-school share will predict
Grade 5 foundational learning better than PTR does. **Falsifier:** if, in a
district regression on ASER 2023 outcomes with Pakistan Education Statistics
2023–24 staffing data, PTR carries a larger standardised coefficient than
single-teacher share (or single-teacher share is null once PTR is included),
the claim is wrong and PTR should remain the headline staffing metric.
**Causal identification: association only** — no randomisation or natural
experiment is claimed here; the paper's contribution is a measurement
correction and a pre-stated test, not a causal estimate.

**One clean number: 24%** — nearly one in four Pakistani public primary
schools now has exactly one teacher for every grade in the building.

## Keywords

Pakistan; foundational learning; pupil–teacher ratio; single-teacher schools;
ASER; education measurement; maqasid al-shariah; hifz al-'aql

## Introduction

Pakistan declared an "education emergency" in May 2024, with 26.2 million
children out of school (UNICEF, citing Pakistan Education Statistics
2021–22). The policy debate that followed centred on enrolment: get children
into buildings. But the children already inside buildings are not learning at
grade level. ASER Pakistan 2023 — a household-based assessment covering 151
rural districts — found only 50% of Grade 5 children could read a Grade 2
level story in Urdu/Sindhi (down from 55% in 2021) and only 46% could do
two-digit division (down from 51% in 2021). Enrolment without learning is
schooling without education.

Hanushek's lesson from the method brief applies directly: measure the output
(learning), not the input (spending or headcounts). PTR is an input average,
and averages hide distribution. A district can post a healthy PTR while half
its schools have one adult teaching six grades simultaneously, because large
urban schools with many teachers pull the mean down. This paper tests whether
the *distribution* measure — single-teacher share — is the staffing statistic
that actually tracks learning, using the provincial pattern already visible in
published data and pre-stating the district-level test that would settle it.

The Islamic canon frames why this measurement question matters. Preservation
of intellect (hifz al-'aql) is one of the five objectives of the law
(maqasid al-shariah) as defined by Al-Ghazali in *Al-Mustasfa* and
systematised by Al-Shatibi in *Al-Muwafaqat fi Usul al-Shari'a* (see Islamic
thought literature map, §4.1). A system that enrols a child for five years and
leaves her unable to divide has spent her time without preserving her
intellect. Ibn Khaldun's *Muqaddimah* (1377) treated education as a craft
whose quality depends on the teacher's method and attention to the learner —
a one-teacher, six-grade classroom is the structural opposite of that craft
model. The Qur'an's first revealed command concerns reading and the pen
(Qur'an 96:1–5, cited by reference only). None of these sources is used here
as empirical evidence; they supply the normative test the policy section
applies.

## Methods

**Design.** Secondary-data synthesis plus a pre-stated district-level test.
No new fieldwork, no new survey.

**Sources (all published, accessed 25 December 2026).**
1. Pakistan Education Statistics 2023–24 (Pakistan Institute of Education),
   as reported in secondary analyses: national public PTR 32 (Balochistan 20,
   Punjab 36); single-teacher share of public primary schools 11% (2018–19)
   → 24% (2023–24), Sindh 45%, Balochistan 41%; primary level totals of
   126,649 schools, 401,543 teachers and 20,815,736 enrolled pupils.
2. ASER Pakistan 2023 (Idara-e-Taleem-o-Aagahi): Grade 5 outcomes nationally
   and by province (Urdu/Sindhi story reading; two-digit division).
3. UNICEF Pakistan statements (2024) for the 26.2 million out-of-school
   figure, itself sourced to Pakistan Education Statistics 2021–22.

**Analysis plan (stated before the district test is run).** The provincial
pattern is reported descriptively below. The decisive test, to be run when
district-level staffing tables are extracted, is an OLS regression of district
Grade 5 division proficiency (ASER 2023) on (a) district PTR and (b) district
single-teacher share, with province fixed effects; standardised coefficients
compared. The claim survives only if (b) dominates (a). Any other
specification explored later will be labelled exploratory.

**Arithmetic.** All derived numbers below are computed from the published
figures above and shown so they can be checked: growth multiples,
percentage-point gaps, teachers per school, enrolment per teacher, and
per-child teacher-attention time under a stated 40-minute lesson assumption.

**Research agents.** Mimosa / Co-Scientist / Denario / EvoScientist were not
used: the literature synthesis was done directly, and the agent tools remain
blocked on API-key authentication as recorded in the programme plan. No key
was requested or invented.

## Results

**1. Single-teacher schooling doubled in five years.** The share of public
primary schools with one teacher rose from 11% (2018–19) to 24% (2023–24):
2.18×, +13 percentage points. In Sindh it is 45% and in Balochistan 41% —
in those provinces, a single-teacher school is close to the norm, not the
exception.

**2. PTR ranks provinces backwards.** National public PTR is 32, but the
provincial range runs from 20 in Balochistan to 36 in Punjab. By PTR,
Balochistan is Pakistan's best-staffed province; by single-teacher share
(41%), it is among the thinnest. Both numbers come from the same statistical
system. The average is not wrong arithmetic — it is the wrong summary of a
skewed distribution. The primary level as a whole runs 3.17 teachers per
school (401,543 ÷ 126,649) against 51.8 enrolled pupils per teacher
(20,815,736 ÷ 401,543); a mean of 3.17 with 24% of schools at exactly 1
implies the remaining schools average well above 3, which is precisely how
the thin tail hides.

**3. The thinnest-staffed province learns least.** ASER 2023 Grade 5
two-digit division: Sindh 22%, Balochistan 37%, Punjab 67%, AJK 70%.
Urdu/Sindhi story reading: Sindh 39%, Balochistan 46%, Punjab 65%, AJK 76%.
Sindh, with the highest single-teacher share (45%), sits last on both
measures; the Sindh–Punjab division gap is 45 percentage points (67 − 22),
a 3.05× ratio. Nationally, outcomes are falling, not rising: Urdu story
reading 55% → 50% and division 51% → 46% between ASER 2021 and 2023.

**4. Attention arithmetic.** At 51.8 pupils per primary teacher, a
40-minute lesson divided evenly gives each child about 46 seconds of
individual teacher attention (2,400 ÷ 51.8) — before accounting for the
multigrade reality of a single-teacher school, where that teacher's lesson
must also be split across grades. This is an illustration of the mechanism,
not a measured effect.

**Uncertainty.** Provincial ASER percentages are survey estimates; the
sources consulted do not publish confidence intervals for the provincial
Grade 5 figures, so no interval is invented here. The gaps reported (45 pp)
are far larger than plausible sampling error for a survey of ASER's scale,
but the exact district-level effect size is unknown until the pre-stated
test is run. **Association only** — poverty, language of instruction,
distance and provincial administration all covary with staffing.

## Discussion

**Mechanism.** Foundational literacy and numeracy are built by feedback:
a child reads aloud, is corrected; attempts subtraction, is shown the error.
Feedback requires teacher minutes per child. A single teacher running six
grades cannot supply those minutes to Grade 1 and 2 children at the moment
the Heckman curve says returns are highest — early, when skills compound.
The mechanism predicts exactly the observed pattern: failure concentrated
in the earliest, most feedback-dependent skills (reading a story, division),
worst where single-teacher schooling is most common, and worsening as the
single-teacher share doubles. Each link is testable: classroom observation
of feedback minutes; Grade 1–2 outcomes by school staffing type; cohort
tracking of the 2018–19 → 2023–24 staffing change.

**Comparison against the strongest incumbent.** The incumbent policy lever
is enrolment expansion plus PTR-based hiring targets. Against it, this
paper's lever — a floor of two teachers per primary school, targeted by
single-teacher share — is cheaper to specify and aims at the tail where
learning collapses. The honest counter-argument is that PTR hiring *is*
how single-teacher schools get a second teacher, so the two levers converge
in practice; the disagreement is about the targeting metric and the order
of hiring, not about whether teachers matter. If the district test shows
PTR dominating, the incumbent metric stands and this paper's claim falls —
that is the falsifier doing its job.

**Where the Islamic sources and the evidence point.** The same way.
Hifz al-'aql (Al-Ghazali, *Al-Mustasfa*; Al-Shatibi, *Al-Muwafaqat*) scores a
school system by intellect actually preserved, not seats filled — the
Hanushek output test in classical form. Ibn Khaldun's *Muqaddimah* on
education as a craft requiring the teacher's graduated attention aligns
with the feedback mechanism. No tension between the sources and the data
was found; where the canon is silent — effect sizes, hiring order — the
paper relies on the data alone.

## Limitations

1. **Association only.** Provincial covariation cannot identify causation;
   Sindh differs from Punjab in income, language, urbanisation and
   administration, any of which could carry part or all of the gap.
2. **Secondary reporting.** Staffing figures are taken from published
   analyses of Pakistan Education Statistics 2023–24, not re-extracted from
   the primary tables in this run; a transcription error upstream would
   propagate. The district test requires the primary tables.
3. **No confidence intervals** are published in the consulted sources for
   provincial ASER Grade 5 figures; none are fabricated here.
4. **Islamic canon gaps.** Al-Ghazali's *Al-Mustasfa* and Al-Shatibi's
   *Al-Muwafaqat* were consulted via the programme's verified literature
   map, not read in full in the original Arabic in this run; Ibn Khaldun's
   *Muqaddimah* was likewise used at map level. Classical Arabic manuscripts
   on education held undigitised in libraries (e.g. Süleymaniye, Dar
   al-Kutub) were not available and are named here as unread, per programme
   rule. No Islamic quotation is reproduced; references are by work and
   principle only.
5. Private-school staffing, where much enrolment sits, is outside these
   public-sector figures.

## Policy implications

**Decision-maker:** the provincial education departments of Sindh and
Balochistan, and the federal Ministry of Federal Education and Professional
Training as funder of record for the education emergency.

**Exact change:** replace PTR as the headline primary-staffing target with
a two-teacher floor: (i) publish district single-teacher share alongside
PTR in every Pakistan Education Statistics release; (ii) direct the next
primary hiring tranche first to districts above 40% single-teacher share
until no public primary school has fewer than two teachers; (iii) report
ASER Grade 5 division and reading by district staffing type so the policy
can be judged on output. **Reversal condition:** if the pre-stated district
regression shows PTR dominating single-teacher share, revert to PTR
targeting and treat this paper's claim as falsified.

**Islamic principle:** hifz al-'aql, preservation of intellect, one of the
five maqasid (Al-Ghazali, *Al-Mustasfa*; systematised by Al-Shatibi,
*Al-Muwafaqat fi Usul al-Shari'a*), with 'adl (justice; Qur'an 4:135 and
16:90, cited by reference) governing distribution — the burden of thin
staffing currently falls on the poorest provinces, which is the pattern
'adl instructs policy to correct first. Shura (Qur'an 42:38, by reference)
requires the targeting list be published and contestable by the districts
named, not decreed silently.

## Conclusion

Pakistan does not only have an enrolment emergency; it has a distribution
emergency inside its classrooms. One in four public primary schools — 45%
in Sindh — is one adult teaching every grade, while the headline PTR of 32
reports a system merely under strain and ranks Balochistan best-staffed.
The province with the most single-teacher schools produces the weakest
foundational learning, by 45 percentage points on division. Whether
single-teacher share truly out-predicts PTR is a stated, falsifiable test
on district data. Until it is run, the honest headline is the distribution,
not the average: **24%**.

## References

- ASER Pakistan (2023). *Annual Status of Education Report – National*.
  Idara-e-Taleem-o-Aagahi. https://aserpakistan.org/document/2024/aser_national_2023.pdf
- Pakistan Institute of Education (2024). *Pakistan Education Statistics
  2021–22*; and Pakistan Education Statistics 2023–24 (staffing and
  enrolment figures as reported in secondary analyses of the 2023–24
  release, accessed 25 December 2026).
- UNICEF Pakistan (2024). Press releases of 11 September 2024 and
  11 November 2024 (26.2 million out-of-school children, sourced to
  Pakistan Education Statistics 2021–22). https://www.unicef.org/pakistan/press-releases/education-hold-230000-children-pakistans-flood-affected-sindh
- Hanushek, E. A. & Woessmann, L. (2015). *The Knowledge Capital of
  Nations*. MIT Press. (Output-over-input measurement standard, per
  programme method brief.)
- Heckman, J. J. (2008). Schools, Skills, and Synapses. *Economic
  Inquiry*, 46(3), 289–324. (Early-investment returns, per method brief.)
- Al-Ghazali. *Al-Mustasfa* (five necessities of the law; via programme
  Islamic thought literature map, §4.1 — not read in full this run).
- Al-Shatibi (d. 1388). *Al-Muwafaqat fi Usul al-Shari'a* (maqasid
  systematisation; English trans. Nyazee, Garnet, 2012; via literature map).
- Ibn Khaldun (1377). *Muqaddimah* (education as craft; via literature map).
- Qur'an 96:1–5; 4:135; 16:90; 42:38 (cited by surah:ayah reference only;
  no translation reproduced).

## Data availability

All inputs are published sources listed above; every derived number is
computed in the text from those inputs. The pre-stated district-level test
requires district tables from Pakistan Education Statistics 2023–24 and
ASER 2023 district files, both public releases; the regression
specification is stated in Methods so any reader can run it. No new data
were collected. AI assistance (Lapis) in drafting is disclosed in the
header; the author is responsible for verification before any use.
