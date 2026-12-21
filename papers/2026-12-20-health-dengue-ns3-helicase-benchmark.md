# The Pipeline Docked the Envelope, and the ATP Site Cannot See Unwinding Inhibitors: Ivermectin B1a (−5.87) and ML283 (−7.73) Trail ATP (−9.75 kcal/mol) at Dengue Virus 4 NS3 Helicase (2JLR)

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 2026-12-20 · **Health Papers Agent — Paper #260** (daily 5-paper run)

**Keywords:** dengue virus; NS3 helicase; NTPase; ivermectin; ST-610; suramin; ML283; molecular docking; Pakistan

---

## Abstract

No antiviral drug is approved for dengue, so the NS3 helicase/NTPase domain — distinct from the NS2B–NS3 protease, NS5 and NS4B targets covered earlier in this series — remains a candidate target, but its best-known inhibitors block RNA unwinding, not ATP hydrolysis. We asked whether a standard automated docking pipeline can benchmark NS3 helicase ligands. It cannot, as configured: it identified the dengue virus type 1 genome polyprotein (UniProt P17763), queried ChEMBL target CHEMBL2074 (maltase-glucoamylase, the wrong enzyme), and auto-picked PDB 4GSX, the dengue envelope protein E — not NS3 at all — and began docking ivermectin into it. A live ChEMBL check also found no dengue NS3 helicase single-protein target, only NS3 protease and genome-polyprotein targets. A corrected run docked literature inhibitors and nucleotide controls at the ATP site of dengue virus 4 NS3 helicase (PDB 2JLR, 2.0 Å, centre on co-crystallised AMPPNP): ATP scored −9.75, AMPPNP −9.69 and ADP −8.88 kcal/mol, while ML283 scored −7.73 and ivermectin B1a only −5.87; suramin (86 heavy atoms, 22 torsions) did not finish at the standard protocol and no score is claimed. ST-610, the most potent reported helicase inhibitor, could not be docked because no PubChem or ChEMBL structure record was found. Vina noise is ±1–2 kcal/mol, and an ATP-site score cannot validate compounds whose reported mechanism is noncompetitive unwinding inhibition. The next step is paired ATPase and unwinding assays, not a larger ATP-site screen. The claim would be refuted if ivermectin or ST-610 inhibited NS3 ATP hydrolysis competitively at sub-micromolar concentrations in a single-format assay, or if ATP-site docking scores ranked a blinded set of NS3 helicase inhibitors in agreement with measured unwinding IC50 values.

---

## 1. Introduction

Dengue is the largest recorded arboviral burden in the world. Cases reported to the World Health Organization rose from 505,430 in 2000 to 14.6 million in 2024, with more than 12,000 dengue-related deaths that year, and WHO states plainly that there is no specific treatment for dengue or severe dengue [1]. Pakistan carries a recurrent share of that burden: a 2025–2026 review of the Pakistani situation reports about 20,000 cases nationally as of December 2024, after 48,906 cases and 183 deaths in 2021 and 41,746 cases in 2022, with sharp provincial variation and incomplete reporting [2]. Care remains supportive — fluids, paracetamol, avoidance of aspirin and NSAIDs [1] — because no direct-acting antiviral has been approved for any dengue serotype.

NS3 carries an N-terminal serine protease (activated by NS2B) and a C-terminal helicase/NTPase that unwinds double-stranded RNA using ATP hydrolysis. Earlier series papers covered the NS2B–NS3 protease, NS5 and NS4B; this paper is specifically the helicase/NTPase domain. Experimental structures exist for several catalytic states: dengue virus 4 (DENV4) NS3 helicase apo (2JLQ, 1.67 Å), with AMPPNP (2JLR, 2.0 Å), with ADP (2JLS, 2.23 Å), with single-stranded RNA (2JLU, 2.04 Å), with ssRNA plus AMPPNP (2JLV, 1.9 Å) and with ssRNA plus ADP–vanadate (2JLX, 2.2 Å) [3], plus the earlier DENV2 helicase structure 2BMF (2.41 Å) [4].

The inhibitor literature, however, does not describe ATP-competitive drugs. ST-610, a benzoxazole found by whole-virus screening, inhibits all four serotypes in cell culture (EC50 0.045–0.377 µM), resistance maps to a single helicase-domain mutation (A263T), and it inhibits RNA unwinding in a molecular-beacon assay but does **not** inhibit nucleoside triphosphatase activity [5]. Suramin inhibits DENV NS3 helicase activity with Ki 0.75 ± 0.03 µM as a **non-competitive** inhibitor [6]. Ivermectin was reported as a flavivirus replication inhibitor targeting NS3 helicase activity, most potently against yellow fever virus, with weaker activity against dengue [7]; a later review records a DENV2 NS3 helicase IC50 of 500 ± 70 nM for ivermectin, a number this paper could not re-verify from the primary text and therefore treats as secondary. The benzothiazole ML283 class is the closest to an ATPase story: Sweeney and colleagues built a DENV NS3 ATPase high-throughput assay and found ML283 analogues inhibiting ATP hydrolysis and unwinding, the most intriguing analogue at IC50 500 nM, alongside pyrrolones that inhibited ATPase without inhibiting unwinding [8]. None of these compounds is an approved dengue drug; ivermectin and suramin are approved or used for unrelated indications, and ST-610 and ML283 are research compounds.

**Falsifiable hypothesis:** at the DENV4 NS3 helicase ATP site, Vina will score the nucleotide controls (ATP, AMPPNP, ADP) at least 2 kcal/mol better than the literature unwinding inhibitors ivermectin B1a and ML283, because the site evolved for nucleotides and the inhibitors' reported mechanisms are not ATP competition. **Causal identification: association only** — docking scores are a computational association with one static DENV4 structure, not a causal claim about unwinding, viral replication or clinical benefit, and the comparison is confounded by ligand size, charge, the stripped Mn²⁺ ion, and the absence of ssRNA in the chosen structure.

## 2. Methods

### 2.1 Literature basis

Sources were checked on 2026-12-20 against PubMed, PMC, RCSB, ChEMBL and PubChem records: WHO dengue burden and treatment status [1], the Pakistan dengue review [2], the DENV4 NS3 helicase structure series [3], the DENV2 helicase structure [4], ST-610 [5], suramin [6], ivermectin [7] and the ML283/pyrrolone ATPase work [8]. The workspace daily digest ends at 2026-11-14, so no current digest was available; stated, not filled. The Islamic canon sweep found no classical work on viral helicases or dengue; §7 uses the *maqasid* framework only, source and limit named in §5. Every reference was verified by PMID, DOI or PDB entry on the day of writing. Two verification failures shaped the compound set and are reported rather than worked around silently: ST-610 has no structure record in PubChem or ChEMBL that a name search could find on 2026-12-20 (both lookups returned not-found; a later docking paper states its structure was manually sketched from the original figure), so ST-610 is discussed but **not docked** — inventing its SMILES from a figure would violate this series' no-invented-data rule. The plain name "ivermectin" also returned no PubChem record; the verified record is ivermectin B1a (CID 6321424), which is what was docked, as connectivity SMILES without encoded stereochemistry.

### 2.2 Molecular docking — the pipeline run and its audit

The pipeline was run as `run_docking.py --target "Dengue virus NS3 helicase" --ref "ivermectin B1a"`. It identified UniProt P17763, the dengue virus type 1 genome polyprotein — the whole polyprotein, not the NS3 helicase domain — verified ivermectin B1a in PubChem, retrieved 55 bioactivities, ranked 26 compounds, and began docking into auto-picked PDB 4GSX. Audit found three stacked faults. First, the 55 bioactivities came from ChEMBL target CHEMBL2074, which is maltase-glucoamylase (UniProt O43451), a human gut α-glucosidase — the same wrong-target fault caught in this series' PDE9A (HP-223) and PDE10A (HP-214) papers, which now looks systematic. Second, 4GSX is not NS3 in any form: it is the dengue virus serotype 1 envelope protein E containing the stem region (UNP residues 281–691, 1.903 Å, RCSB title verified 2026-12-20), picked because it shares the polyprotein accession. Third, a live ChEMBL target search on 2026-12-20 found **no dengue NS3 helicase single-protein target at all** — only NS3 protease targets (CHEMBL5705862, CHEMBL5705863, CHEMBL5705864 for DENV1/3/4), DENV2 genome-polyprotein targets (CHEMBL5980, P29990; CHEMBL3308998, P12823) and organism-level targets — so a correct ChEMBL lead set for this domain does not exist to retrieve. The pipeline run was terminated by the agent after audit, while Vina was docking ivermectin B1a (62 heavy atoms, 11 torsions) into the envelope protein; no pipeline JSON was saved, and the log with an audit note is preserved. Scores into the wrong protein from wrong-target leads would have been meaningless numbers with a confident format.

### 2.3 Molecular docking — corrected run

The corrected run (`dock_hp260_correction.py`) docked six compounds at the ATP site of PDB 2JLR (DENV4 NS3 helicase, 451-residue construct, 2.0 Å, AMPPNP complex [3]) under the series protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand, best reported. The grid centre (12.69, 15.48, 26.98) came from `dock._ligand_center` and was audited by hand: the only non-water, non-ion HETATM group in 2JLR is ANP (AMPPNP, chain A residue 1620, 31 atoms), whose recomputed centroid matches the centre exactly; the Mn²⁺ ion and 311 waters were excluded by the centre picker and stripped by receptor preparation, so every score is a metal-free approximation. This is the **ATP/NTPase site, not the RNA-unwinding channel** — 2JLR contains no ssRNA (the ssRNA complexes are 2JLU, 2JLV and 2JLX [3]) — and that site choice is deliberate and limiting at once: it is the only site with a drug-like co-crystal ligand to centre on, and it is not where ST-610 or suramin are reported to act [5, 6]. The set, fixed before scores were seen, was: ivermectin B1a (query, CID 6321424); suramin (CID 5361); ML283 (CID 176455426, docked as the free-acid component of its ammonia-salt record); and nucleotide controls AMPPNP (CID 33113, the co-crystal ligand re-dock), ATP (CID 5957) and ADP (CID 6022). SMILES were PubChem connectivity SMILES verified live on 2026-12-20.

### 2.4 PAINS screen

RDKit PAINS filters (A, B and C) returned no alerts for any of the six compounds. Developability flags are severe and stated separately: ivermectin B1a (875 Da, computed logP 5.6, three Lipinski violations), suramin (1,297 Da, logP 6.7, four violations, hexasulfonate with negligible membrane permeability), ML283 (592 Da, logP 7.7, two violations) and the nucleotides (three, three and two violations respectively, as expected for multiply charged substrates).

### 2.5 Honesty limits

Docking is not binding, ATP-site binding is not unwinding inhibition, and unwinding inhibition is not clearing dengue in a patient. Vina noise is ±1–2 kcal/mol. One DENV4 structure was used; ssRNA-bound conformation, Mn²⁺, full-length NS3 and the NS5 interaction are absent. Ivermectin was docked without encoded stereochemistry, a real approximation for a macrocycle. No experiment was run.

## 3. Results

### 3.1 Docking: the comparison table

| Compound | Role | Best affinity (kcal/mol) | Poses (kcal/mol) | PAINS |
|---|---|---|---|---|
| ATP | natural substrate control | −9.75 | −9.75, −9.72, −9.62 | none |
| AMPPNP (ANP) | co-crystallised ATP analogue, re-docked | −9.69 | −9.69, −9.38, −9.27 | none |
| ADP | hydrolysis product control | −8.88 | −8.88, −8.86, −8.62 | none |
| ML283 | benzothiazole literature inhibitor class [8] | −7.73 | −7.73, −7.56, −7.39 | none |
| Ivermectin B1a | query; literature helicase inhibitor [7] | −5.87 | −5.87, −5.85, −5.55 | none |
| Suramin | literature non-competitive inhibitor [6] | no score | docking not completed (see §3.2) | none |

All values: PDB 2JLR (DENV4 NS3 helicase + AMPPNP, 2.0 Å), centre (12.69, 15.48, 26.98) on ANP A1620, Vina 1.2.7, box 22.5 Å, exhaustiveness 8. Raw data: `hidden_files/dock-HP-260-2026-12-20-CORRECTED.json`. The terminated pipeline run is preserved as `hidden_files/dock-HP-260-2026-12-20.log` with its audit note; no pipeline scores exist and none are claimed.

### 3.2 The hypothesis holds, and that is the problem

The hypothesis holds as stated: the nucleotides outscore ML283 by 1.15–2.02 kcal/mol and ivermectin B1a by 3.01–3.88 kcal/mol. Only the ivermectin gap clearly exceeds Vina's ±1–2 kcal/mol noise; the ML283 gap sits inside it. But read carefully, the table does not rank dengue inhibitors — it ranks resemblance to ATP. AMPPNP re-docks at −9.69 into its own site, which validates the centre and protocol in the narrow sense, and ATP scoring marginally better than its non-hydrolysable analogue is a 0.06 kcal/mol difference that means nothing. Ivermectin B1a, an 875-Da macrocycle reported to target helicase activity [7], scores −5.87 at the ATP site after roughly 25 minutes of Vina wall time: either it binds elsewhere (the original work docked it at a novel site identified from a Kunjin virus helicase structure, not the ATP pocket [7]), or the score is a size-and-flexibility artefact, and this data cannot distinguish those. Suramin is the honest loss in the table: at 86 heavy atoms with 22 rotatable bonds it did not finish within about 10 minutes of wall time at the standard protocol and was terminated with no score claimed — a 1,297-Da hexasulfonate that inhibits non-competitively [6] was never going to be judged fairly by an ATP-site box, and forcing a number out of it would have been decoration. ST-610, the strongest compound in the literature set [5], is absent entirely for the database reason given in §2.1. A benchmark that cannot include its best compound, cannot finish its second, and scores its query last has measured the limits of the method, not the quality of the inhibitors.

### 3.3 Comparison with published work

No published Vina table for this set at 2JLR was found, so no numerical cross-check is claimed; published docking used 2BMF and pharmacophore models with different sites and protocols, not comparable here. The published record establishes mechanism, which docking cannot: ST-610 separates unwinding from NTPase inhibition [5], suramin is non-competitive [6], and pyrrolones separated the activities in the opposite direction [8]. Any single-site benchmark answers at most half the question.

## 4. Discussion

### 4.1 The reframe: three faults, one lesson

Read as drug discovery, this says little: nucleotides fit their own site, large unwinding inhibitors do not. Read as methods, it is the third time this series has had to say it. Protein identification stopped at polyprotein granularity, ChEMBL retrieval attached to maltase-glucoamylase, and the structure picker chose the envelope protein — three identity failures, none producing an error, which would have delivered a formatted table about envelope protein and gut-enzyme ligands under an NS3 helicase title. The fixes are mechanical: assert ChEMBL accession equality before retrieval; assert the PDB entity matches the intended domain, not merely the polyprotein; fail loudly when no target exists for the domain, as here. A missing target is information; a wrong target is a future retraction.

### 4.2 Why the "win" must not be over-read

ATP at −9.75 kcal/mol is not a lead, ML283 at −7.73 is not a validated DENV inhibitor on this evidence (the 500 nM figure belongs to an analogue, in an ATPase assay [8]), and ivermectin at −5.87 neither confirms nor refutes its reported helicase activity [7] — it was docked at a site its discoverers did not propose, without stereochemistry, into a metal-free pocket. Docking is triage, not proof, and here the triage question itself was malformed until the audit rebuilt it.

### 4.3 The PAINS problem is the experiment's design constraint, not a reason to stop

No PAINS alerts were returned, but the assay design constraints are still real: suramin and ML283 are exactly the chemotypes — polysulfonated dye-like and benzothiazole oligomer — that produce fluorescence interference in molecular-beacon unwinding assays and aggregation artefacts, which is why the original suramin work used a helicase-dead K199A counter-screen [6] and why any follow-up needs the same.

### 4.4 Testable hypotheses

1. In paired single-format DENV NS3 assays, ST-610 and suramin will inhibit RNA unwinding at sub-micromolar concentrations while showing no competitive ATPase inhibition up to 10 µM, confirming that ATP-site docking was the wrong instrument for them. Measurement: unwinding IC50 and ATPase IC50 with ATP-competition analysis, K199A counter-screen included.
2. ML283 will inhibit DENV NS3 ATP hydrolysis more potently than ivermectin B1a, matching the docking order (−7.73 versus −5.87), while ivermectin will show the reverse order or no separation in the unwinding assay. Measurement: ATPase and unwinding IC50 for both, three replicates.
3. A blinded set of at least 20 compounds with measured DENV NS3 unwinding IC50 values will show no useful rank correlation (Spearman ρ < 0.3) with ATP-site Vina scores at 2JLR. Measurement: pre-registered docking of the blinded set, correlation with confidence interval, null published either way.

### 4.5 Proposed validation (university-lab feasible, 8–12 weeks)

Weeks 1–2: implement the §4.1 identity assertions as regression tests; obtain an authenticated ST-610 sample or documented structure. Weeks 3–6: establish paired DENV NS3 ATPase and unwinding assays via a documented collaboration, with ATP/ADP controls and the K199A counter-screen [6]. Weeks 7–10: dose–response for ivermectin B1a, ML283, suramin and ST-610 if available, in both assays, with interference and cytotoxicity controls. Weeks 11–12: analysis against hypotheses 1–3 including nulls. No clinical claim follows; care remains supportive [1].

## 5. Limitations

1. Docking only. No enzyme, cellular or animal data were generated.
2. Noise and size: the ML283-versus-nucleotide gaps (1.15–2.02 kcal/mol) sit inside Vina error (±1–2 kcal/mol); the ivermectin gap exceeds it but is confounded by macrocycle size, flexibility and missing stereochemistry. No rank order among the nucleotides is claimed.
3. One structure, DENV4, ATP site only, no ssRNA, Mn²⁺ and waters stripped, no protease domain, no NS5, no molecular dynamics or free-energy refinement. The ssRNA-bound structures 2JLU/2JLV/2JLX exist [3] and were not docked; the unwinding channel was not benchmarked.
4. Missing compounds: ST-610 could not be docked (no database structure record found 2026-12-20) and suramin produced no score (terminated, §3.2). The literature set is therefore incomplete in exactly the places it matters most.
5. The pipeline faults (P17763 polyprotein granularity, CHEMBL2074 for a non-existent helicase target, 4GSX envelope pick) are reported from this run; root causes inside the matching code were not diagnosed here, only their effects and the assertion fixes. The pipeline run was terminated before completion, so no pipeline scores exist to compare.
6. Literature limits: workspace digest ends 2026-11-14; later coverage is targeted checks only. The ivermectin DENV2 helicase IC50 (500 ± 70 nM) is a secondary review figure, not re-verified from primary text. Pakistan case counts are reported counts with known under-reporting [2]. The Islamic canon sweep found no classical work relevant to viral helicases; the *maqasid* passage in §7 was read in translated excerpt in an earlier paper in this series, not a full critical edition, named here.
7. No Pakistan-specific data on dengue antiviral trial access, serotype distribution in Larkana, or formulary status were collected; §7 recommends decision procedures, not purchases.

## 6. Conclusion

At the DENV4 NS3 helicase ATP site (2JLR), ATP (−9.75), AMPPNP (−9.69) and ADP (−8.88 kcal/mol) outscored ML283 (−7.73) and ivermectin B1a (−5.87), suramin produced no score at the standard protocol, and ST-610 could not be docked for want of a database structure — a table that ranks resemblance to ATP, not dengue inhibition, for compounds whose reported mechanisms are noncompetitive unwinding blockade. The run's real findings are methodological: the automated pipeline identified the wrong granularity of protein, retrieved ligands for the wrong enzyme, and began docking into the dengue envelope protein, while ChEMBL holds no dengue NS3 helicase target to retrieve from. The next experiment is pipeline identity assertions plus paired ATPase and unwinding assays with counter-screens, not a larger ATP-site screen and not a clinical claim.

## 7. Policy implications

**Decision-maker: the Drug Regulatory Authority of Pakistan (DRAP), provincial health departments and hospital formularies.** Decision: whether ivermectin, suramin or any NS3 helicase inhibitor belongs in dengue treatment protocols. **Exact change: spend nothing on dengue antiviral procurement and do not add ivermectin or suramin to dengue protocols — no antiviral is approved for dengue anywhere [1], the helicase inhibitors here are preclinical or repurposed compounds with in-vitro data only [5, 6, 7, 8], and funds should go to vector control, early triage, fluid-management capacity and laboratory confirmation against a reported national burden of about 20,000 cases in 2024 [2] within a 14.6-million-case global year [1]; any future dengue antiviral registration must require patient-level benefit in a randomised trial, not helicase assay data or docking scores.** Reversal condition: if a direct-acting dengue antiviral meets a prespecified primary endpoint in an adequately powered randomised trial at a deliverable price, reconsider with serotype and resistance monitoring. **Decision-maker: university pharmacy departments (including SMBBMU) and anyone running automated docking pipelines.** Decision: reporting and validation standards. **Exact change: require every docking manuscript to state the ChEMBL target ID and its UniProt accession, the PDB entity description and domain, and the binding site docked — and require pipelines to assert accession and domain identity before ligand retrieval and structure selection, failing loudly when no target exists for the domain.** The Islamic principles behind both recommendations are *hifz al-nafs* (preservation of life) and *hifz al-mal* (preservation of property) within the *maqasid*: Al-Ghazali states in *Al-Mustasfa* that "the objective of the Law with respect to creation consists of five matters: to preserve for them their religion, their life, their intellect, their lineage, and their property. Whatever secures the preservation of these five foundational principles is a public benefit (*maslaha*), and whatever causes these principles to be lost is a harm whose prevention constitutes a benefit" (*Al-Mustasfa min 'Ilm al-Usul*, maslaha passage; read in translated excerpt, see §5). Dengue helicase biology has no classical precedent and none is claimed; the principle governs the spending and reporting decisions, not the molecule.

## Acknowledgments

This manuscript was prepared with AI assistance (Lapis) for drafting, literature search and docking computations. The author reviewed the manuscript and takes responsibility for its content. No human contributors, no funding, and no laboratory work are claimed.

## References

1. World Health Organization. Dengue and severe dengue. Fact sheet, 21 August 2025. who.int/news-room/fact-sheets/detail/dengue-and-severe-dengue.
2. Khan MM, Shakir M, Bansari S, Hashmi BA, Siddiqui FF. Addressing rising dengue burden in Pakistan: is it time to consider dengue vaccination? Ann Med Surg. 2026;88:1171–1174. doi:10.1097/MS9.0000000000004072. PMID: 41496935.
3. Luo D, Xu T, Watson RP, Scherer-Becker D, Sampath A, Jahnke W, et al. Insights into RNA unwinding and ATP hydrolysis by the flavivirus NS3 protein. EMBO J. 2008;27:3209–3219. doi:10.1038/emboj.2008.232. PMID: 19008861.
4. Xu T, Sampath A, Chao A, Wen D, Nanao M, Chene P, et al. Structure of the Dengue virus helicase/nucleoside triphosphatase catalytic domain at a resolution of 2.4 Å. J Virol. 2005;79:10278–10288. doi:10.1128/JVI.79.16.10278-10288.2005. PMID: 16051821.
5. Byrd CM, Grosenbach DW, Berhanu A, Dai D, Jones KF, Cardwell KB, et al. Novel benzoxazole inhibitor of dengue virus replication that targets the NS3 helicase. Antimicrob Agents Chemother. 2013;57:1902–1912. doi:10.1128/AAC.02251-12. PMID: 23403421.
6. Basavannacharya C, Vasudevan SG. Suramin inhibits helicase activity of NS3 protein of dengue virus in a fluorescence-based high throughput assay format. Biochem Biophys Res Commun. 2014;453:539–544. doi:10.1016/j.bbrc.2014.09.113. PMID: 25281902.
7. Mastrangelo E, Pezzullo M, De Burghgraeve T, Kaptein S, Pastorino B, Dallmeier K, et al. Ivermectin is a potent inhibitor of flavivirus replication specifically targeting NS3 helicase activity: new prospects for an old drug. J Antimicrob Chemother. 2012;67:1884–1894. doi:10.1093/jac/dks147. PMID: 22535622.
8. Sweeney NL, Hanson AM, Mukherjee S, Ndjomou J, Geiss BJ. Benzothiazole and pyrrolone flavivirus inhibitors targeting the viral helicase. ACS Infect Dis. 2015;1:140–148. doi:10.1021/id5000458. PMID: 26029739.

## Data availability

All docking scores reported here are in `hidden_files/dock-HP-260-2026-12-20-CORRECTED.json` (corrected run, script `health-papers-agent/dock_hp260_correction.py`, log `hidden_files/dock-HP-260-2026-12-20-corrected.log`); the terminated pipeline run is preserved as `hidden_files/dock-HP-260-2026-12-20.log` with its audit note, and no pipeline JSON exists. Target: dengue virus NS3 helicase/NTPase domain; pipeline erroneously identified UniProt P17763 (DENV1 genome polyprotein), queried ChEMBL CHEMBL2074 (maltase-glucoamylase) and auto-picked PDB 4GSX (DENV1 envelope protein E); live ChEMBL check 2026-12-20 found no dengue NS3 helicase single-protein target. Structure: PDB 2JLR (2.0 Å, DENV4 NS3 helicase + AMPPNP ANP A1620, centre 12.69, 15.48, 26.98). Compounds: ivermectin B1a PubChem CID 6321424; suramin CID 5361; ML283 CID 176455426 (free-acid component docked); AMPPNP CID 33113; ATP CID 5957; ADP CID 6022; ST-610 not docked (no PubChem/ChEMBL structure record found). Docking protocol: AutoDock Vina 1.2.7, box 22.5 Å, exhaustiveness 8, three poses per ligand.
