# A CK2 Inhibitor Ties the Best Lead at DYRK1A: Harmine, Leucettine L41 and Pipeline Leads Within Noise (3ANR)

> **AI-assisted draft — NOT peer-reviewed, NOT published. All claims require independent laboratory verification. Do not cite as established evidence.**

**Author:** Zubair Ali, Pharm-D student, Shaheed Mohtarma Benazir Bhutto Medical University (SMBBMU), Larkana, Pakistan
**Drafting assistant:** Lapis (AI)
**Date:** 26 December 2026
**Series:** Daily Health Papers (computational benchmark series)

## Abstract

Dual specificity tyrosine-phosphorylation-regulated kinase 1A (DYRK1A), encoded on chromosome 21, is a dosage-sensitive kinase implicated in Down syndrome neurodevelopment and in pancreatic beta-cell replication; no DYRK1A inhibitor is approved. We asked whether a standard automated docking pipeline can benchmark DYRK1A ligands against harmine. Identity audit passed: UniProt Q13627 (human DYRK1A), ChEMBL CHEMBL2292 (single-protein component Q13627). The benchmark used PDB 3ANR, the 2.6 Å human DYRK1A/harmine complex, centred on the co-crystallised harmine (HRM, chain A) with the phosphotyrosine residues (PTR 321) excluded from centre selection. Docking gave pipeline lead CHEMBL5093650 −10.86 kcal/mol, lead CHEMBL5575589 −10.78, silmitasertib −10.78, leucettine L41 −10.37, harmine −9.24, −9.24 and −9.16 in triplicate, and metformin −4.74 as negative control. Silmitasertib is a casein kinase 2 (CK2) inhibitor, the wrong kinase, yet it ties the second-best lead and beats harmine by about 1.5 kcal/mol. All lead, class-inhibitor and wrong-kinase scores sit within or near Vina's ±1–2 kcal/mol noise, so the table cannot rank DYRK1A potency or kinome selectivity. The claim would be refuted if a single-format DYRK1A kinase assay, with a CK2 counter-screen, reproduced the docked order with silmitasertib inactive at DYRK1A and harmine the weakest inhibitor tested.

**Keywords:** DYRK1A; harmine; leucettine L41; silmitasertib; Down syndrome; beta cell; molecular docking; AutoDock Vina; benchmark

---

## 1. Introduction

DYRK1A is a dual-specificity kinase that autophosphorylates on tyrosine and phosphorylates serine/threonine residues on substrates involved in neurodevelopment, tau biology and cell-cycle control. Because the gene sits in the Down syndrome critical region of chromosome 21, its 1.5-fold dosage increase in trisomy 21 makes it a long-standing therapeutic target for cognitive phenotypes, and selective DYRK1A inhibitors have been developed and structurally characterised for that purpose [1]. The same kinase restrains pancreatic beta-cell replication: harmine, a beta-carboline DYRK1A inhibitor, induces human beta-cell proliferation, and combined inhibition of DYRK1A with SMAD and trithorax pathways synergises to drive robust replication in adult human beta cells [2]. Leucettine L41, derived from a marine sponge alkaloid, is a DYRK1A/CLK-family inhibitor with co-crystal structures and neuroprotective properties in preclinical models [3]. None of these compounds is an approved drug; harmine itself is a research tool with known off-target pharmacology, including monoamine oxidase inhibition. Silmitasertib, by contrast, is a clinical-stage inhibitor of casein kinase 2 (CK2), a different kinase, included here as a wrong-kinase control. A docking pipeline that reports a new DYRK1A lead owes a comparison against these compounds under one protocol — including the control that should score poorly if the protocol has any kinase specificity.

**Hypothesis (falsifiable).** A standard automated docking pipeline — UniProt/ChEMBL target resolution, similarity-ranked leads, AutoDock Vina at the co-crystallised ligand site — can benchmark DYRK1A ligands against harmine well enough to prioritise compounds for experimental testing. **Causal identification: association only.** Docking scores are computational associations with one structure; they cannot establish binding, kinase inhibition, selectivity, neuroprotection, beta-cell replication, or safety.

## 2. Methods

### 2.1 Literature basis

The workspace daily research digest ends 14 November 2026; that gap is stated, not filled. This paper is drafted from targeted Europe PMC, RCSB PDB, ChEMBL, UniProt and PubChem checks performed on 26 December 2026 plus the computation below. Every reference was verified against its Europe PMC, RCSB or publisher record on that date; no citation, PMID or DOI is invented. The Islamic-canon sweep required by this series found no classical work addressing DYRK1A, Down syndrome kinase biology or beta-cell regeneration; the policy section therefore cites the classical principle only, and names this gap rather than filling it.

### 2.2 Pipeline run and audit

The LeadForge pipeline was run on 26 December 2026 in pipeline-only mode (steps 1–6; docking done separately at the audited centre below) with target "Dual specificity tyrosine-phosphorylation-regulated kinase 1A (DYRK1A)" and query compound harmine (PubChem CID 5280953). Identity audit passed. UniProt resolved to Q13627, human DYRK1A. ChEMBL target CHEMBL2292 was verified live as the single-protein target "Dual specificity tyrosine-phosphorylation-regulated kinase 1A", *Homo sapiens*, with sole component Q13627. Thirty-six bioactivities were retrieved and 26 leads ranked; the top distinct leads were CHEMBL5093650 (similarity 0.151) and CHEMBL5575589 (0.239), ChEMBL-recorded DYRK1A actives whose recorded assay values were not relied upon here. Their low similarity to harmine is itself a finding: the ranked list is dominated by larger, dissimilar chemotypes, so "harmine-like lead" would be a false description of either compound.

### 2.3 Benchmark re-dock with class and wrong-kinase controls

Structure 3ANR is the human DYRK1A/harmine complex at 2.6 Å, from the study that developed a selective DYRK1A inhibitor for Down syndrome [1]. HETATM audit: the file contains four chains, each with co-crystallised harmine (HRM) and a phosphotyrosine residue PTR 321 from DYRK1A autophosphorylation. The grid centre (7.33, 27.13, 11.96) is the chain-A harmine centroid; PTR groups are modified residues and were excluded from centre selection — centring on PTR would have benchmarked the activation loop, not the ATP pocket. Compounds: harmine (query, docked three times); the two pipeline leads above; leucettine L41 (CID 135398522), a DYRK1A/CLK inhibitor co-crystallised in 4AZE [3]; silmitasertib (CID 24748573), a CK2 inhibitor included deliberately as wrong-kinase control; and metformin (CID 4091) as negative control. Protocol: AutoDock Vina 1.2.7, 22.5 Å cubic box, exhaustiveness 8, three poses, best reported; identical for every compound. RDKit PAINS (A/B/C) and descriptors were computed for all; no compound triggered a PAINS alert. Lead CHEMBL5575589 carries one Lipinski violation (logP 5.06).

### 2.4 Honesty limits

Vina scores carry roughly ±1–2 kcal/mol noise; harmine's triplicate scores (−9.24, −9.24, −9.16) show tight reproducibility, which is not the same as accuracy. The receptor is one rigid conformation crystallised with harmine itself, so the pocket shape may favour harmine-like poses; ATP competition, DYRK1B and CLK-family selectivity, kinome-wide off-targets, blood–brain barrier penetration, and the dosage-sensitive biology that makes DYRK1A inhibition a narrow-window intervention in Down syndrome are all unmodelled. Harmine's own off-targets mean it is a benchmark compound, not a clinical anchor. No binding, cellular, animal or human data were generated.

## 3. Results

| Compound | Role | Vina (kcal/mol) | MW | logP | PAINS |
|---|---|---|---|---|---|
| CHEMBL5093650 | pipeline lead, similarity 0.151 | −10.86 | 366.4 | 3.80 | none |
| CHEMBL5575589 | pipeline lead, similarity 0.239 | −10.78 | 385.4 | 5.06 | none |
| Silmitasertib | CK2 inhibitor (wrong kinase) | −10.78 | 349.8 | 4.88 | none |
| Leucettine L41 | DYRK1A/CLK inhibitor | −10.37 | 307.3 | 2.35 | none |
| Harmine | DYRK1A inhibitor (query, three docks) | −9.24 / −9.24 / −9.16 | 212.3 | 3.03 | none |
| Metformin | negative control | −4.74 | 129.2 | −1.24 | none |

The headline is the wrong-kinase control. Silmitasertib, developed against CK2, docks at DYRK1A at −10.78 kcal/mol — tied with the second pipeline lead, ahead of leucettine L41, and about 1.5 kcal/mol ahead of harmine, the compound whose experimental complex defines the grid. A protocol that cannot separate a CK2 inhibitor from DYRK1A inhibitors at the DYRK1A pocket has no demonstrated kinase specificity in this table, whatever it says about individual leads. Size is part of the explanation: harmine (MW 212.3) is by far the smallest inhibitor docked, and every compound that beats it is 95–173 Da heavier; Vina scores reward buried hydrophobic surface, so a small rigid beta-carboline starts with a structural handicap in its own pocket. On the ±1–2 kcal/mol yardstick, both leads, silmitasertib and leucettine L41 are indistinguishable from each other, and harmine's apparent deficit is at the edge of noise, not a potency ranking. What docking does show is coarse separation from the small negative control metformin (−4.74), as expected from size alone. The honest claim template is: "CHEMBL5093650 and CHEMBL5575589 docked within noise of leucettine L41 and a CK2 inhibitor at 3ANR; DYRK1A inhibition and selectivity are untested."

## 4. Discussion

The reframe is that this benchmark's most useful row is its control, not its lead. Kinase ATP pockets are homologous by design, and DYRK1A, CLK and CK2 inhibitors share flat heteroaromatic chemotypes; a single-structure docking score therefore measures pocket compatibility, which many kinase inhibitors possess, rather than the selectivity that DYRK1A drug development actually struggles with [1,3]. That struggle is the real pharmacology: a Down syndrome therapy must normalise a 1.5-fold dosage excess without abolishing DYRK1A function, in brain, over years, while a beta-cell therapy must drive replication without off-target proliferation [2]. No row in this table speaks to either window. Two correctable choices contribute to the flat result. First, raw scores favour large lipophilic molecules, so lead claims should be reported with molecular weight, or as size-normalised efficiency, before the word "better" is used; by that measure harmine is the most efficient compound in the table, not the weakest. Second, the pipeline leads have low similarity to the query (0.151 and 0.239), so similarity ranking did not retrieve harmine analogues but unrelated larger actives, whose scores cannot be read as scaffold improvements. Neither correction rescues a ranking claim on its own. The leads are ChEMBL-recorded actives, which is a reason to test them in a kinase assay, not a reason to call them candidates.

Testable hypotheses: (i) in a single-format DYRK1A kinase assay, harmine and leucettine L41 inhibit DYRK1A while silmitasertib is substantially weaker, reversing the docked specificity order; (ii) CHEMBL5093650 and CHEMBL5575589 inhibit DYRK1A no more potently than harmine once size is accounted for; (iii) DYRK1B, CLK1 and CK2 counter-screens separate the leads from silmitasertib in a way the single-structure scores cannot. An 8–12-week validation path for a university biochemistry laboratory: weeks 1–3, establish a DYRK1A kinase assay with harmine and leucettine L41 controls; weeks 4–7, dose–response for the two leads; weeks 8–10, CK2, DYRK1B and CLK1 counter-screens including silmitasertib; weeks 11–12, write up with the wrong-kinase control stated in the abstract. Only a selective DYRK1A inhibitor earns further work.

## 5. Limitations

1. One rigid DYRK1A conformation (3ANR, 2.6 Å) crystallised with harmine; pocket bias toward harmine-like poses is possible and unquantified.
2. A CK2 inhibitor tied the second-best lead at DYRK1A; kinase specificity of this protocol is not demonstrated.
3. Raw Vina scores favour large molecules; harmine (MW 212.3) is the smallest inhibitor docked and finishes last among inhibitors in its own pocket.
4. Pipeline leads have low similarity to harmine (0.151, 0.239); they are not harmine analogues and must not be described as such.
5. DYRK1B/CLK selectivity, kinome off-targets, brain penetration and the narrow dosage window in Down syndrome cannot be inferred from docking.
6. Harmine and leucettine L41 are investigational tools; no approved DYRK1A inhibitor exists to anchor the scale.
7. No laboratory data of any kind were generated; nothing here is evidence of binding, inhibition, selectivity, efficacy or safety.
8. The literature sweep is targeted, not systematic, and the workspace digest gap after 14 November 2026 is unfilled. No classical Islamic work addresses DYRK1A; that gap is named, not filled.

## 6. Conclusion

At an audited DYRK1A centre, pipeline leads, a class inhibitor and a CK2 inhibitor all dock within or near noise of each other, and the CK2 inhibitor beats the co-crystallised DYRK1A inhibitor. That control row is the yardstick every claim from this protocol must clear. Docking is triage, not proof; the kinase assay, with its counter-screens, decides.

## 7. Policy implications

**Decision-maker:** the Director General, Pakistan National Institute of Health (NIH), with the Higher Education Commission (HEC). **Exact change:** require publicly funded computational drug-discovery reports on kinase targets to dock a wrong-kinase control inhibitor under the same protocol, to report molecular weight and query similarity beside every lead claim, and to state the control's score next to any lead presented as selective. **Reversal condition:** if independent audits show wrong-kinase controls and size/similarity reporting are routine, the requirement can be retired. The principle is *hifz al-'aql* (protection of intellect) alongside *hifz al-nafs* (protection of life): families of children with Down syndrome, for whom DYRK1A inhibition is a real but narrow-window hope [1], and patients with diabetes awaiting beta-cell regenerative therapy [2], are harmed by inflated selectivity claims that divert scarce laboratory resources. Al-Ghazali, in *Al-Mustasfa min 'ilm al-usul*, grounds the purposes of the law in safeguarding "their faith, their life, their intellect, their posterity and their wealth" (read in translated excerpt; the classical text supplies the principle, not a precedent for neurodevelopmental policy, and no classical authority addressed DYRK1A). Honest control reporting is how that safeguarding is done in a laboratory budget.

## Acknowledgments

Drafting assistance was provided by Lapis, an AI system, which also ran the computational pipeline under the author's direction. The author reviewed and is responsible for all claims. No funding was received. No laboratory work was performed.

**AI disclosure:** This manuscript was drafted with AI assistance and is not peer-reviewed. All quantitative claims trace to the cited literature or to the computation described in Methods, whose raw outputs are retained in the project workspace.

## References

1. Ogawa Y, Nonaka Y, Goto T, Ohnishi E, Hiramatsu T, Kii I, et al. Development of a novel selective inhibitor of the Down syndrome-related kinase Dyrk1A. *Nature Communications*. 2010. doi:10.1038/ncomms1090. PMID: 20981014.
2. Wang P, Karakose E, Liu H, Swartz E, Ackeifi C, Zlatanic V, et al. Combined inhibition of DYRK1A, SMAD, and trithorax pathways synergizes to induce robust replication in adult human beta cells. *Cell Metabolism*. 2019. doi:10.1016/j.cmet.2018.12.005. PMID: 30581122.
3. Tahtouh T, Elkins JM, Filippakopoulos P, Soundararajan M, Burgy G, Durieu E, et al. Selectivity, cocrystal structures, and neuroprotective properties of leucettines, a family of protein kinase inhibitors derived from the marine sponge alkaloid leucettamine B. *Journal of Medicinal Chemistry*. 2012. doi:10.1021/jm301034u. PMID: 22998443.
4. RCSB Protein Data Bank. 3ANR: human DYRK1A/harmine complex (2.6 Å). Accessed 26 December 2026.
5. UniProt Q13627 (human DYRK1A); ChEMBL target CHEMBL2292 (single-protein component Q13627) — verified live 26 December 2026.
6. PubChem compound records: harmine CID 5280953; leucettine L41 CID 135398522; silmitasertib CID 24748573; metformin CID 4091. Accessed 26 December 2026.

## Data availability

Pipeline and benchmark raw outputs (JSON), including the centre audit on chain-A harmine with PTR exclusion in 3ANR, are retained in the project workspace (`hidden_files/dock-HP-256-2026-12-26.json`, `dock-HP-256-2026-12-26-CORRECTED.json`) and are available from the author on request. No new experimental data were generated.
