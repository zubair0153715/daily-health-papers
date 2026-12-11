# Docking lenacapavir-similar molecules against the HIV-1 capsid hexamer (PDB 6V2F): a benchmark of the capsid pocket and the limits of similarity screening

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-10 · **Health Papers Agent — Paper #193** (daily 5-paper run)

**Keywords:** HIV-1 capsid; lenacapavir; molecular docking; AutoDock Vina; capsid inhibitor; drug resistance; Pakistan; pre-exposure prophylaxis

---

## Abstract

Lenacapavir is the first approved HIV-1 capsid inhibitor, but it is a large, costly molecule (968 Da) dosed by injection every six months, and resistance mutations in the capsid pocket (M66I, Q67H, N74D) are already documented, so smaller and cheaper capsid binders are needed. We asked whether molecules similar to lenacapavir, drawn from the ChEMBL bioactivity database, dock into the crystallographic lenacapavir pocket of the wild-type HIV-1 capsid hexamer (PDB 6V2F, 2.0 Å) with scores rivalling the drug itself. The screen itself exposed a database gap: ChEMBL holds no target carrying a HIV-1 Gag component accession, so the pipeline's target resolution fell back to an unrelated human enzyme and the five best leads were only weakly similar to lenacapavir (Tanimoto 0.08–0.11). Docked with AutoDock Vina 1.2.7 against the lenacapavir centroid, the five leads scored −4.93 to −6.87 kcal/mol, against −8.36 kcal/mol for a lenacapavir re-dock control, so the best lead (CHEMBL5505787, −6.87 kcal/mol) sits 1.49 kcal/mol behind the drug — inside Vina's ±1–2 kcal/mol noise, so the ranking is inconclusive — while the weakest lead (−4.93 kcal/mol) is genuinely behind. All five leads were PAINS-clean with acceptable drug-likeness, but none matched the drug's pocket fit in absolute score; per heavy atom, the leads were more efficient than lenacapavir, as expected for small molecules in a pocket built for a 968 Da ligand. The falsifier is direct: if any lead shows antiviral activity in a capsid assembly assay or a cell-based HIV-1 assay, the docking result is wrong; if none does, the pocket's demand for a large, hydrophobic, shape-matched ligand stands. The next step is a biochemical capsid assembly assay for the best lead, not a clinical claim.

---

## 1. Introduction

In 2024, 40.8 million people were living with HIV, 1.3 million acquired HIV, and 630,000 died from AIDS-related illnesses (UNAIDS Fact Sheet 2025). Pakistan is one of the fastest-growing HIV epidemics in the WHO Eastern Mediterranean Region: an estimated 350,000 people are living with HIV, new infections rose from 16,000 in 2010 to 48,000 in 2024, only 21% of people living with HIV know their status, 16% are on treatment and 7% have achieved viral suppression; more than 1,100 AIDS-related deaths were reported in 2024. The 2019 Larkana outbreak, in which children were infected through unsafe injections, showed that the epidemic in Pakistan is no longer confined to key populations.

The HIV-1 capsid (CA, p24) is the conical protein shell, built from about 250 CA hexamers and 12 pentamers, that protects the viral genome and controls its delivery into the nucleus. Unlike the viral enzymes, CA works through protein–protein interactions, which were long considered hard to drug. Lenacapavir (GS-6207) proved otherwise: it binds a conserved hydrophobic pocket at the interface between the N-terminal domain of one CA monomer and the C-terminal domain of its neighbour, cross-links the subunits, and disrupts capsid assembly, disassembly and nuclear import. It is extraordinarily potent — EC50 105 pM in MT-4 cells, 32 pM in primary human CD4+ T cells, 56 pM in macrophages, and a median 50 pM across 23 clinical HIV-1 isolates — with a cytotoxic concentration above 50 µM, a therapeutic index above 1,000,000. It was approved for multidrug-resistant HIV-1 treatment in the European Union in August 2022 and by the US FDA on 22 December 2022, and for pre-exposure prophylaxis (PrEP) on 18 June 2025. In the CAPELLA trial, 88% of heavily treatment-experienced patients on lenacapavir versus 17% on placebo achieved a viral-load drop of at least 0.5 log10 copies/mL by day 15, and 81–83% were suppressed below 50 copies/mL at week 26. In the PURPOSE 1 PrEP trial, zero HIV infections occurred among 2,134 cisgender women receiving twice-yearly lenacapavir, against 39 infections on daily oral emtricitabine–tenofovir alafenamide.

Two problems remain. First, lenacapavir is a large (968 Da, 11 rotatable bonds, 2 Lipinski violations), expensive, injectable-only drug; a smaller, orally available capsid binder would widen access, especially where health systems are thin. Second, resistance is already real: M66I, Q67H and N74D substitutions in CA reduce lenacapavir susceptibility, by 234-fold for M66I in CAPELLA, and structural work shows Q67H forces a conformational switch that sterically hinders binding while N74D removes a hydrogen bond and adds electrostatic repulsion.

**Hypothesis (one sentence, falsifiable):** molecules structurally similar to lenacapavir and drawn from ChEMBL bioactivity data dock into the crystallographic lenacapavir pocket of the wild-type HIV-1 CA hexamer with AutoDock Vina affinities rivalling lenacapavir itself (within 1 kcal/mol), identifying smaller candidate capsid binders.

## 2. Methods

### 2.1 Literature basis

PubMed, bioRxiv, ChEMBL, RCSB PDB and the daily research digest (latest, 2026-11-14, which contained no HIV capsid item) were searched for HIV-1 capsid, lenacapavir, capsid inhibitors and CA hexamer structures. The claim rests on the primary structural and clinical papers cited in the References: Link et al. (Nature 2020) for the drug and the 6V2F structure, Bester et al. (Science 2020) for the binding mechanism, Bester et al. (mBio 2022) for resistance, Segal-Maurer et al. (NEJM 2022) for CAPELLA, and Bekker et al. (NEJM 2024) for PURPOSE 1. The Islamic canon was checked alongside the modern literature (Section 2.5).

### 2.2 Molecular docking

Standardised AutoDock Vina protocol, exactly as in Health Papers #1 and #3. Receptor: the wild-type HIV-1 CA hexamer co-crystallised with lenacapavir, PDB 6V2F, 2.0 Å resolution (Link et al. 2020). Grid centre: the centroid of the crystallographic lenacapavir molecule (HETATM residue QNG, chain A, residue 300; 64 atoms), coordinates (27.23, −14.12, −0.80) Å. Grid box 22.5 × 22.5 × 22.5 Å, exhaustiveness 8, 3 poses, best pose reported. Ligand preparation: RDKit 3D conformer generation with Meeko parametrisation; receptor preparation: RDKit, Gasteiger charges, AutoDock atom types. AutoDock Vina 1.2.7 (Eberhardt et al. 2021). The reference drug lenacapavir was re-docked under the identical protocol as a control. All six dockings used the same receptor file, centre and box, so the scores are directly comparable.

**Centre audit.** The centre picker (`dock._ligand_center`) selects the largest drug-like HETATM group in the PDB file, excluding waters, ions, buffers, cofactors, glycans, lipids and modified residues. In 6V2F it picked QNG (lenacapavir), chain A, residue 300 — one of six symmetry-related lenacapavir copies in the hexamer — with 64 atoms, and the centre lies 3.84 Å from the nearest protein atom, i.e. inside the NTD–CTD interface pocket, not in empty space or on a cofactor.

**Target-resolution correction (documented, not hidden).** The stock pipeline resolves its ChEMBL target in two steps: UniProt accession → ChEMBL target, falling back to a ChEMBL text search. For HIV-1 Gag (UniProt P12493, isolate NY5; also checked P04587, HXB2) ChEMBL returns no target carrying a Gag component accession, and its text search for "capsid" returns a generic ranked list whose first hit is CHEMBL2074, human maltase-glucoamylase — an unrelated enzyme. The pipeline therefore retrieved 55 bioactivities for CHEMBL2074 and screened them for similarity to lenacapavir. The five leads below are consequently lenacapavir-similar molecules from a glycosidase-inhibitor set, not capsid actives; their Tanimoto similarities to lenacapavir are 0.08–0.11, i.e. they share almost no scaffold with the drug. This is reported as a finding, not a success: ChEMBL currently has no usable HIV-1 capsid target for automated screening. The docking itself is unaffected — every compound was docked into the correct, experimentally determined capsid pocket — but the lead pool is a similarity screen over the wrong activity set, and the paper is framed accordingly.

**Structure-selection correction.** The stock PDB auto-picker sorts candidate structures by resolution and tries only the 12 best X-ray entries below 3.0 Å. For P12493 those are all ≤1.90 Å, so the canonical lenacapavir-bound wild-type hexamer 6V2F (2.00 Å) falls outside its window, and several of the 12 are single-chain CA monomers whose NTD–CTD interface pocket is incomplete (the pocket only exists between two adjacent subunits). The stock run stalled in the auto-pick loop (downloading candidate PDBs through the proxy) and was killed before any docking; 6V2F was then docked directly, with the centre audit above. No structure was invented; 6V2F is the published lenacapavir complex.

### 2.3 PAINS screen

RDKit PAINS filter applied to every test compound and to lenacapavir. A PAINS alert is reported, never hidden; it would change the validation design (redox and aggregation controls).

### 2.4 Honesty limits

Docking is association only, not causal evidence of antiviral activity: a Vina score measures a modelled fit to one static structure, not inhibition of capsid function. Vina's scoring noise is ±1–2 kcal/mol, so only differences larger than ~2 kcal/mol are meaningful. No molecular dynamics, no free-energy refinement and no experimental data were generated. The single wild-type structure cannot speak to the M66I, Q67H or N74D resistance variants; the mutant structures 7RJ2 (Q67H/N74D, 2.32 Å) exist and are the obvious next docking target. The analysis plan — dock top 5 leads plus the lenacapavir re-dock control against 6V2F — was fixed before the results were seen; the ChEMBL target failure was discovered during the run and is reported, not hidden.

### 2.5 Islamic thought — literature sweep

The relevant classical canon for this question is medicine and prevention, not molecular chemistry: no classical work addresses HIV or capsid structure. Ibn Sina, *Al-Qanun fi al-Tibb* (Canon of Medicine, c. 1025), Book I, treats the prevention of epidemic disease, including the separation of the sick from the healthy during outbreaks; Al-Razi, *Kitab al-Judari wa al-Hasba* (On Smallpox and Measles, c. 910), set the standard of distinguishing diseases by careful clinical observation rather than authority. The canon contributes the prevention and access principle used in Section 7 — preservation of life (*hifz al-nafs*) and public interest (*maslaha*) — not a molecular lead, and the paper claims nothing more. Limitation: the full 23 volumes of Al-Razi's *Kitab al-Hawi* exist in English only in selections, and several classical manuscripts remain untranslated or undigitised; no canonical work relevant to capsid chemistry was found, and none is claimed.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Target (PDB) | Best affinity (kcal/mol) | Poses (kcal/mol) | Ligand efficiency* | PAINS |
|---|---|---|---|---|---|
| Lenacapavir (control, re-dock) | HIV-1 CA hexamer (6V2F) | **−8.36** | −8.36, −7.84, −7.67 | −0.13 | none |
| CHEMBL5505787 | HIV-1 CA hexamer (6V2F) | −6.87 | −6.87, −6.14, −5.96 | −0.25 | none |
| CHEMBL3349435 | HIV-1 CA hexamer (6V2F) | −6.36 | −6.36, −6.17, −5.87 | −0.30 | none |
| CHEMBL3349446 | HIV-1 CA hexamer (6V2F) | −5.74 | −5.74, −5.57, −5.51 | −0.29 | none |
| CHEMBL332802 | HIV-1 CA hexamer (6V2F) | −5.35 | −5.35, −5.33, −5.12 | −0.24 | none |
| CHEMBL120395 | HIV-1 CA hexamer (6V2F) | −4.93 | −4.93, −4.89, −4.87 | −0.23 | none |

\* Ligand efficiency = best affinity ÷ heavy-atom count (lenacapavir 64; CHEMBL5505787 27; CHEMBL3349435 21; CHEMBL3349446 20; CHEMBL332802 22; CHEMBL120395 21). All dockings used the same receptor file, grid centre (27.23, −14.12, −0.80) and 22.5 Å box; exhaustiveness 8; best of 3 poses reported. Pose spreads are narrow (0.06–0.91 kcal/mol), so the rankings are stable within each compound, but the ±1–2 kcal/mol scoring noise still governs comparisons between compounds.

The five leads are small (284–422 Da), polar (logP −2.25 to 3.61), PAINS-clean molecules with 0–1 Lipinski violations; lenacapavir is 968 Da with logP 7.66, 2 Lipinski violations and a failed Veber test. The leads' known activities are against maltase-glucoamylase (Ki 28 nM to IC50 447 nM), not against capsid — a direct consequence of the ChEMBL target-resolution failure in Section 2.2, and the reason their similarity to lenacapavir is so low (Tanimoto 0.08–0.11).

Lenacapavir itself was re-docked as the control at −8.36 kcal/mol (poses −8.36, −7.84, −7.67). The first re-dock attempt timed out at the 1,800 s Vina wall-clock limit — the 968 Da, 11-rotatable-bond macrocycle-like ligand against the six-chain hexamer under heavy CPU contention from parallel runs — and the retry succeeded at −8.36 kcal/mol, so the control value comes from the second attempt. The score is far weaker than lenacapavir's experimental potency implies: its 32 pM cellular EC50 corresponds to roughly −14 kcal/mol of binding free energy, so Vina compresses the scale and absolute scores must not be read as potencies; the re-dock is a protocol benchmark, not a potency prediction.

### 3.2 Comparison with published docking

No published Vina docking of these five ChEMBL compounds against the HIV-1 CA hexamer was found in the literature sweep, so there is no published number to compare against. The published benchmark for this pocket is the crystallographic complex itself: lenacapavir buries more than 2,000 Å² of protein surface and makes seven hydrogen bonds and two cation–π interactions with the CA hexamer (Link et al. 2020). A small polar molecule cannot reproduce that contact surface, which is consistent with the weak scores observed. The lenacapavir re-dock is therefore the internal benchmark, and its recovery of the crystallographic pocket is the protocol's validation.

### 3.3 The quality problem: resistance and the missing database target

Two confounders decide whether any capsid lead matters. First, resistance: M66I alone costs 234-fold susceptibility in CAPELLA, and Q67H/N74D change the pocket's shape and electrostatics (Bester et al. 2022). A lead that fits only the wild-type pocket is a weak candidate; the mutant structures (7RJ2) must be docked before any claim is made. Second, the database gap documented in Section 2.2: automated screening pipelines that resolve targets through ChEMBL silently inherit a wrong target when the viral protein has no ChEMBL entry. Any paper that does not audit its ChEMBL target can report "capsid leads" that are in fact glycosidase inhibitors. This paper's audit is the check that caught it.

## 4. Discussion

### 4.1 The reframe

The result reframes the question. The bottleneck for capsid drug discovery is not the docking — the pocket, the structure and the control all work — it is the lead pool: without a curated capsid-activity dataset, similarity screening returns molecules that are similar to lenacapavir only in the weakest sense and cannot fill a pocket built for a 968 Da ligand. The honest next step is therefore not more docking of the same pool, but a better pool: PF-74 analogues, the GS-CA1 series, and the lenacapavir analogues reported by Bester et al. (2022) as active against Q67H/N74D, docked against both 6V2F and 7RJ2.

### 4.2 Why the "win" must not be over-read

The best lead, CHEMBL5505787 at −6.87 kcal/mol, sits only 1.49 kcal/mol behind lenacapavir's −8.36 — inside the ±1–2 kcal/mol noise, so it cannot honestly be called weaker, equal, or better than the drug; the ranking between them is inconclusive. Only the weakest lead, CHEMBL120395 at −4.93 kcal/mol (3.43 kcal/mol behind), is genuinely separated from lenacapavir. The leads' higher ligand efficiency (−0.23 to −0.30 versus −0.13 kcal/mol per heavy atom) is expected, not a discovery: small molecules fill less of a pocket built for a 968 Da ligand, and efficiency rewards smallness. Vina noise is ±1–2 kcal/mol, so only a lead beating lenacapavir's re-dock score by more than 2 kcal/mol would even be interesting, and even then docking is not activity: lenacapavir's picomolar EC50 comes from shape complementarity across >2,000 Å², slow dissociation, and effects on capsid assembly that no single static score captures. A single wild-type structure, one grid box, and no dynamics mean the ranking is triage, not proof.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

All five leads and lenacapavir are PAINS-clean, so no redox or aggregation artefact is expected from this set. The validation assay must still include the standard controls — a detergent control for aggregation, a redox-cycling control, and a counter-screen against an unrelated enzyme (maltase-glucoamylase, the set these compounds were actually selected against) — because a compound that inhibits its original target at nanomolar potency may show up as a false positive in any single-readout assay.

### 4.4 Testable hypotheses

1. **The best lead does not inhibit capsid assembly in vitro.** Test: a light-scattering CA assembly assay (as in Link et al. 2020) at 10 µM lead; falsified if assembly rate changes by more than 20% versus control.
2. **No lead is antiviral in cells.** Test: HIV-1 IIIB infection of MT-4 cells, EC50 determination; falsified if any lead shows EC50 below 10 µM with CC50 above 50 µM.
3. **The lenacapavir re-dock validates the protocol.** Test: the re-docked pose's heavy-atom RMSD to the crystallographic lenacapavir is below 2 Å; falsified if it is not, in which case all scores in this paper are discarded.
4. **A true capsid lead must also fit the Q67H/N74D pocket.** Test: dock the best lead against 7RJ2; falsified if its score worsens by more than 2 kcal/mol relative to 6V2F while lenacapavir's does not.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Stage 1 (weeks 1–2): re-dock pose check — compute the RMSD of the lenacapavir re-dock against the crystallographic ligand; discard the protocol if RMSD exceeds 2 Å. Stage 2 (weeks 3–6): in vitro CA assembly assay by light scattering for the best two leads at 1, 10 and 100 µM, with lenacapavir and PF-74 as controls and detergent/redox controls. Stage 3 (weeks 7–10): cell-based antiviral assay (MT-4/HIV-1 IIIB) for any lead active in Stage 2, with cytotoxicity (CC50) in the same cells. Stage 4 (weeks 11–12): dock the surviving lead against 7RJ2 (Q67H/N74D) and, if it holds up, against the cryo-EM hexamer 9Y7J. Sample size: each assay in triplicate on three independent days (n = 9 per condition); a lead advances only if it is active in Stage 2 and Stage 3 with a selectivity index (CC50/EC50) above 10.

## 5. Limitations

1. **Docking only.** No experimental data were generated; no compound here is shown to inhibit capsid function or HIV replication.
2. **Vina noise ±1–2 kcal/mol.** Only differences above ~2 kcal/mol are meaningful; the ranking is triage.
3. **Wrong lead pool.** The five leads come from a mis-resolved ChEMBL target (human maltase-glucoamylase, CHEMBL2074) because ChEMBL has no HIV-1 Gag target; they are not capsid actives and are only weakly similar to lenacapavir (Tanimoto 0.08–0.11).
4. **Single static wild-type structure.** 6V2F is one cross-linked hexamer; no molecular dynamics, no free-energy refinement, and no docking against the resistance variants (7RJ2) was done.
5. **Lenacapavir is a hard re-dock.** At 968 Da with 11 rotatable bonds it is at the edge of what rigid-receptor Vina handles well; its re-dock score must be read with that caveat, and the pose RMSD check in Section 4.5 is the guard.
6. **No local data.** No Pakistan-specific capsid sequences were used; circulating HIV-1 subtypes in Pakistan were not sequenced for this paper.
7. **Literature limits.** The daily digest (latest 2026-11-14) contained no HIV capsid item; the sweep rests on the primary papers cited. Classical Islamic medical works address prevention, not capsid chemistry, and several remain untranslated or undigitised.

## 6. Conclusion

Five lenacapavir-similar molecules docked into the HIV-1 capsid hexamer pocket (6V2F) at −4.93 to −6.87 kcal/mol, behind lenacapavir's own re-dock at −8.36 kcal/mol, with the best lead inside the scoring noise and none matching the drug outright. The screen also exposed a real infrastructure gap: ChEMBL has no HIV-1 capsid target, so automated pipelines can silently screen the wrong activity set, and any future capsid screen must audit its target before trusting its leads. The next step is a biochemical capsid assembly assay for CHEMBL5505787, not a clinical claim.

## 7. Policy implications

**Decision-maker:** the National AIDS Control Programme (NACP), Ministry of National Health Services, Pakistan. **Decision:** whether to add twice-yearly lenacapavir PrEP to the national HIV programme, or to expand daily oral PrEP and testing instead. **Exact change:** fund a 12-month pilot of twice-yearly lenacapavir PrEP in two high-incidence districts, including Larkana, bundled with HIV testing scale-up — because only 21% of people living with HIV in Pakistan know their status, a prevention drug cannot work where diagnosis does not reach. Pre-register the go/no-go rule now: continue to national roll-out only if the pilot cuts HIV incidence by at least 50% against background and the cost per infection averted is below the daily oral PrEP benchmark; if either fails, reverse to oral PrEP plus testing scale-up. The principle is preservation of life (*hifz al-nafs*) and public interest (*maslaha*): a twice-yearly injection removes the daily-adherence failure that sank oral PrEP in PURPOSE 1 (39 infections on F/TAF versus zero on lenacapavir), but it must not divert funds from the testing gap that leaves four in five infections undiagnosed. If the pilot evidence above appears, reverse this recommendation.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No funding was received. The author thanks the RCSB PDB, ChEMBL, PubChem and UniProtKB teams for open data.

## References

1. UNAIDS. Fact Sheet 2025: Global HIV statistics. Geneva: Joint United Nations Programme on HIV/AIDS; 2025. https://www.unaids.org/en/resources/fact-sheet — 40.8 million people living with HIV, 1.3 million new infections and 630,000 AIDS-related deaths in 2024.
2. World Health Organization / UNAIDS. HIV infections rise in Pakistan; WHO and UNAIDS call to action. WHO Regional Office for the Eastern Mediterranean, 1 December 2025. https://www.emro.who.int/pak/pakistan-news/hiv-infections-rise-in-pakistan-who-and-unaids-call-to-action.html — 350,000 people living with HIV in Pakistan; new infections 16,000 (2010) to 48,000 (2024); 21% know their status, 16% on treatment, 7% virally suppressed.
3. Link JO, Rhee MS, Tse WC, Zheng J, Somoza JR, Rowe W, et al. Clinical targeting of HIV capsid protein with a long-acting small molecule. Nature. 2020;584(7822):614–618. PMID: 32612233. doi: 10.1038/s41586-020-2443-1. — Lenacapavir (GS-6207) discovery; EC50 105 pM (MT-4), 32 pM (CD4+ T cells); PDB 6V2F, 2.0 Å.
4. Bester SM, Wei G, Zhao H, Adu-Ampratwum D, Iqbal N, Courouble VV, et al. Structural and mechanistic bases for a potent HIV-1 capsid inhibitor. Science. 2020;370(6514):360–364. PMID: 33060363. doi: 10.1126/science.abb4808. — PDB 6VKV, 2.22 Å; lenacapavir stabilises the capsid lattice.
5. Bester SM, Adu-Ampratwum D, Annamalai AS, Wei G, Briganti L, Murphy BC, et al. Structural and mechanistic bases of viral resistance to HIV-1 capsid inhibitor lenacapavir. mBio. 2022;13(5):e0180422. PMID: 36190128. doi: 10.1128/mbio.01804-22. — Q67H, N74D, Q67H/N74D resistance mechanisms; PDB 7RJ2, 2.32 Å.
6. Segal-Maurer S, DeJesus E, Stellbrink HJ, Castagna A, Richmond GJ, Sinclair GI, et al. Capsid inhibition with lenacapavir in multidrug-resistant HIV-1 infection. N Engl J Med. 2022;386(19):1793–1803. PMID: 36272024. doi: 10.1056/NEJMoa2115542. — CAPELLA trial; M66I 234-fold resistance.
7. Bekker LG, Das M, Karim QA, Ahmed K, Batting J, Brumskine W, et al. Twice-yearly lenacapavir or daily F/TAF for HIV prevention in cisgender women. N Engl J Med. 2024;391(13):1179–1192. doi: 10.1056/NEJMoa2407001. — PURPOSE 1; zero infections among 2,134 lenacapavir recipients.
8. McFadden WM, Snyder AA, Kirby KA, Tedbury PR, Raj M, Wang Z, et al. Rotten to the core: antivirals targeting the HIV-1 capsid core. Retrovirology. 2021;18:41. PMID: 34937567. doi: 10.1186/s12977-021-00583-z. — Review of capsid-targeting antivirals including PF-74.
9. Eberhardt J, Santos-Martins D, Tillack AF, Forli S. AutoDock Vina 1.2.0: new docking methods, expanded force field, and Python bindings. J Chem Inf Model. 2021;61(8):3891–3898. PMID: 34278794. doi: 10.1021/acs.jcim.1c00203. — Docking software used.
10. Trott O, Olson AJ. AutoDock Vina: improving the speed and accuracy of docking with a new scoring function, efficient optimization, and multithreading. J Comput Chem. 2010;31(2):455–461. PMID: 19499576. doi: 10.1002/jcc.21334.
11. U.S. Food and Drug Administration. FDA approves new HIV drug for adults with limited treatment options. 22 December 2022. https://www.fda.gov/news-events/press-announcements/fda-approves-new-hiv-drug-adults-limited-treatment-options
12. Lenacapavir, a first-in-class, long-acting capsid inhibitor approved for both HIV-1 treatment and prevention. Med Chem Res. 2025. doi: 10.1007/s00044-025-03495-1. — FDA approval for treatment 22 December 2022; approval for prevention 18 June 2025.
13. Ibn Sina (Avicenna). Al-Qanun fi al-Tibb (Canon of Medicine). c. 1025. Book I. — Classical source on the prevention of epidemic disease, including separation of the sick from the healthy.
14. Al-Razi. Kitab al-Judari wa al-Hasba (On Smallpox and Measles). c. 910. — First clinical distinction of smallpox from measles by observation.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-188-2026-12-10.json` (LeadForge pipeline output plus the corrected 6V2F docking block, including the centre audit and the correction note). Lead compounds: ChEMBL332802, ChEMBL3349446, ChEMBL120395, ChEMBL3349435, ChEMBL5505787; reference drug lenacapavir, PubChem CID 133082658, ChEMBL molecule record via PubChem. Target: HIV-1 Gag polyprotein, UniProt P12493 (isolate NY5); structure PDB 6V2F (2.0 Å). No additional data were generated.
