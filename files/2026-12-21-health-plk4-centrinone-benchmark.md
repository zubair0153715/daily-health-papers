# An Aurora A Drug Scores Within 0.30 kcal/mol of Centrinone at Human PLK4 (3COK): A Centre-Audited Vina Benchmark That Cannot See the Selectivity Centrinone Was Built For

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-21 · **Health Papers Agent — Paper #241** (daily 5-paper run)

**Keywords:** PLK4; centrinone; CFI-400945; alisertib; tozasertib; centriole; centrosome; molecular docking; Pakistan

---

## Abstract

Polo-like kinase 4 (PLK4) initiates centriole duplication, and its inhibitors are investigational: centrinone is a research tool (Ki 0.16 nmol/L, not a medicine) and CFI-400945 is a clinical-stage oral PLK4 inhibitor with a 2% response rate in unselected phase 1 solid tumours. We asked whether a standard automated docking pipeline can benchmark PLK4 ligands against centrinone. The pipeline was correct on identity: human PLK4 (UniProt O00444), ChEMBL target CHEMBL3788 verified live as human PLK4, and PDB 3COK, the human PLK4 kinase domain (residues 2–275, 2.25 Å) with the ATP analogue ANP bound, grid centre on the chain-B ANP centroid. A benchmark at the identical centre and protocol docked centrinone (−9.46 kcal/mol), CFI-400945 free base (−9.34), five pipeline leads (−8.30 to −9.63), tozasertib (−8.99), the pan-Aurora template centrinone was derived from, and alisertib (−9.16), an Aurora A-selective inhibitor included as a selectivity control. Alisertib scored only 0.30 kcal/mol behind centrinone — inside Vina noise of ±1–2 kcal/mol, but exactly the wrong direction for a selectivity claim, since centrinone was optimised for roughly 1,000-fold preference for PLK4 over Aurora kinases. Docking at one PLK4 structure therefore cannot rank PLK4 selectivity. The next step is a PLK4/Aurora A/Aurora B enzyme panel, not a larger screen. The claim would be refuted if a single-format panel showed alisertib inhibiting PLK4 within 10-fold of centrinone, or CHEMBL5185001 inhibiting PLK4 below 1 nmol/L with 100-fold selectivity over Aurora A, or CFI-400945 meeting a prespecified phase 2/3 primary endpoint in an unselected population.

---

## 1. Introduction

Cancer is a large and growing burden in Pakistan. The International Agency for Research on Cancer's GLOBOCAN 2024 fact sheet estimates 190,308 new cancer cases and 119,742 cancer deaths in Pakistan in 2024, with breast cancer the commonest cancer overall (43,721 new cases) [1]. These are modelled estimates, not a complete count from a unified national registry, and they are stated here as such. No Pakistan-specific data on PLK4-inhibitor access, pricing or trial availability were found in this sweep; that gap is named, not filled.

Polo-like kinase 4 (PLK4) is the serine/threonine kinase that initiates centriole duplication. Centrioles build centrosomes, the major microtubule-organising centres of animal cells, and extra centrosomes are a common feature of cancer cells [2]. PLK4 was identified as a therapeutic target by combining RNAi screening with gene-expression analysis in human breast cancers and cell lines [3]. That biology makes PLK4 attractive and dangerous in the same way: a drug must inhibit PLK4 in tumour cells without simply poisoning every dividing normal cell, and it must do so selectively over the related Aurora kinases that also control mitosis.

Two compounds define the field, and their status must be stated plainly. **Centrinone is a research tool, not an approved medicine.** Wong and colleagues derived it from the pan-Aurora inhibitor VX-680 (tozasertib), introducing a methoxy substituent aimed at PLK4's rare hinge-region methionine (Met91); centrinone has an in-vitro Ki of 0.16 nmol/L for PLK4, depletes centrosomes at 100 nmol/L, and revealed that centrosome loss irreversibly arrests normal cells in a p53-dependent, senescence-like G1 state while cancer cell lines can keep proliferating [2]. **CFI-400945 is investigational and not approved.** It is a potent, selective, orally active PLK4 inhibitor (reported Ki 0.26 nmol/L, IC50 2.8 nmol/L, with Aurora B inhibition at 98 nmol/L) that showed xenograft activity [3, 4]. In its first-in-human phase 1 trial in advanced solid tumours, 52 patients were treated, the recommended phase 2 dose was 64 mg/day, neutropenia was the common high-grade toxicity (19% at ≥64 mg), and efficacy without biomarker pre-selection was low: one partial response and two cases of stable disease for at least six months, an objective response rate of 2% [5]. The live clinical question for PLK4 is therefore patient selection and selectivity, not whether a molecule can fit the ATP pocket.

**Falsifiable hypothesis:** at the human PLK4 ATP site, Vina will score centrinone and CFI-400945 at least 1 kcal/mol better than alisertib, an Aurora A-selective inhibitor (Aurora A IC50 1.2 nmol/L, more than 200-fold selective over Aurora B in cells [6]) with no intended PLK4 activity, separating PLK4 inhibitors from a selectivity control. **Causal identification: association only** — docking scores are a computational association with one static PLK4 kinase-domain structure, not a causal claim about PLK4 selectivity in cells, antitumour efficacy or toxicity, and the comparison is confounded by ligand size, by the stripped crystallographic waters and ANP, and by everything the phase 1 record above already settled about unselected use.

## 2. Methods

### 2.1 Literature basis

Sources were checked on 2026-12-21 against PubMed, PMC, RCSB, ChEMBL and PubChem records: the GLOBOCAN 2024 Pakistan fact sheet [1], the centrinone discovery paper [2], the CFI-400945 characterisation and discovery papers [3, 4], its phase 1 trial [5], and the alisertib characterisation [6]. The workspace daily digest ends at 2026-11-14, so no current digest was available; stated, not filled. The Islamic canon sweep found no classical work on centriole biology or kinase pharmacology; §7 uses the *maqasid* framework only, source and limit named in §5. Every reference was verified by PMID, DOI, PDB entry or registry record on the day of writing.

### 2.2 Molecular docking — the pipeline run and its audit

The pipeline was run as `run_docking.py --target "Polo-like kinase 4 (PLK4)" --ref "centrinone"`. It identified human PLK4 (UniProt O00444, gene PLK4, *Homo sapiens*, 970 residues), retrieved 48 bioactivities, ranked 26 compounds, and docked the top five plus centrinone into auto-picked PDB 3COK. Docking used AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand, best reported — the series protocol. (The pipeline's step-7 label said "skipped" while the docking object was populated with six compounds; a logging quirk only, reported here so the raw JSON is not misread.)

Audit found the target chain correct. The queried ChEMBL target CHEMBL3788 was verified live on 2026-12-21 as serine/threonine-protein kinase PLK4, *Homo sapiens*, single protein component with accession O00444 — matching the identified protein exactly. PDB 3COK is genuinely human PLK4: the kinase domain, residues 2–275, chains A and B (DBREF O00444, PLK4_HUMAN), X-ray at 2.25 Å, with ANP (phosphoaminophosphonic acid–adenylate ester, an ATP analogue) bound in both chains. The grid centre (8.80, 60.80, 0.57) is the centroid of the chain-B ANP (31 atoms), recomputed from the PDB file for this paper; the chain-A ANP centroid is (35.66, 60.93, 30.86), a different copy of the same site. Two structure caveats apply: 3COK is the isolated kinase domain, without the C-terminal polo-box domains that localise PLK4 to centrioles and regulate its abundance, so nothing here speaks to centriolar targeting; and receptor preparation keeps ATOM records only, stripping ANP, sulfates and waters, so every score is a dry-pocket approximation. A centrinone co-crystal structure does exist — 4YUR, PLK4 kinase domain bound to centrinone at 2.65 Å, from Wong and colleagues [2] — and was not used, so the benchmark scores stay directly comparable with the pipeline run; the alternative is named here rather than silently substituted.

The pipeline ranking also behaved better than in some earlier papers in this series: ranks 1–7 were diverse ChEMBL actives (similarity 0.24–0.33 to centrinone), centrinone itself ranked 8th as the query, and a centrinone duplicate record (CHEMBL5185225, similarity 1.0) sat at rank 9. The top five are therefore a genuine, if convenience-sampled, lead set rather than near-duplicates of the query.

### 2.3 Molecular docking — benchmark run

The benchmark run (`dock_benchmark_2026-12-21.py`) docked nine compounds at the identical 3COK centre under the identical protocol, the set fixed before scores were seen: the five pipeline leads (CHEMBL5185001, CHEMBL5209160, CHEMBL5185324, CHEMBL5194020, CHEMBL5200865; SMILES from the ChEMBL activity records); centrinone (PubChem CID 91801159, query); and three named comparators with PubChem-verified SMILES — CFI-400945 (CID 91754527, whose PubChem record is the fumarate salt; the free-base fragment was docked and that substitution is disclosed wherever the score is used), tozasertib/VX-680 (CID 5494449, the pan-Aurora template centrinone was derived from [2]) and alisertib/MLN8237 (CID 24771867, Aurora A-selective, the selectivity control [6]).

### 2.4 PAINS screen

RDKit PAINS filters (A, B and C) returned no alerts for any of the nine compounds. Centrinone, CFI-400945 free base and alisertib each carry two Lipinski violations (molecular weight above 500 and, for the latter two, logP above 5); the five leads and tozasertib carry none.

### 2.5 Honesty limits

Docking is not binding, binding PLK4 is not selective PLK4 inhibition in a cell, and selective PLK4 inhibition is not yet an approved medicine — centrinone is a tool compound [2] and CFI-400945's unselected phase 1 response rate was 2% [5]. Vina noise is ±1–2 kcal/mol. One kinase-domain structure was used; the polo-box domains, centriolar localisation, PLK4 autoregulation by trans-autophosphorylation and degradation, ATP competition at millimolar cellular ATP, and the water network are absent. The recorded ChEMBL activities behind the five leads were not re-verified for assay format and no claim rests on them; they are identified by ChEMBL ID only. No enzyme, cellular or animal experiment was run.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Role | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| CHEMBL5185001 | pipeline lead rank 1 (similarity 0.33) | −9.63 | −9.63, −9.46, −9.01 | none |
| Centrinone | research-tool PLK4 inhibitor, Ki 0.16 nmol/L [2]; query | −9.46 | −9.46, −9.05, −8.82 | none |
| CFI-400945 (free base) | clinical-stage PLK4 inhibitor, not approved [3, 5] | −9.34 | −9.34, −9.04, −9.04 | none |
| Alisertib (MLN8237) | Aurora A-selective inhibitor; selectivity control [6] | −9.16 | −9.16, −8.95, −8.62 | none |
| Tozasertib (VX-680) | pan-Aurora inhibitor; centrinone's template [2] | −8.99 | −8.99, −8.88, −8.59 | none |
| CHEMBL5209160 | pipeline lead rank 2 (similarity 0.27) | −8.52 | −8.52, −8.26, −8.11 | none |
| CHEMBL5200865 | pipeline lead rank 5 (similarity 0.24) | −8.40 | −8.40, −8.10, −8.01 | none |
| CHEMBL5194020 | pipeline lead rank 4 (similarity 0.26) | −8.39 | −8.39, −8.38, −8.09 | none |
| CHEMBL5185324 | pipeline lead rank 3 (similarity 0.28) | −8.30 | −8.30, −8.01, −7.92 | none |

All values: PDB 3COK (human PLK4 kinase domain residues 2–275 + ANP, 2.25 Å), centre (8.80, 60.80, 0.57) on chain-B ANP, Vina 1.2.7, box 22.5 Å, exhaustiveness 8. Raw data: `hidden_files/dock-HP-241-2026-12-21-CORRECTED.json`. The pipeline run is preserved in `hidden_files/dock-HP-241-2026-12-21.json` and agrees closely: CHEMBL5185001 −9.64, centrinone −9.40, and the other four leads −8.29 to −8.46 kcal/mol — a reproducibility wobble of at most 0.06 kcal/mol, well inside noise.

### 3.2 A failed hypothesis, and what the table actually shows

The hypothesis fails, in the instructive direction. Centrinone does not outscore the selectivity control by 1 kcal/mol; alisertib, a drug built to inhibit Aurora A and not PLK4 [6], scores −9.16 against centrinone's −9.46, a gap of 0.30 kcal/mol. That gap is far inside Vina's ±1–2 kcal/mol noise, so the honest statement is not "alisertib binds PLK4 almost as well as centrinone" — the pharmacology says centrinone was optimised from a pan-Aurora template to roughly 1,000-fold PLK4 preference, with Aurora A and B Ki values in the hundreds of nmol/L against 0.16 nmol/L for PLK4 [2] — but "this docking protocol cannot separate a sub-nanomolar PLK4 tool from an Aurora A drug". A benchmark that cannot pass its own negative control cannot rank leads for selectivity, which is the property that distinguishes centrinone and CFI-400945 from the Aurora inhibitors they were designed to avoid.

Two more rows make the same point. Tozasertib, the pan-Aurora starting point whose PLK4 activity was a side effect to be engineered away [2], scores −8.99, within 0.47 kcal/mol of centrinone: the score axis does not register the medicinal chemistry that turned a dirty Aurora drug into a clean PLK4 tool. And CHEMBL5185001, a 440-Da lead with no verified activity in this sweep, outscores both centrinone (−9.63 versus −9.46) and CFI-400945 (−9.34) — pocket-fit trivia until an enzyme panel says otherwise, given the alisertib row directly beneath them. The remaining four leads (−8.30 to −8.52) trail the named drugs by about 1 kcal/mol, directionally sensible but still inside noise of tozasertib.

What did work should also be recorded. Target identification, ChEMBL matching, structure choice and centre placement were all correct and reproducible, and the ranking surfaced diverse leads instead of query duplicates. After wrong-target runs elsewhere in this series, a correct-target run whose failure mode is subtler — a selectivity-blind score — is progress of a specific, limited kind.

### 3.3 Comparison with published work

No published Vina table for this exact set at 3COK was found in the sweep, so no numerical cross-check is claimed. The published structural record is consistent with centrinone occupying this pocket: the PLK4–centrinone co-crystal 4YUR (2.65 Å) shows the aminopyrazole hinge binding and the 5-methoxy group packing against the hinge methionine Met91 that the design targeted [2]. What the published record adds, and docking cannot, is the spectrum: centrinone's PLK4-over-Aurora selectivity [2], CFI-400945's Aurora B activity at 98 nmol/L against a PLK4 IC50 of 2.8 nmol/L [3], and alisertib's greater-than-200-fold Aurora A-over-B cellular selectivity [6]. That spectrum, not pocket fit, is what a PLK4 programme lives or dies on — and the phase 1 record shows even a selective compound gives a 2% response rate without biomarker selection [5].

## 4. Discussion

### 4.1 The reframe: the negative control is the result

Read as drug discovery, this benchmark says little: one lead and two known PLK4 inhibitors fit the PLK4 pocket well, inside noise, for a target whose clinical compound already exists [3, 5]. Read as methods, it says something usable. A docking benchmark for a selectivity-driven programme must include a selectivity control — a compound that should score badly — and must report it when it does not. Here alisertib scored fourth of nine, ahead of centrinone's own template and four of five leads. Any pipeline that had docked only PLK4 actives would have produced a clean, confident, meaningless table. The fix is mechanical: require one named negative/selectivity control per benchmark, and state the ChEMBL target ID, its UniProt accession and the grid-centre ligand in every manuscript so the audit done here takes minutes, not a day.

### 4.2 Why the "win" must not be over-read

CHEMBL5185001 at −9.63 kcal/mol is not a lead. It is 0.17 kcal/mol ahead of centrinone, a tool compound that has never been a medicine, and 0.47 kcal/mol ahead of alisertib, which is not a PLK4 drug at all. Its recorded ChEMBL activity was not verified for assay format in this sweep. Docking is triage, not proof — and for PLK4, the triage questions that matter (selective over Aurora A/B and PLK1–3, active against centriole duplication in cells, tolerable to normal dividing tissue, useful in a biomarker-defined population) are ones this protocol cannot even pose, because it docks one kinase domain, without polo-box domains, without ATP competition and without cells. Centrinone's own lesson cuts both ways: normal cells arrest irreversibly when centrosomes are lost, while cancer lines keep dividing [2] — a therapeutic window that no docking score can see.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

No PAINS alerts were returned, but a PLK4 enzyme assay still needs aggregation and fluorescence-interference controls, and — decisively — a counter-screen panel across Aurora A, Aurora B and PLK1 in the same format, because selectivity is the claim. The history here is the warning: tozasertib's PLK4 activity hid inside a pan-Aurora profile until Wong and colleagues engineered it out [2], and CFI-400945 retains Aurora B activity only ~35-fold above its PLK4 IC50 [3]. A single-kinase IC50 for any compound in §3.1 would repeat that mistake in miniature.

### 4.4 Testable hypotheses

1. In a single-format enzyme panel (PLK4, Aurora A, Aurora B, PLK1), alisertib will inhibit PLK4 at least 100-fold more weakly than centrinone, confirming that its −9.16 docking score was pocket-fit noise with no pharmacology behind it. Measurement: IC50, one format, three replicates.
2. CHEMBL5185001 will not reproduce as a sub-nanomolar, selective PLK4 inhibitor; its measured PLK4 IC50 will be at least 10-fold weaker than centrinone's Ki and its Aurora A selectivity under 100-fold. Measurement: independent IC50 determination across the panel.
3. Tozasertib's measured PLK4 potency will sit between centrinone's and alisertib's, confirming that the docking order (centrinone −9.46, alisertib −9.16, tozasertib −8.99) does not track the measured selectivity order. Measurement: same panel, same format.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Weeks 1–2: implement a mandatory selectivity-control slot in the pipeline and re-run this case plus HP-236 (CDK2) as regression tests. Weeks 3–6: establish PLK4 and counter-screen enzyme assays (commercial recombinant kinases if budget allows, otherwise a documented collaboration), validated with centrinone and alisertib controls. Weeks 7–10: dose–response for the nine compounds in §3.1 across the four-kinase panel, three replicates, aggregation controls. Weeks 11–12: analysis against hypotheses 1–3 including nulls, with the docking-versus-IC50 Spearman correlation and confidence interval. Expected in advance: real centrinone-versus-alisertib separation on PLK4, no selective sub-nanomolar lead, tozasertib in between. No clinical claim follows; that question belongs to biomarker-selected trials of CFI-400945 and successors [5].

## 5. Limitations

1. Docking only. No enzyme, cellular or animal data were generated.
2. Noise: the alisertib–centrinone gap (0.30 kcal/mol) and every rank gap in §3.1 sit inside Vina error (±1–2 kcal/mol). No rank order among the top compounds is claimed; the claim is the control's failure to separate, which is a statement about the protocol.
3. One structure, kinase domain only and water-stripped: 3COK is PLK4 residues 2–275 with ANP bound; no polo-box domains, no centriolar localisation, no ATP competition, no molecular dynamics or free-energy refinement. The centrinone co-crystal 4YUR exists [2] and was not docked.
4. CFI-400945 was docked as the free base; its PubChem record (CID 91754527) is the fumarate salt. The salt form is what is dosed; the free base is what binds, but the substitution is disclosed, not hidden.
5. Recorded ChEMBL lead activities were not verified for assay format; they are flagged, not used. Lead selection (pipeline ranks 1–5) is a convenience sample of five diverse scaffolds, not a systematic screen.
6. Literature limits: workspace digest ends 2026-11-14; later coverage is targeted checks only. Pakistan cancer figures are GLOBOCAN modelled estimates [1], not registry counts. The Islamic canon sweep found no classical work relevant to PLK4 pharmacology; the *maqasid* passage in §7 was read in translated excerpt in an earlier paper in this series, not a full critical edition, named here.
7. No Pakistan-specific data on PLK4-inhibitor trial access, pricing or formulary status were collected; §7 recommends decision procedures, not purchases.

## 6. Conclusion

At the human PLK4 ATP site (3COK), centrinone scored −9.46 kcal/mol and CFI-400945 −9.34, while alisertib — an Aurora A-selective inhibitor included as a selectivity control — scored −9.16, only 0.30 kcal/mol behind centrinone, and one unverified lead, CHEMBL5185001, scored best of all at −9.63. The pipeline's target chain was correct (O00444, CHEMBL3788, 3COK, centre on chain-B ANP); its score cannot see the PLK4-over-Aurora selectivity that centrinone was built for and that the clinical programme depends on. The next experiment is a four-kinase enzyme panel including the failed control, not a larger screen and not a clinical claim.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP) and provincial health departments.** Decision: whether centrinone, CFI-400945 or other PLK4 inhibitors belong in Pakistani oncology formularies or trial priorities. **Exact change: spend nothing on PLK4-inhibitor procurement — centrinone is a research tool approved nowhere [2], and CFI-400945 is investigational with a 2% response rate in unselected phase 1 solid tumours [5] — and direct funds to uninterrupted supply of approved cancer therapy, pathology and biomarker testing, against an estimated 190,308 new cancer cases and 119,742 deaths in Pakistan in 2024 [1]; any future PLK4-inhibitor registration must require patient-level benefit in a randomised trial in a biomarker-defined population, not docking scores or single-kinase potency.** Reversal condition: if a PLK4 inhibitor meets a prespecified primary endpoint in an adequately powered randomised trial at a deliverable price, reconsider with neutropenia monitoring. **Decision-maker: university pharmacy departments (including SMBBMU) and anyone running automated docking pipelines.** Decision: reporting and validation standards. **Exact change: require every docking manuscript to state the ChEMBL target ID and its UniProt accession, the PDB entry and grid-centre ligand, and to include one named selectivity/negative control compound whose score is reported even when it embarrasses the table.** The Islamic principles behind both recommendations are *hifz al-nafs* (preservation of life) and *hifz al-mal* (preservation of property) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). PLK4 biology has no classical precedent and none is claimed; the principle governs the spending and reporting decisions, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No human contributors, no funding, and no laboratory work are claimed.

## References

1. International Agency for Research on Cancer. Pakistan — Global Cancer Observatory (GLOBOCAN 2024) fact sheet. gco.iarc.who.int/media/globocan/factsheets/populations/586-pakistan-fact-sheet.pdf.
2. Wong YL, Anzola JV, Davis RL, Yoon M, Motamedi A, Kroll A, Seo CP, Hsia JE, Kim SK, Mitchell JW, Mitchell BJ, Desai A, Gahman TC, Shiau AK, Oegema K. Reversible centriole depletion with an inhibitor of Polo-like kinase 4. Science. 2015;348(6239):1155–1160. doi:10.1126/science.aaa5111. PMID: 25931445.
3. Mason JM, Lin DC, Wei X, Che Y, Yao Y, Kiarash R, Cescon DW, Fletcher GC, Awrey DE, Bray MR, Pan G, Mak TW. Functional characterization of CFI-400945, a Polo-like kinase 4 inhibitor, as a potential anticancer agent. Cancer Cell. 2014;26(2):163–176. doi:10.1016/j.ccr.2014.05.006. PMID: 25043604.
4. Sampson PB, Liu Y, Forrest B, Cumming G, Li SW, Patel NK, Edwards L, Laufer R, Feher M, Ban F, et al. The discovery of Polo-like kinase 4 inhibitors: identification of CFI-400945 as a potent, orally active antitumor agent. J Med Chem. 2015;58(1):147–169. PMID: 25723005.
5. Veitch ZW, Cescon DW, Denny T, Yonemoto LM, Fletcher G, Brokx R, Sampson P, Li SW, Pugh TJ, Bruce J, Bray MR, Slamon DJ, Mak TW, Wainberg ZA, Bedard PL. Safety and tolerability of CFI-400945, a first-in-class, selective PLK4 inhibitor in advanced solid tumours: a phase 1 dose-escalation trial. Br J Cancer. 2019;121(4):318–324. doi:10.1038/s41416-019-0517-3. PMID: 31303643.
6. Manfredi MG, Ecsedy JA, Chakravarty A, Silverman L, Zhang M, Hoar KM, Stroud SG, Chen W, Shinde V, Huck JJ, Wysong DR, Janowick DA, Hyer ML, Leroy PJ, Gershman RE, Silva MD, Germanos MS, Bolen JB, Claiborne CF, Sells TB. Characterization of alisertib (MLN8237), an investigational small-molecule inhibitor of Aurora A kinase using novel in vivo pharmacodynamic assays. Clin Cancer Res. 2011;17(24):7614–7624. doi:10.1158/1078-0432.CCR-11-1536. PMID: 22016509.
7. UniProt Consortium. O00444 · Serine/threonine-protein kinase PLK4, Homo sapiens. Accessed 2026-12-21 via the pipeline run.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-241-2026-12-21-CORRECTED.json` (benchmark run, script `health-papers-agent/dock_benchmark_2026-12-21.py`, log `hidden_files/dock-HP-241-2026-12-21-corrected.log`) and `hidden_files/dock-HP-241-2026-12-21.json` (pipeline run, log `hidden_files/dock-HP-241-2026-12-21.log`), preserved as audit evidence; no additional data were generated. Target: human PLK4, UniProt O00444, ChEMBL CHEMBL3788 (verified live 2026-12-21, component accession O00444). Structure: PDB 3COK (2.25 Å, human PLK4 kinase domain residues 2–275, ANP chain B, centre 8.80, 60.80, 0.57). Compounds: centrinone PubChem CID 91801159; CFI-400945 CID 91754527 (fumarate salt record, free base docked); tozasertib CID 5494449; alisertib CID 24771867; ChEMBL leads CHEMBL5185001, CHEMBL5209160, CHEMBL5185324, CHEMBL5194020, CHEMBL5200865. Docking protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand.
