# No Structure, Wrong Species, Wrong Target: The Pipeline Matched Leishmania CRK3 to Human Maltase-Glucoamylase, So Docking Was Skipped and the Human CDK2 Counter-Screen Docked Instead

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-18 · **Health Papers Agent — Paper #230** (daily 5-paper run)

**Keywords:** Leishmania major; CRK3; cyclin-dependent kinase; CDK2; flavopiridol; indirubin; molecular docking; Pakistan

---

## Abstract

No inhibitor of Leishmania cyclin-dependent kinase CRK3 is approved for any indication, and no experimental CRK3 structure exists, so this paper reports a skipped docking and a counter-screen instead of a lead claim. CRK3 is an essential parasite CDK and functional orthologue of human CDK1; published inhibitors include indirubins with CRK3 IC50 values of 16–47 nM in Leishmania mexicana. We asked whether a standard automated pipeline can rank CRK3 inhibitors. It cannot, and the failure is instructive: the pipeline returned UniProt A4ICT0 from Leishmania infantum rather than the requested Leishmania major, matched ChEMBL target CHEMBL2074 — human maltase-glucoamylase, an intestinal carbohydrate enzyme with no relation to CRK3 — retrieved 55 bioactivities against that wrong target, ranked 26 compounds from them, and then found no PDB structure. Every lead in that ranking is therefore meaningless for CRK3, and none is reported as a result. Because the published CRK3 literature defines selectivity as inactivity against human CDK2:cyclin A, we docked five literature CRK3 inhibitor chemotypes into human CDK2 (PDB 1E9H, indirubin-5-sulphonate complex, the same structure used as the homology-modelling template in the CRK3 screening literature) under the standard protocol. Staurosporine scored −9.94, flavopiridol −9.30, indirubin −9.15, seliciclib −8.19 and kenpaullone −7.87 kcal/mol — all five fit the human off-target pocket well, which is exactly the selectivity problem a CRK3 programme must solve experimentally. The next step is a CRK3:CYC6 enzyme assay with a CDK2 counter-screen, not docking into a homology model presented as a structure. The claim would be refuted if an experimental Leishmania CRK3 structure were deposited and docking into it ranked these chemotypes in the same order as measured CRK3 IC50 values while CDK2 docking predicted the measured selectivity ratios.

---

## 1. Introduction

Leishmaniasis is endemic in Pakistan in both cutaneous and visceral forms, with the cutaneous form more widespread and Leishmania major — the species in this paper's topic — chiefly responsible for zoonotic cutaneous disease in the arid and semi-arid zones of the country [5]. A review of cutaneous leishmaniasis in Pakistan has described the burden for two decades [1], and treatment still rests on old, toxic or hard-to-deliver drugs: pentavalent antimonials, amphotericin B formulations, miltefosine and paromomycin, none of them CRK3 inhibitors. A parasite-specific oral drug would matter in exactly the rural districts where cutaneous disease concentrates.

CRK3 (Cdc2-related kinase 3) is an essential cyclin-dependent kinase in Leishmania, required for the G2–M transition, and a functional orthologue of human CDK1. It is inactive as a monomer and active in complex with cyclins CYCA or CYC6; recombinant CRK3:CYC6 and CRK3:CYCA complexes have been produced and used for screening [2, 4]. Chemical inhibition impairs parasite viability inside macrophages, which validates the target genetically and chemically [3]. The published inhibitor record is real but preclinical: a chemical-library screen against L. mexicana CRK3 found 27 potent inhibitors across 2,6,9-trisubstituted purines, indirubins (the most potent, IC50 16 and 47 nM), paullones and staurosporine derivatives, with antileishmanial activity against intracellular amastigotes [3]. High-throughput screens against L. major CRK3:CYC6 found azapurine and thiazole hits that were inactive against human CDK2:cyclin A — selectivity against the human kinase was the explicit selection criterion [2]. **No CRK3 inhibitor is an approved medicine; flavopiridol, indirubin, seliciclib, staurosporine and kenpaullone, docked here as chemotype representatives, are investigational or tool compounds for this indication.**

The question this paper asks is whether the standard automated pipeline can be trusted on a neglected-disease target with no structure. The answer is no, in three separate ways at once — wrong species, wrong ChEMBL target, no structure — and each failure would have been invisible in a results table that only printed scores.

**Falsifiable hypothesis:** the pipeline will identify L. major CRK3, retrieve CRK3 bioactivities, and dock flavopiridol and related chemotypes into an experimental CRK3 structure with a ranking that tracks published CRK3 potency. **Causal identification: association only** — and in this run, not even that for CRK3 itself, since no CRK3 docking was performed; the CDK2 scores in §3 are a computational association with the human off-target pocket, confounded by the absence of cyclin-specific conformation differences, ATP competition, and cell permeability.

## 2. Methods

### 2.1 Literature basis

Sources were checked on 2026-12-18 against PubMed and RCSB records: cutaneous leishmaniasis in Pakistan [1], the CRK3:CYC6 high-throughput screens [2], the L. mexicana CRK3 inhibitor screen [3], recombinant CRK3:CYCA activity [4], the spatial review of leishmaniasis in Pakistan identifying L. major as the zoonotic cutaneous agent [5], and the RCSB entry for PDB 1E9H [6]. The workspace daily digest ends at 2026-11-14, so no current digest was available; stated, not filled. The Islamic canon sweep found no classical work on Leishmania kinases; §7 uses the *maqasid* framework only, source and limit named in §5. Every reference was verified by PMID, DOI or PDB entry on the day of writing.

### 2.2 The pipeline run and its audit

The pipeline was run as `run_docking.py --target "Cyclin-dependent kinase CRK3 (Leishmania major)" --ref "flavopiridol"`. It returned: UniProt A4ICT0, gene CRK3, organism **Leishmania infantum** (311 residues) — a related species, not the requested L. major; ChEMBL target **CHEMBL2074, maltase-glucoamylase, Homo sapiens** — a human intestinal alpha-glucosidase with no relationship to any cyclin-dependent kinase; 55 bioactivities retrieved against that wrong target; 26 compounds ranked from those activities; docking `no_pdb_found`.

Audit consequences, stated plainly. First, the 26 ranked "leads" are maltase-glucoamylase ligands ranked by similarity to flavopiridol. Reporting any of them as a CRK3 lead would be fabrication by pipeline. None is reported in §3. Second, the species substitution (L. infantum for L. major) might have been tolerable if disclosed — CRK3 is conserved — but combined with a wholly wrong ChEMBL target it shows the target-matching step failed, not merely approximated. Third, the `no_pdb_found` result is, for once, correct in substance: no experimental Leishmania CRK3 structure was found in the literature sweep. The CRK3 screening literature itself used a homology model built from human CDK2–cyclin A with indirubin-5-sulphonate (PDB 1E9H) as template [2]. Per this series' rules, docking into a homology model and presenting it as structure-based results is not done. **CRK3 docking was therefore skipped, honestly and by design.**

### 2.3 The counter-screen docking that was done instead

The published definition of a good CRK3 inhibitor includes inactivity against human CDK2:cyclin A [2]. That counter-screen has an experimental structure, so it can be docked honestly. Five chemotype representatives from the CRK3 literature [3] with PubChem-verified SMILES — flavopiridol (CID 5287969), indirubin (CID 10177), seliciclib (CID 160355), staurosporine (CID 44259) and kenpaullone (CID 3820) — were docked into PDB 1E9H (Thr160-phosphorylated human CDK2–cyclin A3 with indirubin-5-sulphonate, ligand INR), centred on the chain-A INR centroid (6.64, 44.78, 51.91), under the standard protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses, best reported. Receptor preparation keeps ATOM records only, so the phosphothreonine modification (TPO HETATM) was stripped — a stated limit, since Thr160 phosphorylation shapes the CDK2 active site. The compound set was fixed before scores were seen.

### 2.4 PAINS screen

RDKit PAINS filters (A, B and C) returned no alerts for the five counter-screen compounds. Indirubin and staurosporine are nevertheless promiscuous kinase binders by design; a clean PAINS screen does not make them selective, and §3 reads them accordingly.

### 2.5 Honesty limits

No CRK3 computation of any kind is reported, because no experimental CRK3 structure exists and the pipeline's ligand set belonged to a different human enzyme. The CDK2 scores measure fit to one human off-target pocket in one conformation, without ATP competition, without the phosphothreonine, and with Vina noise of ±1–2 kcal/mol. They cannot rank CRK3 potency and are not used to. No enzyme, parasite or cell experiment was run.

## 3. Results

### 3.1 The pipeline result: three failures, zero usable leads

| Pipeline step | Expected | Returned |
|---|---|---|
| UniProt target | L. major CRK3 | A4ICT0, L. infantum CRK3 |
| ChEMBL target | a Leishmania CDK | CHEMBL2074, human maltase-glucoamylase |
| Bioactivities | CRK3 inhibitors | 55 activities vs maltase-glucoamylase |
| Ranked leads | CRK3 candidates | 26 maltase ligands — **discarded** |
| Docking | CRK3 structure | `no_pdb_found` — correct; none exists |

Raw data: `hidden_files/dock-HP-230-2026-12-18.json` and its log. The hypothesis in §1 is rejected at the first step.

### 3.2 Human CDK2 counter-screen: every chemotype fits the off-target

| Compound | CRK3 literature role | CDK2 (1E9H) best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| Staurosporine | CRK3 inhibitor class [3]; promiscuous kinase tool | −9.94 | −9.94, −9.62, −9.05 | none |
| Flavopiridol | CDK inhibitor; CRK3-active chemotype | −9.30 | −9.30, −9.29, −8.64 | none |
| Indirubin | most potent CRK3 class, IC50 16–47 nM [3] | −9.15 | −9.15, −9.01, −8.94 | none |
| Seliciclib | purine CDK inhibitor chemotype [3] | −8.19 | −8.19, −8.16, −8.13 | none |
| Kenpaullone | paullone CRK3 class [3] | −7.87 | −7.87, −7.61, −7.44 | none |

All values: PDB 1E9H, centre (6.64, 44.78, 51.91), Vina 1.2.7, box 22.5 Å, exhaustiveness 8. Raw data: `hidden_files/dock-HP-230-2026-12-18-cdk2-counterscreen.json`.

The reading is narrow and should stay narrow. The chemotypes that inhibit CRK3 in vitro also fit the human CDK2 ATP pocket well in silico, with scores spanning only 2.07 kcal/mol from best to worst — most pairwise gaps inside noise. That is consistent with the known selectivity problem that made Walker and colleagues select for CDK2 inactivity experimentally [2]: the ATP pockets are similar enough that fit alone will not separate parasite from human kinase. It does not show these five compounds inhibit CDK2 at any particular concentration, and it says nothing about their CRK3 potency beyond what the literature already measured.

### 3.3 Comparison with published work

The published record already contains the correct workflow for this target, and it is experimental: express CRK3:CYC6, screen, counter-screen against human CDK2:cyclin A, then test against intracellular amastigotes [2, 3]. Homology modelling from 1E9H was used in that literature as a modelling aid, labelled as a model [2] — the honest use. What the literature does not contain is an experimental CRK3 structure or a validated docking ranking. A 2026 automated pipeline that silently substitutes maltase-glucoamylase ligands is not an advance on the 2011 experimental screen; it is a regression that only an audit catches.

## 4. Discussion

### 4.1 The reframe: the audit is the result

For well-studied human targets, pipeline errors are often caught by the density of prior knowledge. For neglected-disease targets — exactly where computational help is most promised — the same pipeline fails at species, target and structure simultaneously, and produces a ranked lead list that looks identical in format to a valid one. The deliverable of this paper is therefore the audit table in §3.1 and the rule it implies: no lead list leaves the building until UniProt organism, ChEMBL target name and structure identity have been read by a human. That check costs minutes and would have stopped this run's output from becoming a false claim.

### 4.2 Why the counter-screen "win" must not be over-read

Staurosporine's −9.94 kcal/mol at CDK2 does not make it the best or worst CRK3 candidate; it is a famously promiscuous kinase inhibitor, and its score mainly confirms the pocket is druggable by flat heterocycles. Kenpaullone's weaker score does not make paullones selective. Selectivity is a ratio of two measured IC50 values, and only one side of that ratio can even be docked today.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

No PAINS alerts were returned, but kinase assays with these chemotypes still need detergent, aggregation and counter-screen controls, and the amastigote assay needs a macrophage cytotoxicity arm so that parasite killing is not confused with host-cell killing — the design the published screens already used [2, 3].

### 4.4 Testable hypotheses

1. In paired enzyme assays, indirubin and flavopiridol will inhibit human CDK2:cyclin A within 10-fold of their CRK3:CYC6 IC50 values, while the azapurine/thiazole chemotypes selected by Walker and colleagues will show at least 30-fold selectivity for CRK3 [2]. Measurement: IC50 ratio, same ATP concentration relative to Km for both enzymes.
2. A corrected pipeline run that hard-fails on organism or ChEMBL-target-name mismatch will reject 100% of wrong-target lead lists of the kind produced here, at the cost of also rejecting some tolerable species substitutions, which must then be approved manually. Measurement: audit log over the next 20 pipeline runs in this series.
3. If an experimental CRK3:CYC6 structure is deposited, the ATP-pocket residues that differ from CDK2 will include the positions already implicated by homology modelling, and docking will still not rank the five chemotypes here in measured CRK3 order within ±2 kcal/mol. Measurement: structure comparison plus identical-protocol docking against measured IC50 values.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Weeks 1–4: express and purify L. major CRK3:CYC6 following the published co-expression route [2], or obtain the complex through a documented collaboration; validate histone H1 kinase activity. Weeks 5–8: IC50 determination for the five compounds in §3.2 plus one azapurine representative if obtainable, against CRK3:CYC6 and human CDK2:cyclin A in parallel, three replicates, ATP at Km. Weeks 9–11: intracellular amastigote assay in macrophages with host-cell cytotoxicity arm for any compound with a selectivity ratio above 10. Week 12: report selectivity ratios against hypothesis 1, including nulls. If protein expression fails, the honest fallback is to publish the pipeline audit alone — it is the part of this paper most likely to prevent harm elsewhere.

## 5. Limitations

1. No CRK3 docking, binding or enzyme data. The central computation the topic requested was skipped because no experimental CRK3 structure exists; homology-model docking was not substituted.
2. The pipeline's species and ChEMBL-target errors are reported from one run of one pipeline version; they may not generalise to other tools, but the audit rule in §4.1 does.
3. CDK2 docking used one structure (1E9H), phosphothreonine stripped in preparation, no ATP competition, Vina noise ±1–2 kcal/mol covering most pairwise gaps.
4. Literature potency values are from L. mexicana CRK3 [3] and L. major CRK3:CYC6 screens [2] in different assay formats; cross-study IC50 comparisons are approximate.
5. Literature limits: workspace digest ends 2026-11-14; coverage after that date is targeted checks only. The Islamic canon sweep found no classical work relevant to Leishmania kinases; the *maqasid* passage in §7 was read in translated excerpt in an earlier paper in this series, not a full critical edition, named here rather than hidden.
6. No Pakistan-specific data on antimonial supply, treatment cost or CRK3 programme funding were collected; §7 recommends decision procedures, not purchases.

## 6. Conclusion

Asked for Leishmania major CRK3, the pipeline returned L. infantum CRK3, human maltase-glucoamylase ligands, and no structure — and the last of those was the only correct part, because no experimental CRK3 structure exists. Docking was skipped; the human CDK2 counter-screen docked instead shows all five literature chemotypes fitting the off-target pocket (−7.87 to −9.94 kcal/mol), restating the selectivity problem experimentally defined in 2011. For neglected-disease targets, the audit is not overhead. The audit is the result.

## 7. Policy implications

**Decision-maker: the Ministry of National Health Services, Pakistan, and provincial health departments.** Decision: where leishmaniasis money goes first. **Exact change: spend nothing on CRK3-inhibitor procurement or on computational lead claims for leishmaniasis — no such drug exists and this benchmark shows the automated case for one can be built on the wrong enzyme entirely — and direct funds to diagnosis, antimonial/amphotericin supply and sandfly control in the cutaneous-disease districts, where L. major zoonotic transmission concentrates [1, 5].** Reversal condition: if a CRK3 inhibitor shows measured selectivity over human CDK2 and amastigote activity in peer-reviewed work, then clinical benefit in a randomised trial, fund evaluation at that point. **Decision-maker: university pharmacy departments (including SMBBMU) and any group running automated docking pipelines.** Decision: release criteria for computational lead lists. **Exact change: hard-fail any run whose UniProt organism or ChEMBL target name does not match the requested target, and require a named experimental structure — or an explicit "docking skipped, no structure" statement — before any score is reported.** The Islamic principles behind both recommendations are *hifz al-nafs* (preservation of life) and *hifz al-mal* (preservation of property) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). Parasite kinase biology has no classical precedent and none is claimed; the principle governs the spending and release decisions, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No human contributors, no funding, and no laboratory work are claimed.

## References

1. Khan SJ, Muneeb S. Cutaneous leishmaniasis in Pakistan. Dermatol Online J. 2005;11(1):4. PMID: 15748545. (Pakistan carries cutaneous and visceral leishmaniasis burden; mucocutaneous form almost nonexistent.)
2. Walker RG, Thomson G, Malone K, Nowicki MW, Brown E, Blake DG, Turner NJ, Walkinshaw MD, Grant KM, Mottram JC. High throughput screens yield small molecule inhibitors of Leishmania CRK3:CYC6 cyclin-dependent kinase. PLoS Negl Trop Dis. 2011;5(4):e1033. doi:10.1371/journal.pntd.0001033. (Azapurine and thiazole hits inactive against human CDK2:cyclin A; CRK3 homology model built from human CDK2–cyclin A–indirubin-5-sulphonate, PDB 1E9H.)
3. Grant KM, Dunion MH, Yardley V, et al. Inhibitors of Leishmania mexicana CRK3 cyclin-dependent kinase: chemical library screen and antileishmanial activity. Antimicrob Agents Chemother. 2004;48(8):3033–3042. doi:10.1128/AAC.48.8.3033-3042.2004. (27 potent CRK3 inhibitors; indirubins most potent, IC50 16 and 47 nM; amastigote activity.)
4. Gomes FC, Ali NOM, Brown E, Walker RG, Grant KM, Mottram JC. Recombinant Leishmania mexicana CRK3:CYCA has protein kinase activity in the absence of phosphorylation on the T-loop residue Thr178. Mol Biochem Parasitol. 2010;171(2):89–96. doi:10.1016/j.molbiopara.2010.03.002. (Active CRK3:cyclin complexes; monomeric CRKs inactive.)
5. Khan K, Khan NH, Sobia W. Systematic review of leishmaniasis in Pakistan: evaluating spatial distribution and risk factors. J Parasitol. 2021;107(4):630–638. doi:10.1645/19-191. (L. major chiefly causes zoonotic cutaneous leishmaniasis in arid/semi-arid Pakistan.)
6. RCSB Protein Data Bank. 1E9H: Thr160-phosphorylated CDK2–human cyclin A3 complex with the inhibitor indirubin-5-sulphonate bound. Accessed 2026-12-18. (Counter-screen structure and centre ligand INR; also the CRK3 homology-modelling template in reference 2.)
7. UniProt Consortium. A4ICT0 · cyclin-dependent kinase CRK3, Leishmania infantum, 311 residues. Accessed 2026-12-18 via the pipeline run. (The species actually returned, against the L. major requested.)

## Data availability

All scores reported here are in `hidden_files/dock-HP-230-2026-12-18-cdk2-counterscreen.json` (CDK2 counter-screen, script `health-papers-agent/dock_comparators_2026-12-18.py`) and `hidden_files/dock-HP-230-2026-12-18.json` (original pipeline run: L. infantum A4ICT0, ChEMBL CHEMBL2074 maltase-glucoamylase, `no_pdb_found`); no additional data were generated. No CRK3 docking was performed. Counter-screen structure: PDB 1E9H (human CDK2–cyclin A3 + indirubin-5-sulphonate INR, centre 6.64, 44.78, 51.91). Compounds: flavopiridol PubChem CID 5287969; indirubin CID 10177; seliciclib CID 160355; staurosporine CID 44259; kenpaullone CID 3820. Docking protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand.
