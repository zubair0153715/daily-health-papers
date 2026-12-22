# Fosfomycin Scores Worst at MurA, and the Pipeline's Leads Came From a Human Gut Enzyme: A Centre-Audited Vina Benchmark on the *E. coli* Surrogate (1UAE)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 21 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

MurA (UDP-N-acetylglucosamine 1-carboxyvinyltransferase) catalyses the first committed step of peptidoglycan synthesis and is the target of fosfomycin, an approved antibiotic that kills by forming a covalent bond to the catalytic cysteine. For *Staphylococcus aureus* — where a 2026 meta-analysis of 68 Pakistani studies estimated pooled MRSA prevalence at 50% (95% CI 45–54%, I²=98.9%) — no experimental MurA crystal structure exists. We asked whether a standard automated docking pipeline can benchmark MurA ligands against fosfomycin. It failed identity audit twice: UniProt resolution was correct (*S. aureus* MurA1, Q6G7L0), but the ChEMBL target it retrieved ligands from, CHEMBL2074, is human maltase-glucoamylase, a gut digestive enzyme; those leads were discarded. With no *S. aureus* structure, docking was honestly skipped by the pipeline and replaced here with a labelled surrogate benchmark on *E. coli* MurA (PDB 1UAE, 1.80 Å, centre on the fosfomycin-product ligand). Fosfomycin scored worst of the set (−4.58 kcal/mol), behind albocycline (−5.96; experimentally inactive against *E. coli* MurA), the negative control amoxicillin (−8.03) and the natural substrate UDP-GlcNAc (−9.59). Rigid non-covalent docking cannot price a covalent warhead, a wrong-species pocket, or a wrong-target ligand list. The next step is an *S. aureus* MurA enzyme assay, not a larger screen. The claim would be refuted if a single-format MurA assay showed amoxicillin inhibiting either species' MurA below 100 µmol/L, or albocycline inhibiting *E. coli* MurA below 100 µmol/L, or fosfomycin failing to inactivate *S. aureus* MurA in a time-dependent assay.

**Keywords:** MurA; fosfomycin; *Staphylococcus aureus*; MRSA; peptidoglycan; albocycline; covalent inhibition; molecular docking; AutoDock Vina; antimicrobial resistance

## 1. Introduction

Antimicrobial resistance is the defining pharmaceutical problem of Pakistan's hospitals. A systematic review and meta-analysis of 68 studies from Pakistani clinical settings (2015–2025; 23,023 *S. aureus* isolates) estimated pooled methicillin-resistant *S. aureus* (MRSA) prevalence at 50% (95% CI 45–54%), with extreme heterogeneity (I²=98.9%; individual estimates 13–94%) that the authors themselves flag as requiring cautious interpretation [1]. Even the bottom of that range describes a setting where first-line beta-lactams fail often, and where every additional mechanism of action matters.

MurA is such a mechanism. It catalyses the first committed step of peptidoglycan biosynthesis, transferring enolpyruvate from phosphoenolpyruvate to UDP-N-acetylglucosamine (UDP-GlcNAc), and it has no human counterpart. Fosfomycin, a phosphoenolpyruvate analogue in clinical use for decades (mainly for urinary tract infection, increasingly revisited for resistant organisms), inhibits MurA by covalent alkylation of the catalytic cysteine — Cys115 in *E. coli* numbering — forming an irreversible thioether. That chemistry is also fosfomycin's weakness: resistance arises through target mutation, loss of the GlpT/UhpT uptake transporters, and enzymatic inactivation by FosA/FosB/FosX family enzymes, FosB being the *S. aureus* variant. A non-covalent, MurA-directed agent that enters by another route would be valuable, and the natural product albocycline has been examined in exactly that hope: Liang and colleagues found it weakly inhibits *S. aureus* MurA (IC50 480 µmol/L) while not inhibiting *E. coli* MurA or the *S. aureus* homologue MurZ [2] — a species-selectivity warning that any surrogate-structure work must carry. No experimental crystal structure of *S. aureus* MurA has been published; the structural record is *E. coli* MurA, including 1UAE, the UDP-GlcNAc complex with the fosfomycin hydrolysis product bound at the catalytic site (1.80 Å) [3].

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark MurA ligands against fosfomycin well enough to prioritise compounds for enzyme testing. **Causal identification: association only.** Docking scores are computational associations with a crystal structure; they cannot establish binding, inhibition, antibacterial activity, or clinical benefit.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted PubMed, RCSB PDB, ChEMBL and PubChem checks performed on 21 December 2026 plus the computation below. Every reference was verified against its PubMed or publisher record on that date; no citation, PMID or DOI is invented.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 21 December 2026 with target "UDP-N-acetylglucosamine 1-carboxyvinyltransferase MurA (*Staphylococcus aureus*)" and query compound fosfomycin (PubChem CID 446987). UniProt resolution was correct: Q6G7L0, *S. aureus* (strain MSSA476) MurA1, verified against its UniProt record. The ChEMBL step failed: the pipeline retrieved 55 bioactivities for target CHEMBL2074, which live verification the same day shows is **human maltase-glucoamylase** (component O43451) — an intestinal digestive enzyme with no relation to MurA. The 26 ranked "leads" are therefore maltase-glucoamylase ligands ranked by similarity to fosfomycin, and they were discarded in full. This is a recurring failure mode of name-based target resolution in this series, and it is reported here rather than silently repaired. The pipeline then searched for a structure, found no *S. aureus* MurA PDB entry, and skipped docking — the honest outcome, retained as such.

### 2.3 Surrogate benchmark re-dock

To test what docking would have said, a small labelled surrogate benchmark was run on *E. coli* MurA, PDB 1UAE (1.80 Å; DBREF P0A749, residues 1–419), which contains UDP-GlcNAc (UD1) and the fosfomycin hydrolysis product (FFQ) [3]. Because the question concerns the fosfomycin site, the grid centre (38.41, 24.66, 43.44) was set manually to the FFQ centroid recomputed from the HETATM records, not to the larger UD1 ligand that an automatic largest-ligand rule selects. Compounds: fosfomycin; albocycline (CID 6440973), the weak *S. aureus* MurA inhibitor reported inactive against *E. coli* MurA [2]; UDP-GlcNAc (CID 445675), the natural substrate; and amoxicillin (CID 33613), a penicillin-binding-protein inhibitor with no MurA activity, as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert. The surrogate is labelled as such throughout: *E. coli* MurA is not *S. aureus* MurA, and albocycline's species selectivity [2] proves the pockets are not interchangeable.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise and, critically, Vina is a non-covalent scoring function: it cannot represent the covalent thioether bond through which fosfomycin actually inhibits, so fosfomycin's score prices only its pre-reaction encounter complex. The receptor is one rigid, substrate-bound *E. coli* conformation with both ligands and waters removed. No enzyme, bacterial, animal or human data were generated for this paper.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| UDP-GlcNAc | natural substrate | −9.59 | 607.4 | −4.65 | none |
| Amoxicillin | negative control (PBP inhibitor) | −8.03 | 365.4 | 0.02 | none |
| Albocycline | weak *S. aureus* MurA inhibitor; *E. coli*-negative | −5.96 | 308.4 | 3.17 | none |
| Fosfomycin | approved covalent MurA inhibitor (query) | −4.58 | 138.1 | −0.09 | none |

The hypothesis fails at every level. At the identity level, the pipeline's ligand list came from a human gut enzyme; had the audit not been performed, this paper would have presented maltase-glucoamylase ligands as anti-MRSA MurA leads. At the structure level, the intended species has no experimental structure, so any docking number is a surrogate number. And at the scoring level, the ranking is inverted against pharmacology: fosfomycin, the only approved MurA drug in the set, scores worst (−4.58 kcal/mol) because the covalent bond that makes it a drug is invisible to the scoring function and because, at MW 138, it is by far the smallest molecule present. Amoxicillin, which does not inhibit MurA, scores −8.03 — 3.45 kcal/mol "better" than fosfomycin — purely through size and hydrogen-bond count in a polar pocket. Albocycline scores −5.96 at the *E. coli* enzyme it experimentally does not inhibit [2], while its genuine, weak *S. aureus* activity (IC50 480 µmol/L) belongs to a pocket with no structure to dock into. The substrate UDP-GlcNAc tops the table (−9.59), as it should — it is the molecule the pocket evolved to bind, and the largest compound present — which confirms the grid is on the right site and simultaneously confirms that score here tracks molecular size and polarity, not inhibitory value.

## 4. Discussion

The reframe is that MurA exposes three distinct ways an automated benchmark can mislead, and a credible pipeline must defend against all three separately. Wrong-target ligand retrieval (maltase-glucoamylase for MurA) is a data-provenance failure, caught only by verifying the ChEMBL component accession against the UniProt accession — a one-line check that should be mandatory and automatic. Wrong-species structure substitution is a modelling failure: *E. coli* MurA is a reasonable fold surrogate, but albocycline's *S. aureus*-only activity [2] shows that pocket-level conclusions do not transfer, so surrogate scores must be labelled and never quoted as *S. aureus* results. Covalent-mechanism blindness is a physics failure: for fosfomycin and any warhead-bearing successor, non-covalent docking ranks the encounter complex, and the ranking inverted here (drug last, control second) is the expected outcome, not bad luck. Covalent docking protocols exist, but they require the reactive cysteine, a defined reaction, and validation against time-dependent inactivation kinetics — none of which a similarity-ranked pipeline supplies by default.

What would settle the narrower questions is enzyme work on the correct species. Testable hypotheses: (i) fosfomycin inactivates purified *S. aureus* MurA1 in a time-dependent manner abolished by mutation of the catalytic cysteine; (ii) albocycline reproduces IC50 ≈ 480 µmol/L against *S. aureus* MurA1 and remains inactive against *E. coli* MurA [2]; (iii) amoxicillin shows no MurA inhibition in either species up to 1 mmol/L. An 8–12-week validation path for a university microbiology/pharmacology laboratory: weeks 1–3, clone and purify *S. aureus* MurA1 (Q6G7L0) and reproduce the fosfomycin and albocycline controls in a phosphate-release or HPLC-based MurA assay of the type Liang et al. used [2]; weeks 4–7, single-format dose–response and time-dependence for fosfomycin, albocycline and amoxicillin, with intact-protein mass spectrometry to confirm the covalent adduct; weeks 8–10, MIC determination against MRSA reference strains with and without glucose-6-phosphate supplementation (to control transporter-dependent uptake) and FosB genotyping of isolates; weeks 11–12, crystallisation trials of *S. aureus* MurA1, since the missing structure is the field's bottleneck. Only compounds active in the *S. aureus* enzyme assay earn whole-cell optimisation.

## 5. Limitations

1. No *S. aureus* MurA structure exists; all docking is on the *E. coli* surrogate (1UAE) and is labelled as such. Pocket transferability is contradicted by albocycline's species selectivity [2].
2. The pipeline's ChEMBL target was wrong (human maltase-glucoamylase, CHEMBL2074/O43451); its leads were discarded, so no pipeline-lead docking is reported.
3. Vina cannot model fosfomycin's covalent bond; its score is an encounter-complex estimate and is not comparable with non-covalent scores.
4. One rigid substrate-bound conformation, one centre, one protocol; no waters, dynamics, or transporter (GlpT/UhpT) uptake modelling — uptake, not target affinity, often limits fosfomycin in *S. aureus*.
5. The Pakistan MRSA pooled estimate carries extreme heterogeneity (I²=98.9%) [1] and is cited as context, not as a precise national rate.
6. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, antibacterial activity or safety.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled.

## 6. Conclusion

The pipeline resolved the right protein, retrieved ligands for a human digestive enzyme, found no structure for the intended species, and — on a labelled *E. coli* surrogate — ranked the approved covalent drug last and a non-MurA antibiotic second. Each failure was caught by audit, not by the pipeline. Docking is triage, not proof; for MurA it is triage only after provenance, species and mechanism checks that automation currently skips. The *S. aureus* enzyme assay decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH) antimicrobial-resistance programme, with the Higher Education Commission (HEC). **Exact change:** fund and require, as a condition of public AMR research grants, (i) deposition of target-provenance verification (UniProt accession matched to ChEMBL component accession) in any computational screening report, and (ii) prioritisation of the missing *S. aureus* MurA structure and a standardised MurA enzyme assay in national AMR laboratory capacity-building, so that fosfomycin-adjacent claims for MRSA are tested on the Pakistani-relevant species and enzyme rather than imported surrogate scores. **Reversal condition:** if an experimental *S. aureus* MurA structure is deposited and independent audits show provenance errors have disappeared from funded reports, both requirements can be retired. The principle is *hifz al-nafs* (protection of life): with roughly half of Pakistani clinical *S. aureus* isolates methicillin-resistant in the pooled estimate [1], research effort spent docking gut-enzyme ligands against a surrogate pocket is effort diverted from patients. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for antimicrobial policy, and no classical authority addressed MurA). Provenance checks and the right enzyme are how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Ali S, Shafiq M, Aziz A, ur Rahman N, Bakky MAH. The prevalence of methicillin-resistant *Staphylococcus aureus* in clinical settings of Pakistan: a systematic review and meta-analysis. *J Epidemiol Glob Health*. 2026;16:69. doi:10.1007/s44197-026-00587-y.
2. Liang H, et al. Elucidating the inhibition of peptidoglycan biosynthesis in *Staphylococcus aureus* by albocycline, a macrolactone isolated from *Streptomyces maizeus*. *Bioorg Med Chem*. 2018;26(12):3453–3460. doi:10.1016/j.bmc.2018.05.017.
3. RCSB Protein Data Bank. 1UAE: Structure of UDP-N-acetylglucosamine enolpyruvyl transferase (MurA, *E. coli*) with UDP-GlcNAc and fosfomycin hydrolysis product (1.80 Å). Accessed 21 December 2026.
4. UniProt Q6G7L0 (MURA1_STAAS, *S. aureus* MurA1); ChEMBL target CHEMBL2074 (human maltase-glucoamylase, component O43451) — retrieved in error by the pipeline, verified live 21 December 2026.
5. PubChem compound records: fosfomycin CID 446987; albocycline CID 6440973; UDP-N-acetylglucosamine CID 445675; amoxicillin CID 33613. Accessed 21 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON and logs), including the wrong-target retrieval and the labelled surrogate benchmark with centre audit, are retained in the project workspace (`hidden_files/dock-HP-261-2026-12-21.json`, `dock-HP-261-2026-12-21-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
