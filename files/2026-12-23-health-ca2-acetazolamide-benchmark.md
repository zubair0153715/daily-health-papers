# Every Acetazolamide Structure the Search Returns Is the Wrong Isoform, and Zinc Coordination Is Invisible: Sulfonamides Within Noise at Carbonic Anhydrase II (3K34)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 23 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Carbonic anhydrase II (CA2) is the high-activity cytosolic isoform inhibited by acetazolamide in glaucoma, altitude sickness and epilepsy. We asked whether a standard automated docking pipeline can benchmark CA2 ligands against acetazolamide. Identity audit mattered: text searches for acetazolamide structures return carbonic anhydrase XIII (3CZV), XII (1JD0) and I (1AZM) before II. Audited by accession — UniProt P00918, ChEMBL CHEMBL205 (component P00918) — the benchmark used 3K34 (0.90 Å), centre on the co-crystallised sulfonamide SUA, with zinc and a mercury derivative excluded. Docking gave acetazolamide −6.70/−6.66 kcal/mol in duplicate, methazolamide −6.82, dorzolamide −6.83, brinzolamide −6.64, ethoxzolamide −6.28, the best pipeline lead −7.41 and metformin −5.36. Five sulfonamide drugs and leads span about 1 kcal/mol, inside Vina's ±1–2 kcal/mol noise, and the score cannot represent sulfonamide–zinc coordination, the interaction that defines this class. Isoform selectivity is likewise unseen. The next step is a CA isoform enzyme panel, not a larger screen. The claim would be refuted if a single-format CA2 enzyme assay ranked these five drugs in their docked order with potency gaps matching the score gaps.

**Keywords:** carbonic anhydrase II; CA2; acetazolamide; dorzolamide; brinzolamide; sulfonamide; zinc; isoform selectivity; molecular docking; AutoDock Vina

---

## 1. Introduction

Humans have fifteen carbonic anhydrase isoforms; CA2 is among the fastest enzymes known and the classic sulfonamide target [1]. Acetazolamide, the prototype inhibitor, is used in glaucoma, altitude sickness, epilepsy and metabolic alkalosis; methazolamide is its oral relative, while dorzolamide and brinzolamide are topical glaucoma drugs engineered to act in the eye and spare the rest of the body. That engineering is the point: in this family, value lies in isoform selectivity and tissue distribution, not in raw CA2 affinity, which sulfonamides achieve almost by default through coordination of the catalytic zinc. A docking table that ranks sulfonamides at CA2 without a zinc term and without isoform counter-screens is measuring the least decision-relevant quantity available.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark CA2 ligands against acetazolamide well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, enzyme inhibition, isoform selectivity, or clinical effect.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 23 December 2026 plus the computation below. Every reference was verified against its Europe PMC or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing carbonic anhydrase or sulfonamides; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 23 December 2026 with target "Carbonic anhydrase 2 (CA2)" and query compound acetazolamide (PubChem CID 1986). Identity audit passed for the target: UniProt P00918 (human carbonic anhydrase 2), ChEMBL CHEMBL205 verified live with component P00918, 60 bioactivities retrieved, 26 leads ranked (top similarities only 0.19–0.21). One top lead, CHEMBL218490, matches dorzolamide's molecular formula and descriptors exactly (C10H16N2O4S3) — a known drug returned as a lead, reported as such. Structure selection is where audit mattered most: a full-text RCSB search for human carbonic anhydrase II with acetazolamide returns 3CZV (carbonic anhydrase XIII with acetazolamide), 1JD0 (carbonic anhydrase XII with acetazolamide) and 1AZM (carbonic anhydrase I with a sulfonamide) among its top hits — three wrong isoforms, each a plausible-looking docking target. Auditing by UniProt accession P00918 (1,277 experimental entries) and inspecting HETATM records gave 3K34, human CA2 with a sulfonamide inhibitor at 0.90 Å.

### 2.3 Benchmark re-dock with class controls

HETATM audit of 3K34: the sulfonamide inhibitor SUA (21 atoms), the catalytic Zn, a hydroxy-mercury benzoic acid derivative (HGB, a heavy-atom crystallisation artefact), and three glycerols. The grid centre (−5.56, 5.03, 13.03) is the SUA centroid recomputed from the HETATM records; Zn, HGB and glycerols were excluded. Compounds: acetazolamide (query, docked twice); the pipeline's top two leads; methazolamide (CID 4100), dorzolamide (CID 5284549) and brinzolamide (CID 68844), approved carbonic anhydrase inhibitors; ethoxzolamide (CID 3295), a further sulfonamide inhibitor; and metformin (CID 4091), an approved antidiabetic with no CA activity, as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert.

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise, and Vina does not score metal coordination: the sulfonamide nitrogen–Zn bond that anchors every drug in this table contributes no explicit term, and the ionisation state of the sulfonamide (the zinc-binding species is the anion) is implicit in ligand preparation. The receptor is one rigid conformation, albeit at 0.90 Å; isoform selectivity across fifteen human CAs cannot be assessed from CA2 alone, and topical versus systemic distribution — dorzolamide's and brinzolamide's actual design achievement — is a formulation and pharmacokinetic property no docking score contains. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL5570465 | pipeline lead | −7.41 | 325.2 | 2.19 | none |
| CHEMBL218490 | pipeline lead (= dorzolamide formula) | −7.13 | 324.5 | 0.61 | none |
| Dorzolamide | approved CA inhibitor (topical) | −6.83 | 324.5 | 0.61 | none |
| Methazolamide | approved CA inhibitor | −6.82 | 236.3 | −1.42 | none |
| Acetazolamide | approved CA inhibitor (query, twice) | −6.70 / −6.66 | 222.3 | −0.86 | none |
| Brinzolamide | approved CA inhibitor (topical) | −6.64 | 383.5 | 0.09 | none |
| Ethoxzolamide | sulfonamide CA inhibitor | −6.28 | 258.3 | 1.34 | none |
| Metformin | negative control (antidiabetic) | −5.36 | 129.2 | −1.24 | none |

The whole sulfonamide class collapses into about 1 kcal/mol: five drugs from −6.28 to −6.83, the query reproducing in duplicate (−6.70/−6.66), the best pipeline lead at −7.41 only ~0.7 kcal/mol ahead of acetazolamide — inside noise — and the negative control metformin at −5.36, barely 1 kcal/mol behind ethoxzolamide. Two audit findings frame the numbers. First, the second pipeline lead is dorzolamide by formula and descriptors (−7.13 vs −6.83 for the named drug): rediscovery again, as in the companion XPO1 paper in today's run. Second, the separation between known CA drugs and a non-ligand is the smallest in today's five benchmarks, because these are small, polar molecules whose key interaction — sulfonamide anion to Zn — is the one term the scoring function lacks; size-driven scoring then compresses real potency differences into noise. Read naively, CHEMBL5570465 is a "better than acetazolamide" lead. Read honestly, nothing in this table ranks these compounds, and nothing in it addresses isoform selectivity or topical delivery, the properties that differentiate the approved drugs. The honest claim template is: "scores within noise of acetazolamide at 3K34; CA isoform enzyme panel required."

## 4. Discussion

The reframe is that CA2 is where docking's two silent assumptions — right protein, scored interactions — both fail in instructive ways. The isoform trap is the sharpest in today's run: the search literally returns acetazolamide bound to the wrong carbonic anhydrases (XIII, XII, I), each structure real, each docking run publishable-looking, each answer about a different enzyme. Accession-based audit (P00918) plus HETATM inspection is the entire fix, and it costs minutes. The interaction trap is deeper: when the defining bond is to a metal ion and the scoring function has no metal term, a compressed, near-flat ranking is not a surprising result to explain away but the expected output, and "lead beats drug by 0.7 kcal/mol" claims built on it are noise dressed as discovery. Finally, the clinical differentiators in this class — dorzolamide and brinzolamide as topical agents sparing systemic CA — are invisible to any active-site score, a reminder that the best drug in a table is often decided outside the pocket.

Testable hypotheses: (i) in a single-format CA2 enzyme assay, acetazolamide, methazolamide, dorzolamide and brinzolamide inhibit at concentrations whose order does not match their docked order; (ii) CHEMBL5570465 shows no CA2 potency advantage over acetazolamide, despite its −7.41 score; (iii) isoform counter-screening (CA1, CA9, CA12 at minimum) separates the topical drugs' profiles in a way the CA2-only table cannot. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish a CA2 activity assay (CO2 hydration or esterase surrogate, with the surrogate's limits stated) with acetazolamide controls; weeks 4–7, dose–response for the leads and the five drugs; weeks 8–10, isoform counter-screening where enzyme is available; weeks 11–12, write up with isoform ratios stated before docking scores. A sulfonamide lead without an isoform panel is not a CA2 lead.

## 5. Limitations

1. One rigid conformation (3K34, 0.90 Å); the mercury derivative and glycerols in the entry are crystallisation artefacts, excluded from the centre but present in the deposited structure.
2. Sulfonamide–Zn coordination and sulfonamide ionisation are not scored by Vina; the class-defining interaction is absent from every number.
3. Vina noise (±1–2 kcal/mol) covers the entire spread of the five drugs and the lead's margin; no ranking in the table is evidence.
4. Isoform selectivity across fifteen human carbonic anhydrases, and topical versus systemic distribution, are unmodelled.
5. One pipeline lead matches dorzolamide by formula/descriptors; identifications rest on that identity, stated openly. The other lead is a ChEMBL chemotype of unverified purity and prior art.
6. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, selectivity or clinical effect.
7. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses CA2; that gap is named, not filled.

## 6. Conclusion

Search by name and the pipeline docks acetazolamide into carbonic anhydrases XIII, XII or I; audit by accession and the scores still cannot rank sulfonamides, because the zinc bond that defines them is not in the scoring function. Docking is triage, not proof; at CA2 it barely triages. The isoform enzyme panel decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational pharmacology reports to document structure selection by UniProt accession (not text search) with HETATM centre audit, and to state in the abstract when the class-defining interaction (here, metal coordination) is not scored by the docking function used. **Reversal condition:** if independent audits show wrong-isoform docking and unscored-interaction claims have disappeared from funded reports, the requirement can be retired. The principle is *hifz al-'aql* (protection of intellect) alongside *hifz al-nafs* (protection of life): glaucoma patients are harmed twice by inflated claims — once by diverted research money, once by false hope. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for ophthalmology policy, and no classical authority addressed CA2). Honest claim limits are how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Supuran CT, Capasso C. Carbonic anhydrases I and II. *Enzymes*. 2026. doi:10.1016/bs.enz.2026.06.005. PMID: 42486551.
2. RCSB Protein Data Bank. 3K34: Human carbonic anhydrase II with a sulfonamide inhibitor (0.90 Å); 3CZV: human carbonic anhydrase XIII with acetazolamide; 1JD0: human carbonic anhydrase XII with acetazolamide; 1AZM: human carbonic anhydrase I with sulfonamide — the latter three not used for docking. Accessed 23 December 2026.
3. UniProt P00918 (human carbonic anhydrase 2); ChEMBL target CHEMBL205 (component P00918) — verified live 23 December 2026.
4. PubChem compound records: acetazolamide CID 1986; methazolamide CID 4100; dorzolamide CID 5284549; brinzolamide CID 68844; ethoxzolamide CID 3295; metformin CID 4091. Accessed 23 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on SUA with zinc/mercury exclusion, are retained in the project workspace (`hidden_files/dock-HP-247-2026-12-23.json`, `dock-HP-247-2026-12-23-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
