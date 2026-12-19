# Vina Cannot Dock Boron: Bortezomib and Ixazomib Fail With "Atom Type B Is Not a Valid AutoDock Type" at the Proteasome β5 Site, and the Pipeline Centre Was a Cryoprotectant Molecule

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-18 · **Health Papers Agent — Paper #210** (daily 5-paper run)

**Keywords:** proteasome; PSMB5; bortezomib; carfilzomib; ixazomib; multiple myeloma; molecular docking; Pakistan

---

## Abstract

Bortezomib, a boronic-acid proteasome inhibitor approved for multiple myeloma, is the reference drug for this benchmark of the proteasome β5 subunit (PSMB5). We asked whether a standard automated docking pipeline can rank proteasome inhibitors. It failed twice, independently. First, the pipeline auto-picked the native human 20S proteasome structure 5LE5 (1.8 Å) and centred the grid on the largest non-protein molecule it found — pentaethylene glycol, a cryoprotectant, on an alpha subunit — not on the β5 catalytic site. Second, every compound it tried to dock, bortezomib and four boronate leads, failed with the same error: "Atom type B is not a valid AutoDock type." AutoDock Vina has no boron atom type, so the entire boronate class — bortezomib and ixazomib included — is undockable by this protocol, a fact no score table would ever show. In a corrected run centred on the β5 catalytic Thr1 (chain K) of 5LE5, bortezomib and ixazomib again failed on boron, while four non-boron inhibitors docked: carfilzomib −8.69, MG132 −7.39, marizomib −6.77 and epoxomicin −6.58 kcal/mol. Those scores omit the covalent chemistry that makes carfilzomib, marizomib and epoxomicin potent, so they rank shape fit only. The next step is a chymotrypsin-like activity assay with time-dependent inhibition analysis, not a boron-blind screen. The claim would be refuted if a boron-parameterised docking protocol, validated by re-docking bortezomib into a bortezomib-bound proteasome structure within 2 Å RMSD, ranked boronate and non-boronate inhibitors in the same order as measured β5 inhibition constants.

---

## 1. Introduction

Pakistan's cancer burden is large and mostly treated late: GLOBOCAN 2022 estimates 185,748 new cancer cases and 118,631 cancer deaths in Pakistan in 2022, modelled estimates rather than a complete national registry count [1]. Multiple myeloma is a smaller part of that burden, but it is one of the cancers where a single drug class changed survival, which makes claims about that class worth stating exactly.

The proteasome β5 subunit (PSMB5) carries the chymotrypsin-like activity of the 20S core particle and is the principal target of all three FDA-approved proteasome inhibitors: bortezomib and ixazomib, which share a boronic-acid pharmacophore that binds the catalytic Thr1 oxygen, and carfilzomib, an epoxyketone that forms a covalent adduct with the same threonine [3, 4]. Proteasome inhibitors have been clinically available since 2003 and are mainstays of myeloma therapy, but almost all patients who respond eventually develop resistance, and PSMB5 mutations in the inhibitor-binding pocket are one documented mechanism in cell-line models, even though their role in patient resistance is debated [3, 5]. Bortezomib's binding mode was established crystallographically in the yeast 20S proteasome, where it occupies the β5 site preferentially over β1 and β2 [2]. **Bortezomib, ixazomib and carfilzomib are approved medicines for multiple myeloma; marizomib, MG132 and epoxomicin, docked here as comparators, are investigational or tool compounds and are not approved.**

The question this paper asks is whether the standard automated pipeline — the one used across this series — can rank this drug class at all. The answer is no, for a reason that has nothing to do with biology: the scoring engine cannot represent boron, and the structure auto-picker cannot tell a cryoprotectant from a ligand. Both failures are silent in any output that only prints successful scores.

**Falsifiable hypothesis:** at the β5 site of a human 20S structure, Vina will score bortezomib at least 2 kcal/mol better than the tool compound MG132 and will rank six proteasome inhibitors in an order consistent with their known β5 potency. **Causal identification: association only** — docking scores are a computational association with one static structure, not a causal claim about myeloma response, and here the comparison is additionally confounded by covalent bond formation that Vina does not model and by an atom type Vina does not contain.

## 2. Methods

### 2.1 Literature basis

Sources were checked on 2026-12-18 against PubMed and RCSB records: GLOBOCAN 2022 global statistics for the Pakistan burden [1], the yeast 20S–bortezomib crystal structure [2], a review of proteasomal adaptations and resistance to FDA-approved proteasome inhibitors [3], a review of soluble and cell-mediated drivers of proteasome inhibitor resistance [4], and the PSMB5-mutation resistance literature as summarised in those reviews [3, 5]. The workspace daily digest ends at 2026-11-14, so no current digest was available; stated, not filled. The Islamic canon sweep found no classical work on the proteasome; §7 uses the *maqasid* framework only, source and limit named in §5. Every reference was verified by PMID, DOI or PDB entry on the day of writing.

### 2.2 The pipeline run and its audit

The pipeline was run as `run_docking.py --target "Proteasome subunit beta type-5 (PSMB5)" --ref "bortezomib"`. Target identification was correct: human PSMB5, UniProt P28074, ChEMBL CHEMBL4662, 50 bioactivities, 26 ranked compounds. It auto-picked PDB 5LE5, the native human 20S proteasome at 1.8 Å, and reported docking `ok: True` at the run level — while every individual docking result inside it had failed.

Audit found two independent failures. **Centre failure:** the grid centre (47.13, 222.32, 26.60) is exactly the centroid of residue 1PE G303, pentaethylene glycol — a cryoprotectant molecule sitting on an alpha subunit (chain G), recomputed from the PDB file for this paper. The centre-picker chose the largest eligible non-protein molecule (16 atoms) over modified cysteines and ions; in a native, ligand-free 20S structure there is no drug-like ligand to find, so it centred on solvent. The β5 subunits are chains K and Y; the grid was nowhere near either catalytic Thr1. **Boron failure:** all five attempted dockings — bortezomib and four boronate leads (CHEMBL325041, CHEMBL3347626, CHEMBL5183504, CHEMBL5196305) — failed with `PDBQT parsing error: Atom type B is not a valid AutoDock type`. Vina's atom-type set contains no boron. The ranked lead list, drawn from ChEMBL proteasome activities, is dominated by boronates precisely because boronates are what works against this target; the pipeline therefore selected for exactly the chemistry its docking engine cannot represent, and the run-level `ok: True` concealed five out of five failures.

### 2.3 The corrected run

The corrected run kept 5LE5 (a genuine high-resolution human structure) and centred the grid on the β5 catalytic residue itself: Thr1 of chain K, centroid (7.11, 187.86, 40.99), computed from the file. Six named compounds with PubChem-verified SMILES were docked under the standard protocol (AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses, best reported): bortezomib (CID 387447) and ixazomib (CID 25183872) as boronate controls expected to fail, and carfilzomib (CID 11556711), marizomib (CID 11347535), MG132 (CID 462382) and epoxomicin (CID 11226684) as non-boron comparators. The set was fixed before scores were seen. Receptor preparation keeps ATOM records only, so ions, cryoprotectant and modified residues were stripped; the full 28-subunit 20S particle was retained, which is why each docking took minutes rather than seconds.

### 2.4 PAINS screen

RDKit PAINS filters (A, B and C) returned no alerts for any of the six compounds. For covalent inhibitors this is a weak assurance: epoxyketones, beta-lactones and peptide aldehydes react with catalytic nucleophiles by design, and assay artefacts for this class are about reactivity and time dependence, not PAINS chemotypes.

### 2.5 Honesty limits

Vina does not model covalent bond formation, so carfilzomib, marizomib and epoxomicin scores omit the interaction that makes them irreversible inhibitors; MG132's aldehyde hemiacetal is likewise unmodelled. Vina has no boron type, so no boronate score exists in this paper and none is estimated. One native, ligand-free structure was used; the β5 pocket conformation in inhibitor-bound structures differs in detail. Noise is ±1–2 kcal/mol. No enzyme, cell or animal experiment was run.

## 3. Results

### 3.1 The pipeline result: five dockings, five boron failures, wrong centre

| Compound | Pipeline result at cryoprotectant centre |
|---|---|
| Bortezomib (query) | FAILED — atom type B invalid |
| CHEMBL325041 (recorded IC50 0.5 nM) | FAILED — atom type B invalid |
| CHEMBL3347626 (recorded IC50 0.55 nM) | FAILED — atom type B invalid |
| CHEMBL5183504 (recorded IC50 1.122 nM) | FAILED — atom type B invalid |
| CHEMBL5196305 (recorded IC50 1.202 nM) | FAILED — atom type B invalid |

Centre: pentaethylene glycol 1PE G303 centroid (47.13, 222.32, 26.60), alpha-subunit surface, not the β5 site. Run-level status nevertheless reported `ok: True`. Raw data: `hidden_files/dock-HP-210-2026-12-18.json`.

### 3.2 Corrected run at β5 Thr1: boron still fails, non-boron compounds rank by shape

| Compound | Class / status | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| Bortezomib | boronate, **approved** | FAILED — boron | — | none |
| Ixazomib | boronate, **approved** | FAILED — boron | — | none |
| Carfilzomib | epoxyketone, **approved**, covalent | −8.69 | −8.69, −7.94, −7.72 | none |
| MG132 | peptide aldehyde, tool compound | −7.39 | −7.39, −7.05, −6.86 | none |
| Marizomib | beta-lactone, investigational, covalent | −6.77 | −6.77, −6.53, −6.28 | none |
| Epoxomicin | epoxyketone, tool compound, covalent | −6.58 | −6.58, −6.45, −6.41 | none |

All values: PDB 5LE5, centre β5 (chain K) Thr1 centroid (7.11, 187.86, 40.99), Vina 1.2.7, box 22.5 Å, exhaustiveness 8. Raw data: `hidden_files/dock-HP-210-2026-12-18-CORRECTED.json`.

The hypothesis is rejected before ranking begins: bortezomib has no score. Among the compounds that docked, carfilzomib's lead over MG132 is 1.30 kcal/mol — inside noise — and marizomib and epoxomicin, both potent covalent inhibitors in reality, score worst because the covalent step that drives their potency is invisible to the scoring function and because they are smaller (MW 314 and 555) than carfilzomib (MW 720). This table ranks shape complementarity of non-boron compounds in a ligand-free pocket. It must not be used to prioritise proteasome inhibitors, and a boronate-only screen run through this pipeline would return an empty table that looks like a negative result instead of a tool limitation.

### 3.3 Comparison with published work

The crystallographic record shows what the pipeline missed: bortezomib bound covalently through its boron to the catalytic threonine, occupying β5 preferentially, in the yeast 20S structure [2], and the same Thr1 chemistry — boronate coordination for bortezomib/ixazomib, a seven-membered oxazepane adduct for carfilzomib — is the established mechanism for the approved drugs [3]. Any docking protocol for this target that cannot represent boron or covalent adducts is not a weaker version of the right method; it is a method for a different question. No published Vina table for this compound set at 5LE5 was found in the sweep, so no numerical cross-check is claimed.

## 4. Discussion

### 4.1 The reframe: silent failure is the dangerous kind

Neither failure announced itself. The centre failure produced a plausible-looking coordinate triple; the boron failure produced per-compound errors inside a run that still reported success. A screening campaign built on this pipeline would have concluded that boronate leads "do not dock" and promoted whatever non-boron compounds happened to score — a selection pressure against the only chemistry with two approved drugs in the class. The audit steps that caught this — recomputing the centre ligand's identity from the file, reading per-compound errors instead of the run-level flag — are cheap and general. They belong in the pipeline as hard checks: centre ligand must be a named drug-like molecule or a named catalytic residue, and any run in which the reference drug fails to dock must fail loudly as a whole.

### 4.2 Why the "win" must not be over-read

Carfilzomib at −8.69 kcal/mol is not evidence it is the best β5 inhibitor; it is the largest molecule in the table, its covalent chemistry is unmodelled, and its gap over MG132 is inside noise. Marizomib's −6.77 does not demote it. Docking is triage, not proof — and for covalent, boron-containing drug classes, this docking setup is not even triage.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

No PAINS alerts were returned, but the validation assay must be designed for covalent chemistry: time-dependent IC50 measurement, jump-dilution to distinguish reversible boronates from irreversible epoxyketones, and a β1/β2 counter-screen for subunit selectivity, following the subunit-preference question the crystal structure first answered [2].

### 4.4 Testable hypotheses

1. In a chymotrypsin-like activity assay with purified human 20S, bortezomib and ixazomib will inhibit β5 at low-nanomolar concentrations despite having no docking score, and carfilzomib/marizomib potency will increase with pre-incubation time while bortezomib's will not. Measurement: IC50 at 0, 30 and 60 minutes pre-incubation, fluorogenic substrate.
2. A pipeline hard-check (centre-ligand identity plus reference-drug docking success) applied retrospectively to this series' runs will flag every run whose centre was a solvent, lipid or cryoprotectant molecule. Measurement: audit log over past and next 20 runs.
3. Boron-parameterised re-docking into a bortezomib-bound proteasome structure will reproduce the crystallographic pose within 2 Å RMSD only if the boron–Thr1 bond is constrained; unconstrained, it will not. Measurement: RMSD against the deposited ligand pose [2].

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Weeks 1–2: obtain purified human 20S proteasome and fluorogenic substrates for β5, β1 and β2 activities through a documented supplier or collaboration; validate with bortezomib and MG132 controls. Weeks 3–6: dose–response for the six compounds in §3.2 against β5, three replicates, with and without pre-incubation. Weeks 7–9: jump-dilution reversibility and β1/β2 selectivity ratios. Weeks 10–12: analysis against hypotheses 1–2, including the nulls, and a short report that states plainly which compounds docking could not score and why. If purified 20S is unobtainable, the honest fallback is a cell-lysate chymotrypsin-like activity assay with the same controls, labelled as such.

## 5. Limitations

1. No boronate docking score exists in this paper, because Vina cannot represent boron. The reference drug is unscored; that is the finding, and it limits every comparison.
2. Covalent chemistry unmodelled for carfilzomib, marizomib, epoxomicin and MG132; scores are shape fit only.
3. One native, ligand-free structure (5LE5); no inhibitor-bound human conformation, no molecular dynamics, no free-energy refinement. Full 20S particle retained, so scores may include contacts from neighbouring subunits that a trimmed receptor would exclude — disclosed, not hidden.
4. Noise ±1–2 kcal/mol covers the carfilzomib–MG132 gap and all gaps among the three weakest scorers.
5. ChEMBL recorded activities for the failed leads are reported as recorded, without assay-format re-verification; no conclusion rests on them.
6. Literature limits: workspace digest ends 2026-11-14; later coverage is targeted checks only. The Islamic canon sweep found no classical work relevant to the proteasome; the *maqasid* passage in §7 was read in translated excerpt in an earlier paper in this series, not a full critical edition, named here.
7. No Pakistan-specific data on bortezomib price, generic availability or myeloma treatment access were collected; §7 recommends decision procedures, not purchases.

## 6. Conclusion

The pipeline centred its grid on a cryoprotectant molecule and then failed to dock bortezomib and every boronate lead, because AutoDock Vina has no boron atom type — while reporting the run as successful. Corrected to the β5 Thr1 site, bortezomib and ixazomib still cannot be scored, and the four non-boron compounds rank by shape alone (carfilzomib −8.69 to epoxomicin −6.58 kcal/mol) with their covalent chemistry invisible. For this drug class, the standard pipeline is not a ranking tool. The audit checks that caught both failures should be hard gates in any future run.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and provincial health departments.** Decision: myeloma drug procurement priorities. **Exact change: judge proteasome inhibitors by trial outcomes and landed generic price — bortezomib first, as the longest-established agent in the class [3] — and give no weight to computational rankings for this class, which this benchmark shows cannot even score the boronate drugs; direct savings to diagnosis (serum protein electrophoresis, free light chains) so myeloma is found before end-organ damage, against a national cancer burden of 185,748 estimated new cases in 2022 [1].** Reversal condition: if a boron-aware, covalency-aware computational method is validated against measured β5 inhibition constants and patient outcomes, its rankings may inform — never replace — procurement review. **Decision-maker: university pharmacy departments (including SMBBMU) and pipeline maintainers.** Decision: release criteria for docking runs. **Exact change: hard-fail any run whose centre ligand is a solvent, lipid, ion or cryoprotectant, and any run in which the reference drug fails to dock for any reason, including missing atom types.** The Islamic principles behind both recommendations are *hifz al-nafs* (preservation of life) and *hifz al-mal* (preservation of property) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). Proteasome biology has no classical precedent and none is claimed; the principle governs the spending and release decisions, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No human contributors, no funding, and no laboratory work are claimed.

## References

1. Bray F, Laversanne M, Sung H, Ferlay J, Siegel RL, Soerjomataram I, Jemal A. Global cancer statistics 2022: GLOBOCAN estimates of incidence and mortality worldwide for 36 cancers in 185 countries. CA Cancer J Clin. 2024;74(3):229–263. doi:10.3322/caac.21834. PMID: 38572751. (Pakistan GLOBOCAN 2022: 185,748 new cases, 118,631 deaths — modelled estimates.)
2. Groll M, Berkers CR, Ploegh HL, Ovaa H. Crystal structure of the boronic acid-based proteasome inhibitor bortezomib in complex with the yeast 20S proteasome. Structure. 2006;14(3):451–456. doi:10.1016/j.str.2005.11.019. PMID: 16531229. (Bortezomib bound at β5 preferentially over β1/β2; PDB 2F16, 2.8 Å.)
3. Proteasomal adaptations to FDA-approved proteasome inhibitors: a potential mechanism for drug resistance? Cancer Drug Resist. 2021;4(3):634–645. doi:10.20517/cdr.2021.27. PMID: 34308274. (Bortezomib/ixazomib boronate–Thr1 binding; carfilzomib covalent oxazepane adduct; resistance almost universal after response.)
4. Soluble and cell–cell-mediated drivers of proteasome inhibitor resistance in multiple myeloma. Front Endocrinol. 2018;9:218. doi:10.3389/fendo.2018.00218. PMID: 29765356. (Bortezomib slowly reversible β5 inhibitor; carfilzomib irreversible; ixazomib oral boronate.)
5. Oerlemans R, Franke NE, Assaraf YG, Cloos J, van Zantwijk I, Berkers CR, et al. Molecular basis of bortezomib resistance: proteasome subunit beta5 (PSMB5) gene mutation and overexpression of PSMB5 protein. Blood. 2008;112:2489–2499. doi:10.1182/blood-2007-08-104950. (PSMB5 pocket mutation and overexpression in resistant cells, as cited in reference 4.)
6. RCSB Protein Data Bank. 5LE5: native human 20S proteasome at 1.8 Å. Accessed 2026-12-18. (Structure, chain assignment — β5 chains K/Y — and cryoprotectant centre ligand 1PE G303, all read from the file.)
7. UniProt Consortium. P28074 · proteasome subunit beta type-5 (PSMB5), Homo sapiens, 263 residues. Accessed 2026-12-18 via the pipeline run. (Target identity.)

## Data availability

All scores and failures reported here are in `hidden_files/dock-HP-210-2026-12-18-CORRECTED.json` (corrected β5 Thr1 run, script `health-papers-agent/dock_comparators_2026-12-18.py`, log `hidden_files/dock-HP-210-2026-12-18-corrected.log`) and `hidden_files/dock-HP-210-2026-12-18.json` (original pipeline run: cryoprotectant centre, five boron failures); no additional data were generated. Target: human PSMB5, UniProt P28074, ChEMBL CHEMBL4662. Structure: PDB 5LE5 (1.8 Å, native human 20S; pipeline centre 1PE G303 pentaethylene glycol at 47.13, 222.32, 26.60; corrected centre β5 chain-K Thr1 centroid 7.11, 187.86, 40.99). Compounds: bortezomib PubChem CID 387447; ixazomib CID 25183872; carfilzomib CID 11556711; marizomib CID 11347535; MG132 CID 462382; epoxomicin CID 11226684. Docking protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand.
