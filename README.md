Resistance-Anchored Drug Repurposing for pMMR Locally Advanced Rectal Cancer
Built with Claude: Life Sciences Hackathon — Researcher Track

The question
Most locally advanced rectal cancers are mismatch-repair proficient (pMMR) and, unlike the MMR-deficient minority that responds to immunotherapy, have no molecularly-guided treatment option. For these patients, everything rides on chemoradiation achieving a complete response — the condition for organ preservation instead of surgery. Rather than design a new molecule, we ask whether a drug that already exists could help, chosen on principled biological grounds.

The approach
We anchor drug nomination to the transcriptional program of chemoradiation resistance — the genes that separate non-responders from responders in a neoadjuvant rectal cohort (GSE209746, pMMR subset). Two methodologically independent engines read this same anchor:

Engine A — pathway breadth: nominates drugs whose direct target is a resistance-program gene (any drug class; recovers standard-of-care as a sanity check).
Engine B — measured engagement: nominates kinase inhibitors by measured biochemical binding (≥70% inhibition across 51 colorectal-relevant kinases; KiRHub matrix).
The engines nominate 287 clinically-available drugs (185 Engine A, 89 Engine B, 13 on both). A permutation test shows the resistance anchor is more colorectal-selectively essential than all 1,000 size-matched random gene sets (p = 0.001) — i.e. non-arbitrary. FDA product-label safety filtering (boxed warnings, Grade ≥3 organ toxicity) distills the candidates into two evidence-graded, safety-ranked shortlists of 44 drugs each — combination sensitizers and monotherapy candidates — for functional testing in a patient-derived organoid biobank (400+ pMMR rectal samples).

Data sources (11 public resources)
GEO (GSE209746) · MSigDB Hallmark · KiRHub kinase matrix · GDSC2 · PRISM · DepMap CRISPR (24Q4) · LINCS L1000 · FAERS · FDA product labels · ClinicalTrials.gov · cBioPortal

Key results
287 resistance-anchored, clinically-available drug candidates
Resistance anchor validated non-arbitrary (permutation p = 0.001)
44 + 44 safety-ranked shortlists ready for organoid screening
Cross-engine convergence: 9 drugs on both lists meet at 4 shared resistance targets (MET, CDK4, IRAK1, PRKCD)
How Claude was used
This project ran the entire scientific method through Claude Science: plan (from one clinical question) → build (both nomination engines) → wrangle (11 datasets into one pipeline) → reason (tiering, null model, safety logic) → draft (the manuscript) → review (Claude as a critical peer reviewer that exposed over-reaching claims) → revise (rebuilt figures, added the permutation null model, tightened every claim).

Repository contents
File	Description
two_engine_manuscript.html	Full manuscript, self-contained (opens in any browser)
master_candidate_table.csv	287 drugs × mechanism, engine provenance, efficacy axes, safety tier
clinical_trials_crc_evidence.csv	Prior CRC/rectal trial history + discontinuation reasons
organoid_screen_design.md	Functional validation screen design
figures/	Five publication figures (resistance anchor, two engines, convergence, landscape, shortlists)
demo_script.md	3-minute demo narration
Scope & limitations
This is a computational prioritization study. The hypothesis concerns the validity of the prioritization strategy, not organoid activity — the organoid screen is downstream future work. Trial-history context spans colorectal cancer broadly and is not restricted to the pMMR LARC population. Metastatic disease is out of scope.

License
Released under the MIT License (see LICENSE).
