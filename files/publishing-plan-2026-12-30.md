# Gradual Publishing Plan — All 357 Papers

Prepared 2026-12-30. Author: Zubair Ali, Pharm-D student, SMBBMU Larkana.
AI tools use is disclosed in every submission. Nothing is rewritten to hide AI.
Nothing was submitted in preparing this plan. The submit click is always Zubair's;
Muse prepares drafts to the final Summary/review page only.

Source inventory: https://zubair0153715.github.io/daily-health-papers/ (357 papers)
Queue file: `hidden_files/publishing-queue-2026-12-30.json` (+ `.csv` twin)

## 1. Triage — honest counts (sum = 357)

| Tier | Count | Meaning |
|---|---:|---|
| A | 54 | Submit-ready **after revision + quality gate** — complete manuscript, distinct/strong result, references present |
| B | 265 | Needs major revision/computation, or merging into a multi-target series paper |
| C | 38 | Not publishable standalone — superseded, duplicate, weekly compilation, thin/incomplete, or pipeline-failure-only result. Archive on own website / merge only |
| **Total** | **357** | |

By field: Health 299 (A 15 / B 257 / C 27), Brain 14 (A 13 / B 1),
Space 13 (A 9 / B 4), Natural Science 10 (A 9 / B 1),
Social Science 10 (A 8 / B 2), Drug Discovery 11 (C 11 — weekly compilations).

Method (first-pass, automated): manuscript completeness (words/sections),
reference count and DOI/PMID presence, falsifier present, draft status,
duplicate/superseded/weekly-compilation detection, explicit
pipeline-failure-only results. Tier is a queue order, **not** an acceptance
prediction. Every paper still passes the human quality gate below.

Why so few Health papers are A: most are single-target AutoDock Vina
benchmarks on the same template with a negative/noise result ("no lead beats
the reference beyond ±1–2 kcal/mol"). That is real, honest work, but 257
near-identical standalone preprints would read as salami/template spam to
moderators — ChemRxiv already rejected 7 submissions on 2026-12-01.
The legitimate route for B-tier Health papers is expansion (redocking RMSD,
potency–rank statistics, more ligands/controls) **or merging ~10 targets
into one series/methods paper** ("Docking Cannot Settle It" style), which is
a genuinely publishable unit. C-tier papers stay on Zubair's own website,
where they already are, and feed those series papers.

## 2. Quality gate — every paper, before any submission

No paper is submitted until every box is checked and recorded in the queue:

1. **Originality/plagiarism self-check** — text is original synthesis;
   quoted material attributed; similarity self-check against sources and
   against Zubair's own other papers (template overlap cut or merged).
2. **Reference verification** — every reference opened and confirmed real:
   authors, year, title, journal, DOI/PMID resolve. No invented or
   unverified citation survives. Retractions checked.
3. **Numbers trace** — every number traces to a computation output file or a
   named published source. Docking scores re-checked against the raw JSON.
   Centre selection via `dock._ligand_center` confirmed (no hand-rolled centre).
4. **AI-tools disclosure** (verbatim, adapted only for venue field limits):

   > AI tools were used in preparing this manuscript, including literature
   > search assistance, computational pipeline execution, and drafting
   > support. All results were checked by the author, who takes full
   > responsibility for the content. No AI system is listed as an author.

5. **Author contribution** — Zubair Ali: conception, supervision of the
   computational work, verification, final approval. Affiliation:
   Faculty of Pharmacy, SMBBMU Larkana, Pakistan. ORCID 0009-0001-5921-7509
   (profile year to be corrected before first submission).
6. **Honest limitations** — docking is triage, not proof; Vina ±1–2 kcal/mol
   noise stated; no lab assay, no cure/efficacy claim; negative results
   reported as negative. Virtual-patient/simulation work labelled simulation.
7. **Venue fit, free only, no fees, no card ever:**
   - Health / Drug Discovery → **ChemRxiv** (free).
   - Brain / clinical → **medRxiv** (free; screening is strict — methods and
     ethics statements must be complete) or **OSF Preprints**.
   - Space → **OSF Preprints**; **arXiv only with an endorser** (none yet).
   - Natural Science → **EarthArXiv / OSF Preprints**.
   - Social Science → **SocArXiv / OSF Preprints**.
   - **Zenodo** as the archive/DOI fallback for series papers and datasets.
   - Journals only where genuinely free (no APC) and scope fits; never pay.
8. **Professor review** — A-tier batch shown to Prof. Dr. Nadeem Baloch
   (ORIC) before submission where possible; his name added only with his
   explicit agreement, never assumed.

## 3. Gradual schedule — slow, all of them, however long it takes

- **Weeks 1–2:** quality-gate Batch 1 (below), fix ORCID profile, professor
  review. No submissions until the gate passes.
- **Then: maximum 2 submissions per week in total** (not per venue, not per
  day), alternating venues/fields. This is the anti-spam pace: ChemRxiv
  rejected 7 on 2026-12-01, and bulk template submissions risk account
  restriction. Muse prepares each draft to the Summary page; Zubair clicks
  submit.
- **Stop rule:** 2 rejections in a row → pause submissions, read the
  moderator feedback, revise the template/gate, then resume. Never resubmit
  a rejected v1 unchanged; v2 only with real changes.
- **A-tier (54):** at 2/week ≈ 27 weeks (~7 months), Batch 1 first.
- **B-tier (265):** revision/merging pipeline in parallel — Health B papers
  grouped ~10 targets per series paper (≈ 20–26 series papers) plus
  rotation-paper revisions; these enter the same 2/week queue as they pass
  the gate. Realistic total horizon: **12–18 months** for everything that
  can legitimately be published. That is fine — Zubair's instruction was
  slow, all of them, however long it takes.
- **C-tier (38):** no standalone submission. They remain published on
  Zubair's own website and are cited/merged into series papers. Superseded
  v1 papers are never submitted (v2 only).

## 4. Batch 1 — first six (diverse, strongest, gate first)

1. **Social** — Cash Keeps Families Afloat; Does a Bundle Set Them Free?
   (BISP marginal-rupee test, 2026-12-30) → SocArXiv/OSF
2. **Brain** — A Drop of Blood Instead of a Scan: GFAP + UCH-L1 CT-Triage
   (2026-11-28) → medRxiv/OSF
3. **Natural** — The Anomaly Is Ending: Karakoram Glaciers (2026-12-09)
   → EarthArXiv/OSF
4. **Health** — Dapagliflozin Re-Docks at −11.00 kcal/mol on Its Own Cryo-EM
   Structure (SGLT2, 2026-11-16) → ChemRxiv
5. **Brain** — One Birthday, Two Answers: Herpes Zoster Vaccination and
   Dementia audit (2026-12-27) → medRxiv/OSF
6. **Natural** — Three Baselines, One Paddy: Pakistan Rice-Methane
   (2026-12-29) → EarthArXiv/OSF

Next in queue after Batch 1: remaining A-tier in queue order
(`publishing-queue-2026-12-30.csv`), then B-tier series papers.

## 5. Blockers / open items

- Professor review (Prof. Dr. Nadeem Baloch) — Zubair to show Batch 1.
- ORCID profile still shows 2024 — correct before first submission.
- arXiv needs an endorser — Space papers go to OSF until one exists.
- medRxiv screening may reject synthesis-only papers — OSF fallback ready.
- ChemRxiv account health after 2026-12-01 rejections — slow pace + gate
  is the mitigation; never bulk-submit.
- No fees, no card, ever. Any venue asking payment is skipped.
