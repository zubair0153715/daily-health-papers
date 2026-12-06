# Wrong Enzyme, Indistinguishable Isomers, and an Undockable Drug: A Vina Benchmark of Naegleria Glucokinase Inhibitors on the 2.2 Å Structure 6DA0

**AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification.**

**Zubair Ali** — Pharm-D student, Faculty of Pharmacy, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan. ORCID: 0009-0001-5921-7509. Email: za0153715@gmail.com. Drafting assistant: Lapis (AI).

**Keywords:** Naegleria fowleri; glucokinase; primary amoebic meningoencephalitis; ebselen; MMV688179; molecular docking; AutoDock Vina; Karachi

## Abstract

Primary amoebic meningoencephalitis kills about 98% of the people it infects, and Karachi now reports more cases than the United States recorded in fifty years — 146 since 2008, five deaths in 2025 alone, the first a 36-year-old woman who had only performed ablution at home. There is no approved drug for it. *Naegleria fowleri* glucokinase (NfGlck), the first enzyme of glycolysis, shares only 25% sequence identity with the human enzyme, which makes it a selective target — but only eight inhibitors with measured potency exist in the literature. We asked a falsifiable question: does AutoDock Vina rank the published NfGlck inhibitors by their measured IC50 on the 2.2 Å structure 6DA0? Two audit failures shaped the answer before docking began: the pipeline resolved the target to human maltase-glucoamylase, the wrong enzyme in the wrong organism, and its 55 "ligands" were discarded; then the second-most-potent inhibitor, ebselen (IC50 0.88 μM), could not be docked at all, because the ligand preparation fails on selenium. Of the four compounds that docked at the glucose site — box 22.5 Å, Vina 1.2.7 — the rank correlation with measured IC50 is Spearman ρ = +0.50 (n = 3), and the two structural isomers MMV688271 (0.70 μM) and MMV688179 (2.02 μM) score −9.37 and −9.74 kcal/mol, a 0.37 kcal/mol gap inside Vina's ±1–2 kcal/mol noise, so the method cannot tell the more potent isomer from the weaker one. The inactive control ML205 (IC50 >10 μM) scores −8.04 kcal/mol, only 1.70 kcal/mol behind the best active — also inside the noise — while the clinical drug miltefosine, which is not an NfGlck inhibitor, scores worst at −6.12 kcal/mol. All five compounds were PAINS-clean by the RDKit filter. The claim that Vina can triage NfGlck inhibitors is refuted for this series: it ranks the right end of the list but cannot separate the compounds that matter, and it cannot score a selenium drug at all. The falsifier is a single 8-week biochemical NfGlck assay of the same compounds under one set of conditions, plus an ATP-site re-dock: if the measured rank holds and the ATP-site scores separate the isomers, the glucose-site centre was the problem; if they do not, docking must not gate NfGlck selection.

## 1. Introduction

### 1.1 The burden

*Naegleria fowleri*, the "brain-eating amoeba", enters through the nose — in swimming water, or in water used for ablution — travels along the olfactory nerve through the cribriform plate, and destroys the brain. Primary amoebic meningoencephalitis (PAM) kills about 98% of the people it infects; in a United States study of 123 cases, 122 were fatal. The disease is rare globally but concentrated in Karachi. Since the first case in 2008, Karachi has recorded 146 cases — more than the 142 the United States recorded over fifty years to October 2019 — and more than 100 fatalities in the past decade. Pakistan reported five deaths in 2024 (four in Karachi, one in Hyderabad) and five more in Sindh in 2025. The first death of 2025 was a 36-year-old woman from Gulshan-e-Iqbal who died on 23 February, five days after symptoms began, with no recreational water exposure — only domestic ablution. A 17-year-old from North Karachi died on 28 June; a 29-year-old from District Central died on 12 September, the fifth of the year. The organism persists in Karachi's saline municipal water, an environment it was previously thought unable to survive, and the type-2 genotype in Pakistan may have enhanced salinity tolerance. There is no approved drug for PAM. Miltefosine, an alkylphosphocholine used against leishmaniasis, has shown some promise as an anti-amoebic agent, but it is not an NfGlck inhibitor and it is not a cure.

### 1.2 The target and the reference drug

Glucose metabolism is critical for *N. fowleri* viability in culture: trophozoites grown without glucose stop growing and form cyst-like structures. The first enzyme of glycolysis is normally a hexokinase, but the *N. fowleri* genome lacks an obvious hexokinase homolog and instead harbours a glucokinase, NfGlck, which transfers the γ-phosphoryl group of ATP to glucose to make glucose-6-phosphate. The enzyme shares only 25% amino-acid identity with the human glucokinase, which suggests parasite-specific inhibitors can be made. Milanes and colleagues characterised the recombinant enzyme: apparent Km 42.5 ± 7.3 μM for glucose and 141.6 ± 9.9 μM for ATP, kcat 36.5 s−1, pH optimum 8.5, and a limited hexose range — glucose best, glucosamine a competitive inhibitor (Ki 186.4 ± 20.6 μM), ADP an inhibitor (Ki 116.3 ± 7.0 μM). They solved the structure at 2.2 Å (6DA0) and screened a small collection of glucose-phosphorylating-enzyme inhibitors, finding the first NfGlck inhibitors disclosed to date — several with IC50 below 1 μM. There is no approved NfGlck inhibitor, so this paper's reference is miltefosine, the CDC-recommended PAM drug, docked as a control: it is not an NfGlck inhibitor, and a good score for it would be a false-positive signal.

### 1.3 The falsifiable hypothesis

**Hypothesis 1:** Vina ranks the published NfGlck inhibitors by their measured IC50 on the 2.2 Å structure 6DA0 (Spearman ρ ≥ 0.5). **Hypothesis 2:** the two isomers MMV688271 and MMV688179 are separated by more than Vina's noise. **Hypothesis 3:** the inactive control ML205 (IC50 >10 μM) scores clearly worse than the actives. **Hypothesis 4 (self-dock control):** re-docking glucose into 6DA0 reproduces the crystal pose (RMSD < 2 Å) — this control was not run and remains untested.

## 2. Methods

### 2.1 Literature basis

The literature sweep covered the NfGlck enzymology and structure (Milanes et al. 2019), the kinetic target-guided synthesis follow-up that found 12 further inhibitors against the three pathogenic free-living amoeba glucokinases (Kassu et al. 2023), and the Karachi case burden (Annals of Medicine & Surgery 2025; JPMA 2025; Sindh Health Department via Dawn and Geo, 2025). The Islamic-thought sweep applied the standing rule of this series: the available digitised canon was consulted for the stewardship question — the preservation of life (*hifz al-nafs*) and public benefit (*maslaha*) as framed by Al-Ghazali in *Al-Mustasfa* and Al-Shatibi in *Al-Muwafaqat* — and no canonical source was found that changes the scientific question; the full canon is not digitised, and that gap is named in §5.

### 2.2 Docking

**Target audit — the pipeline failed, twice over.** The LeadForge pipeline (UniProtKB → ChEMBL → PubChem → RDKit → PAINS/ADMET → Vina) was run with target "Naegleria fowleri glucokinase" and reference miltefosine. It resolved the target to ChEMBL CHEMBL2074, **human maltase-glucoamylase** (*Homo sapiens*), UniProt A0A6A5BM07 ("SIS domain-containing protein") — the wrong enzyme in the wrong organism — and retrieved 55 human maltase-glucoamylase inhibitors (iminosugars). Those ligands were rejected in full and play no part in this paper; the failed run is preserved in `dock-HP-203-2026-12-06.json`. ChEMBL has no *Naegleria fowleri* glucokinase target, so the benchmark set was built by hand from the single-assay inhibitor panel of Milanes et al. 2019 (Table 2), all measured under one protocol. One compound from that panel, SID162211080 (IC50 2.9 μM), could not be docked: its PubChem SID is not resolvable via PUG REST and no SMILES is available from a verified source.

**Structure and centre.** Benchmark structure **6DA0**: *N. fowleri* glucokinase in complex with glucose and AMPPNP, 2.2 Å (Milanes et al. 2019), verified against the RCSB entry before any score was used. **Centre choice:** the pipeline's ligand-centre function picks the AMPPNP (ATP-site) centroid [75.59, 43.70, 7.43]. This benchmark instead centres on the glucose centroid [71.00, 54.57, 9.25], computed directly from the PDB file, because the substrate pocket is the canonical inhibitor site for glucokinase inhibitors — glucosamine, the known competitive inhibitor, binds there, and the paper's structural analysis centres on glucose binding via Thr127 (1-hydroxyl) and His231 (1- and 2-hydroxyl groups). The 22.5 Å box still partly covers the ATP site. Caveat, stated as a limit: the two MMV compounds are mixed inhibitors with respect to ATP and may bind at the ATP site or allosterically, so a poor glucose-site score for them is a centre question as well as a scoring question. Box 22.5 Å, AutoDock Vina 1.2.7, exhaustiveness 8, three poses per ligand.

**Causal identification: association only.** Docking scores are associations between a molecule and a static protein structure. They do not establish that a compound inhibits the enzyme in a cell, kills the amoeba, or helps a patient. No causal claim is made from docking alone.

### 2.3 PAINS and ADMET

All five compounds were screened with the RDKit PAINS filter and Lipinski/Veber descriptors. All five were PAINS-clean. Ebselen's promiscuity is a separate literature caveat (Milanes et al. note it explicitly), not a PAINS flag.

### 2.4 Honesty limits

Five limits bound this paper. First, the pipeline's target identification failed and the benchmark set is hand-built from one paper's Table 2 — five compounds, not a database screen. Second, ebselen, the second-most-potent inhibitor, could not be docked: RDKit's UFF typer rejects selenium ("Unrecognized atom type: Se2+2"), so the panel's most interesting compound is unscorable by this pipeline. Third, the centre is the glucose site, while the two most potent compounds are ATP-mixed inhibitors that may bind elsewhere. Fourth, the measured anchor is a single paper's panel with IC50s from 0.70 to >10 μM — a narrow, 14-fold range in which a 1–2 kcal/mol scoring error swallows the whole ranking. Fifth, there is no laboratory data in this paper: no enzyme assay, no amoeba killing assay, no animal or clinical result. Docking is triage, not proof.

## 3. Results

### 3.1 The benchmark table

| Compound | Vina (kcal/mol) | Poses | Measured IC50 (NfGlck) |
|---|---|---|---|
| MMV688179 | **−9.74** | −9.74, −9.36, −8.62 | 2.02 ± 0.31 μM |
| MMV688271 | **−9.37** | −9.37, −9.14, −8.83 | 0.70 ± 0.09 μM |
| ML205 | −8.04 | −8.04, −7.95, −7.89 | >10 μM |
| Miltefosine | −6.12 | −6.12, −5.90, −5.85 | no NfGlck activity |
| Ebselen | **failed** | — | 0.88 ± 0.06 μM |

Docking on 6DA0, 2.2 Å, glucose centre (71.00, 54.57, 9.25), box 22.5 Å, Vina 1.2.7. Measured IC50s are from Milanes et al. 2019, Table 2, single assay. All five compounds PAINS-clean by RDKit. Ebselen failed at ligand preparation: RDKit UFF typer, "Unrecognized atom type: Se2+2".

The measured order (best to worst) is MMV688271 (0.70 μM) > ebselen (0.88 μM) > MMV688179 (2.02 μM) > ML205 (>10 μM). The Vina order among the compounds that docked is MMV688179 > MMV688271 > ML205 > miltefosine. Spearman ρ = **+0.50** (n = 3, compounds with a measured IC50 that docked successfully); counting miltefosine as the weakest, ρ = +0.80 (n = 4). The two isomers — MMV688271 and MMV688179, same formula C18H16Cl2N6O, 403 Da, differing only in the positions of the two guanidine groups — score 0.37 kcal/mol apart, inside Vina's noise. The gap between the best active (−9.74) and the inactive ML205 (−8.04) is 1.70 kcal/mol, also inside the ±1–2 kcal/mol noise. The full spread, −9.74 to −6.12, is 3.62 kcal/mol, but almost all of it is the miltefosine control, which is not an NfGlck inhibitor and tells us nothing about the ranking of inhibitors.

### 3.2 Comparison with published docking

There is no published docking benchmark for NfGlck to compare against — this is the first. The closest comparison is the structural work itself: Milanes et al. showed that the glucose-binding residues Thr127 and His231 define the substrate pocket, and that the *T. cruzi* glucokinase glucosamine analogues bind with their glucose moiety in the glucose site. The Kassu et al. kinetic target-guided synthesis study (2023) found 12 further inhibitors against NfGlck and the *Balamuthia* and *Acanthamoeba* glucokinases, but those compounds have no published structures in this record and were not docked here. The selectivity data in Table 2 matter more than any docking score: MMV688179 does not inhibit the human glucokinase at 10 μM, while its more potent isomer MMV688271 inhibits it at 2.6 ± 0.53 μM — the weaker isomer is the more selective one, and a docking score cannot see that trade-off at all.

### 3.3 The standardisation problem

The problem here is not a wrong ranking but a ranking with no resolution. The three inhibitors that docked span only 0.70 to 2.02 μM — a 3-fold range, worth about 0.6 kcal/mol of binding free energy — while Vina's noise is ±1–2 kcal/mol. The method cannot resolve differences smaller than its own error, and this panel's differences are all smaller than its error. Add the inactive ML205 at 1.70 kcal/mol behind the best, and the whole panel — active, inactive and clinical control aside — fits inside a band the method cannot separate. The one thing Vina does clearly is the negative control at the extremes: miltefosine, a 20-rotatable-bond lipid that kills amoebae by membrane disruption rather than enzyme inhibition, scores worst at −6.12 kcal/mol, which is the expected result for a non-inhibitor. And the one thing the pipeline cannot do at all is score ebselen — the second-most-potent compound in the panel, toxic to *N. fowleri* at EC50 6.2 μM, is invisible to the method because of one selenium atom.

## 4. Discussion

### 4.1 Reframing the result

The honest headline is a coverage failure, not a ranking failure. The correlation is positive (+0.50, or +0.80 with the control), the ends of the list are in the right order, and the clinical control scores worst — but none of that matters, because the method cannot distinguish the two isomers that differ 3-fold in potency, cannot separate the actives from an inactive by more than its own noise, and cannot dock one of the five compounds at all. A triage tool that cannot resolve the differences it is asked to triage, and that silently drops a chemotype, is not a triage tool for this target.

### 4.2 Why the win must not be over-read

MMV688179 at −9.74 kcal/mol is the best Vina score in this paper, and it must not be read as the best lead. It is the weaker isomer (2.02 μM against 0.70 μM for MMV688271), and its advantage is 0.37 kcal/mol — noise. The compound the measured data favour is MMV688271, and the compound the selectivity data favour is MMV688179, because it spares the human enzyme while its isomer does not. Neither fact is visible in the docking score. The paper's recommendation follows the measured data and the selectivity data, not the Vina ranking: MMV688179 is the better lead despite the weaker IC50, because a drug that also inhibits the human glucokinase is a hypoglycaemia risk, not a treatment.

### 4.3 The PAINS design constraint

All five compounds were PAINS-clean by the RDKit filter, including ebselen — the filter does not flag the benzisoselenazolone. That is a limit of the filter, not a clean bill of health: Milanes et al. explicitly note ebselen's known promiscuity, and its toxicity to *N. fowleri* (EC50 6.2 μM) may or may not come from NfGlck inhibition. Any future NfGlck programme must test ebselen's mechanism directly — enzyme inhibition, redox activity and off-target binding — rather than trusting a PAINS-clean result.

### 4.4 Testable hypotheses

1. **Single-assay re-measurement:** re-assay MMV688271, MMV688179, ebselen, ML205 and SID162211080 against recombinant NfGlck under one protocol, confirming the Table 2 values and adding the human glucokinase counter-screen for each.
2. **ATP-site re-dock:** re-dock the same compounds at the AMPPNP centroid [75.59, 43.70, 7.43]. If the isomers separate there, the glucose-site centre was the problem; if they do not, the scoring function is.
3. **Selenium-capable docking:** dock ebselen with a ligand-preparation route that handles selenium, and test whether its score matches its 0.88 μM potency or confirms it as a promiscuous binder.
4. **Amoeba killing assay:** test MMV688179 and MMV688271 against *N. fowleri* trophozoites in culture. Milanes et al. found neither Pathogen Box compound toxic to *Naegleria* at 10 μM — a more potent analogue is needed before any cell activity can be expected, and only the killing assay can show it.

### 4.5 The 8–12-week validation plan

Weeks 1–2: recombinant NfGlck expression and the single-assay IC50 panel, including SID162211080 and the human counter-screen (hypothesis 1). Weeks 3–4: ATP-site re-dock and selenium-capable ebselen docking (hypotheses 2–3). Weeks 5–8: trophozoite killing assays for the two MMV isomers and ebselen, plus blood–brain barrier permeability assessment — a PAM drug must reach the brain, and no docking score measures that (hypothesis 4). Weeks 9–12: if any compound kills trophozoites below 10 μM and spares the human enzyme, a first mouse PAM tolerability run — only with ethics approval and only after the biochemical and cell data hold. Total cost is a single enzyme-assay campaign, not a drug programme.

## 5. Limitations

1. **No laboratory data.** No enzyme assay, amoeba killing assay, animal or clinical result. Every conclusion is a computational association.
2. **Hand-built benchmark set.** ChEMBL has no NfGlck target, so the set is five compounds from one paper's table, not a database screen.
3. **Ebselen undockable.** The second-most-potent inhibitor cannot be scored by this pipeline because RDKit's UFF typer rejects selenium.
4. **Centre uncertainty.** The glucose site was chosen over the ATP site; the two most potent compounds are ATP-mixed inhibitors and may bind elsewhere.
5. **Narrow potency range.** The docked inhibitors span 0.70–2.02 μM — a 3-fold range worth ~0.6 kcal/mol, smaller than Vina's noise.
6. **Self-dock control untested.** Glucose was not re-docked into 6DA0, so the pocket's self-consistency is assumed, not shown.
7. **No blood–brain barrier assessment.** A PAM drug must cross into the brain; nothing in this paper measures that.
8. **Islamic-canon limit.** The full canon is not digitised; the sweep covered the available digitised works relevant to stewardship, and gaps are named rather than filled.

## 6. Conclusion

On the 2.2 Å *Naegleria* glucokinase structure 6DA0, Vina ranks the published inhibitors with Spearman ρ = +0.50 (n = 3): the ends of the list are right, but the two isomers MMV688271 (0.70 μM) and MMV688179 (2.02 μM) score 0.37 kcal/mol apart — inside the noise — and the inactive ML205 sits only 1.70 kcal/mol behind the best active, also inside the noise. Ebselen, the second-most-potent inhibitor at 0.88 μM, could not be docked at all: the pipeline's ligand preparation fails on selenium. And before any of that, the pipeline targeted the wrong enzyme entirely — human maltase-glucoamylase instead of the amoeba glucokinase — because ChEMBL has no NfGlck target. One memorable number: **0.37 kcal/mol** — the margin by which docking separates two isomers that differ 3-fold in potency, a margin smaller than the noise. Docking must not gate NfGlck selection until a single-assay re-measurement, an ATP-site re-dock and a selenium-capable preparation settle whether the method can see this target at all.

## 7. Policy implications

**Decision-maker:** the Sindh Health Department and the National Institute of Health, Islamabad, jointly with the Karachi Water and Sewerage Board. **Decision:** fund a single-assay NfGlck inhibitor programme — enzyme panel, human counter-screen and trophozoite killing assay — before any computationally selected compound is called a PAM drug candidate, and require a selenium-capable docking check for any panel containing selenium compounds. **Exact change:** add two lines to the provincial research-funding checklist for neglected-disease drug discovery — "target identity verified against the organism, not the pipeline's first match, attached" and "all panel compounds docked, with failures listed, not silently dropped" — and refuse funding for any candidate whose only evidence is a docking score. **Reversal condition:** if an ATP-site re-dock separates the MMV isomers by more than 2 kcal/mol and a selenium-capable preparation scores ebselen consistently with its 0.88 μM potency, docking may be used as a pre-screen, with the assay still required before funding. The principle is *maslaha* (public benefit) under *hifz al-nafs* (preservation of life): Karachi has lost more than a hundred people to this amoeba in a decade, most of them after nothing more than washing their faces, and every rupee spent chasing a false docking lead is a rupee not spent on chlorination, on diagnostics, or on a drug that reaches the brain. The cost is one enzyme-assay campaign; the cost of skipping it is a pipeline full of molecules that score well and fail — and a city that keeps burying its dead.

## Acknowledgments

This manuscript was drafted with AI assistance (Lapis) under the direction of the author, who verified every citation and every number against its source. The docking computation was run with AutoDock Vina 1.2.7 on the 6DA0 structure; the LeadForge pipeline's target identification failed for this topic and is documented in §2.2. No laboratory work was performed. The author declares no conflicts of interest. This is an AI-assisted draft — NOT peer-reviewed, NOT published — and all claims require independent laboratory verification.

## References

1. Milanes JE, Suryadi J, Abendroth J, Van Voorhis WC, Barrett KF, Dranow DM, Phan IQ, Patrick SL, Rozema SD, Khalifa MM, Golden JE, Morris JC. Enzymatic and structural characterization of the *Naegleria fowleri* glucokinase. *Antimicrob Agents Chemother.* 2019;63(5):e02410-18. doi:10.1128/AAC.02410-18. PMID: 30783001.
2. Kassu M, Parvatkar PT, Milanes J, Monaghan NP, Kim C, Dowgiallo M, Zhao Y, Asakawa AH, Huang L, Wagner A, Miller B, Carter K, Barrett KF, Tillery LM, Barrett LK, Phan IQ, Subramanian S, Myler PJ, Van Voorhis WC, Leahy JW, Rice CA, Kyle DE, Morris J, Manetsch R. Shotgun kinetic target-guided synthesis approach enables the discovery of small-molecule inhibitors against pathogenic free-living amoeba glucokinases. *ACS Infect Dis.* 2023;9:2190–2201. doi:10.1021/acsinfecdis.3c00284.
3. *Naegleria fowleri* in saline waters: emerging threat of primary amebic meningoencephalitis in Karachi. *Ann Med Surg.* 2025;87(11):7783–7784. doi:10.1097/MS9.0000000000003772.
4. Fatima H, Shaukat M. *Naegleria fowleri* strikes Karachi: a wake-up call for water safety. *J Pak Med Assoc.* 2025. (Letter to the editor; first 2025 fatality, 36-year-old woman, Gulshan-e-Iqbal, 23 February 2025.)
5. Sindh Health Department, via Dawn. Sindh sees fifth fatality from brain-eating amoeba as Karachi man dies in hospital. 13 September 2025. https://www.dawn.com/news/1941729/sindh-sees-fifth-fatality-from-brain-eating-amoeba-as-karachi-man-dies-in-hospital
6. Trott O, Olson AJ. AutoDock Vina: improving the speed and accuracy of docking with a new scoring function, efficient optimization, and multithreading. *J Comput Chem.* 2010;31(2):455–461. doi:10.1002/jcc.21334.
7. Mendez D, Gaulton A, Bento AP, et al. ChEMBL: towards direct deposition of bioassay data. *Nucleic Acids Res.* 2019;47(D1):D930–D940. doi:10.1093/nar/gky1075.
8. UniProtKB. Pipeline target identification for this topic returned accession A0A6A5BM07, "SIS domain-containing protein" (unreviewed), which is not the *N. fowleri* glucokinase; the 6DA0 structure carries no UniProt cross-reference in the RCSB record.
9. RCSB Protein Data Bank. Crystal structure of glucokinase (NfHK) from *Naegleria fowleri*. PDB 6DA0, 2.2 Å. https://www.rcsb.org/structure/6DA0
10. PubChem. Ebselen. CID 3194. https://pubchem.ncbi.nlm.nih.gov/compound/3194
11. PubChem. Miltefosine. CID 3599. https://pubchem.ncbi.nlm.nih.gov/compound/3599
12. Al-Ghazali. *Al-Mustasfa min 'ilm al-usul.* (Stewardship and preservation of life, *hifz al-nafs*.)
13. Al-Shatibi. *Al-Muwafaqat.* (Public benefit, *maslaha*, as a basis for policy.)

## Data availability

Docking results: `hidden_files/dock-HP-203-2026-12-06-6da0.json` (structure 6DA0, 2.2 Å; glucose centre 71.00, 54.57, 9.25; box 22.5 Å; Vina 1.2.7). Failed pipeline run (wrong target, human maltase-glucoamylase CHEMBL2074, no PDB found): `hidden_files/dock-HP-203-2026-12-06.json`. Compounds and sources: MMV688271, MMV688179, ebselen, ML205 (all Milanes et al. 2019, Table 2; SMILES from PubChem); miltefosine (PubChem CID 3599). SID162211080 (IC50 2.9 μM) was not docked — its PubChem SID is not resolvable and no SMILES is available from a verified source.
