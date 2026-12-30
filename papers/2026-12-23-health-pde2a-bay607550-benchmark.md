# The Search Returns the Wrong Phosphodiesterase, and Selectivity Is Invisible: Sildenafil and Cilostazol Tie BAY 60-7550 at PDE2A (4JIB)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 23 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Phosphodiesterase 2A (PDE2A) hydrolyses cAMP and cGMP and is a preclinical target in cognition, heart failure and inflammation; BAY 60-7550 is its standard tool inhibitor and no PDE2A drug is approved. We asked whether a standard automated docking pipeline can benchmark PDE2A ligands against BAY 60-7550. Identity audit mattered twice: a text search for PDE2A inhibitor structures returns PDE6D (5E80) first, and the classic PDE2A structure 1Z1L is apo. Audited by accession — UniProt O00408, ChEMBL CHEMBL2652 (component O00408) — the benchmark used 4JIB (1.72 Å), centre on the co-crystallised inhibitor 1L6. Docking gave BAY 60-7550 −9.33/−9.42 kcal/mol in duplicate, the best pipeline lead (CHEMBL6045656) −9.63, sildenafil (a PDE5 inhibitor) −9.43, cilostazol (a PDE3 inhibitor) −9.38, theophylline −6.07 and metformin −5.64. A single-structure score cannot show PDE-family selectivity: two approved drugs for other PDEs tie the PDE2A tool compound within Vina's ±1–2 kcal/mol noise. The next step is a PDE-family enzyme panel, not a larger screen. The claim would be refuted if a single-format PDE2A enzyme assay showed sildenafil and cilostazol inhibiting PDE2A as potently as BAY 60-7550, matching their docked tie.

**Keywords:** phosphodiesterase 2A; PDE2A; BAY 60-7550; sildenafil; cilostazol; selectivity; cyclic nucleotides; molecular docking; AutoDock Vina; tool compound

---

## 1. Introduction

Eleven phosphodiesterase families hydrolyse cAMP and cGMP, and their catalytic domains are homologous enough that selectivity, not potency, is the hard problem in PDE drug discovery. PDE2A is unusual: it hydrolyses both cyclic nucleotides and is allosterically activated by cGMP binding to its regulatory GAF domains. It is studied preclinically in cognition, heart failure, inflammation and addiction; BAY 60-7550 is the widely used tool inhibitor, shown for example to reduce ethanol intake in mice [1] and to ameliorate amyloid-β-induced cognitive impairment in preclinical models [2]. No PDE2A inhibitor is an approved drug, so any "better than BAY 60-7550" docking claim is a claim against a tool compound, in a family where sildenafil (PDE5) and cilostazol (PDE3) are approved drugs whose value lies precisely in not hitting the other PDEs at clinical doses.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark PDE2A ligands against BAY 60-7550 well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, enzyme inhibition, PDE-family selectivity, or any therapeutic effect.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 23 December 2026 plus the computation below. Every reference was verified against its Europe PMC or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing phosphodiesterases or cyclic nucleotides; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 23 December 2026 with target "cGMP-dependent 3,5-cyclic phosphodiesterase 2A (PDE2A)" and query compound BAY 60-7550 (PubChem CID 135564787). Identity audit passed for the target: UniProt O00408 (human PDE2A), ChEMBL CHEMBL2652 verified live with component O00408, 56 bioactivities retrieved, 26 leads ranked. The top lead, CHEMBL370962 (similarity 0.72), has the same molecular formula as the query (C27H32N4O4) — a close analogue, reported as such. Structure selection is where audit mattered: a full-text RCSB search for "phosphodiesterase 2A inhibitor" returns 5E80 first, which is retinal PDE6 delta subunit (PDE6D), not PDE2A; and 1Z1L, the classic human PDE2A catalytic-domain structure (1.7 Å), contains no inhibitor — only phosphate, zinc and magnesium — so docking there would need an invented centre. Auditing by UniProt accession O00408 (44 experimental entries) and inspecting HETATM records gave 4JIB, a PDE2–inhibitor complex (1.72 Å).

### 2.3 Benchmark re-dock with selectivity controls

The grid centre (9.94, −7.10, −6.16) is the centroid of the co-crystallised inhibitor 1L6 (chain A, 31 atoms) recomputed from the HETATM records; the catalytic Zn and Mg ions were excluded from the centre calculation. Compounds: BAY 60-7550 (query, docked twice); the pipeline's top two leads; sildenafil (CID 135398744), approved PDE5 inhibitor; cilostazol (CID 2754), approved PDE3 inhibitor; theophylline (CID 2153), approved non-selective PDE inhibitor; and metformin (CID 4091), an approved antidiabetic with no PDE activity, as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert. (A first benchmark run was interrupted by a runtime restart after the query duplicate; the reported run is the complete re-run, which reproduced the query at −9.33 vs −9.34 kcal/mol.)

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise. The receptor is one rigid catalytic-domain conformation with its regulatory GAF domains absent, so cGMP allosteric activation — PDE2A's defining regulation — is unmodelled; the catalytic Zn/Mg ions are present in the structure but metal coordination is not scored by Vina. Selectivity across the eleven PDE families cannot be assessed from one family's structure. No enzyme, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL6045656 | pipeline lead | −9.63 | 383.5 | 3.05 | none |
| Sildenafil | approved PDE5 inhibitor | −9.43 | 474.6 | 1.61 | none |
| BAY 60-7550 | PDE2A tool inhibitor (query, twice) | −9.33 / −9.42 | 476.6 | 3.82 | none |
| Cilostazol | approved PDE3 inhibitor | −9.38 | 369.5 | 3.46 | none |
| CHEMBL370962 | pipeline lead (query analogue) | −8.92 | 476.6 | 4.23 | none |
| Theophylline | non-selective PDE inhibitor | −6.07 | 180.2 | −1.04 | none |
| Metformin | negative control (antidiabetic) | −5.64 | 129.2 | −1.24 | none |

The hypothesis fails at the exact point that matters for this family. What docking does: it separates PDE ligands (−8.92 to −9.63) from theophylline, a weak non-selective inhibitor (−6.07), and from the non-ligand control (metformin −5.64), and the query reproduces in duplicate (−9.33/−9.42). What it cannot do: show selectivity. Sildenafil, whose clinical identity is PDE5 selectivity, scores −9.43 at PDE2A; cilostazol, a PDE3 drug, scores −9.38; both tie BAY 60-7550, the PDE2A tool compound, and the best pipeline lead CHEMBL6045656 (−9.63) is only 0.2–0.3 kcal/mol ahead of all three — far inside noise. Read naively, this table "discovers" that sildenafil is a PDE2A inhibitor as good as the tool compound. Read honestly, it shows that a homologous catalytic pocket scores PDE-shaped molecules similarly, and that the property a PDE programme actually needs — family selectivity — is not in the table at all. The honest claim template is: "scores within noise of BAY 60-7550 at 4JIB; PDE-family enzyme panel required."

## 4. Discussion

The reframe is that PDE2A is a selectivity benchmark disguised as a potency benchmark. Two audit lessons precede the scores. First, structure search by text is unsafe in a homologous family: the top text hit for PDE2A inhibitors is a different protein (PDE6D, 5E80), and the famous PDE2A structure (1Z1L) is apo, so an unaudited pipeline either docks the wrong PDE or invents a centre in an empty pocket. Accession-based audit (O00408) plus HETATM inspection is the fix, and it is cheap. Second, the comparator matters: BAY 60-7550 is a tool compound, not a drug, so "better than BAY 60-7550" is not a therapeutic claim even when the number is real. The selectivity controls make the point concrete — if sildenafil and cilostazol tie the tool compound, then a lead tying it too (CHEMBL6045656, −9.63) has shown groove fit, nothing more. PDE programmes live or die on the family panel; a docking paper without one should say so in its abstract.

Testable hypotheses: (i) in a single-format enzyme panel (PDE2A, PDE3, PDE5 at minimum), BAY 60-7550 inhibits PDE2A at concentrations where sildenafil and cilostazol do not, reversing the docked tie; (ii) CHEMBL6045656 inhibits PDE2A in vitro but with less than ten-fold selectivity over PDE3/PDE5, as its undifferentiated score predicts; (iii) theophylline's weak score (−6.07) tracks its weak, non-selective enzyme inhibition. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish a PDE2A activity assay (cAMP/cGMP hydrolysis) with BAY 60-7550 and theophylline controls; weeks 4–7, dose–response for the two leads plus sildenafil/cilostazol counter-screens on PDE2A; weeks 8–10, PDE3/PDE5 counter-screening of any active lead; weeks 11–12, write up with selectivity ratios stated before docking scores. A lead without a family panel is not a PDE2A lead.

## 5. Limitations

1. One rigid catalytic-domain conformation (4JIB, 1.72 Å); regulatory GAF domains and cGMP allosteric activation are absent.
2. Catalytic Zn/Mg coordination is not scored by Vina; metal-binding contributions are invisible.
3. Vina noise (±1–2 kcal/mol) covers every gap among BAY 60-7550, sildenafil, cilostazol and the best lead; their order is not evidence.
4. Selectivity across PDE families is unmodelled; sildenafil/cilostazol scores are pocket-fit statements, not PDE2A inhibition claims.
5. BAY 60-7550 is a tool compound with no approved PDE2A drug as comparator; clinical relevance of any ranking is unestablished.
6. Pipeline leads are ChEMBL chemotypes of unverified purity and prior art; the top lead is a same-formula analogue of the query.
7. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, selectivity or therapeutic effect.
8. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses PDE2A; that gap is named, not filled.

## 6. Conclusion

Audit by accession, not by text search, or the pipeline docks PDE6D; dock at an audited centre, and the scores still cannot tell a PDE2A tool compound from PDE5 and PDE3 drugs. Docking is triage, not proof; at PDE2A it triages pocket fit only. The family enzyme panel decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational pharmacology reports on homologous enzyme families to (a) document structure selection by UniProt accession with HETATM centre audit, and (b) include at least one approved drug for a sibling family member as a selectivity control, reporting its score alongside any lead. **Reversal condition:** if independent audits show wrong-protein docking and selectivity-free claims have disappeared from funded reports, the requirement can be retired. The principle is *hifz al-'aql* (protection of intellect) alongside *hifz al-nafs* (protection of life): patients are harmed twice by inflated claims — once by diverted research money, once by false hope. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for PDE policy, and no classical authority addressed PDE2A). Honest claim limits are how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Shi J, Liu H, Pan J, et al. Inhibition of phosphodiesterase 2 by Bay 60-7550 decreases ethanol intake and preference in mice. *Psychopharmacology*. 2018. doi:10.1007/s00213-018-4934-4. PMID: 29876622.
2. Ruan L, Du K, Tao M, et al. Phosphodiesterase-2 inhibitor Bay 60-7550 ameliorates Aβ-induced cognitive and memory impairment via regulation of the HPA axis. *Front Cell Neurosci*. 2019. doi:10.3389/fncel.2019.00432. PMID: 31632240.
3. RCSB Protein Data Bank. 4JIB: Crystal structure of PDE2–inhibitor complex (1.72 Å); 1Z1L: crystal structure of the phosphodiesterase 2A catalytic domain (apo); 5E80: PDE6D in complex with inhibitor-2A (not PDE2A). Accessed 23 December 2026.
4. UniProt O00408 (human cGMP-dependent 3′,5′-cyclic phosphodiesterase, PDE2A); ChEMBL target CHEMBL2652 (component O00408) — verified live 23 December 2026.
5. PubChem compound records: BAY 60-7550 CID 135564787; sildenafil CID 135398744; cilostazol CID 2754; theophylline CID 2153; metformin CID 4091. Accessed 23 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on 1L6 chain A, are retained in the project workspace (`hidden_files/dock-HP-264-2026-12-23.json`, `dock-HP-264-2026-12-23-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
