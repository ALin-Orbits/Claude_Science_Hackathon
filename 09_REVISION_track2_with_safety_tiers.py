"""
Step 03 — Identify cross-engine convergence — drugs nominated by both engines and the shared resistance targets they meet at.

OUTPUT : convergence_annex.csv
ENGINE ENV : python
INPUTS :
#   - overlapping_kinase_inhibitors.csv (artifact 3788a34f-08b2-4283-9b0a-9c373bced0d5)
#   - lincs_reversal_universe.csv (artifact d7a516de-c49f-4453-8383-022ab7e9a335)
#   - master_candidate_table_v1.csv (artifact 67d6bc0f-fa29-4c2e-a998-1407e3ed4aad)
#   - pathway_nominated_drugs_raw.csv (artifact 144427a0-49a8-4f6e-8d13-c454e7b74947)
#   - ranked_monotherapy.csv (artifact 9618359e-8168-43ed-b0dc-815d768e6f41)
#   - pathway_nominated_expansion_list.csv (artifact 98720dec-18bb-436e-8582-f7a1895190e2)

Reconstructed from Claude Science artifact lineage (version 7b3b7932-27a5-4bab-9046-e19ab341efa5).
Part of: Resistance-Anchored Drug Repurposing for pMMR LARC (two-engine study).
"""

import pandas as pd, numpy as np

ov = pd.read_csv('data/overlapping_kinase_inhibitors.csv')
m3 = pd.read_csv('data/master_candidate_table_v2.csv')
lincs = pd.read_csv('data/lincs_reversal_universe.csv')

lincs["_k"]=lincs["drug"].str.lower().str.strip()
lincs_map = lincs.set_index("_k")
m3["_k"]=m3["drug"].str.lower().str.strip()

ov["_k"]=ov["drug"].str.lower().str.strip()
annex=[]
for _,r in ov.iterrows():
    k=r["_k"]; mr=m3[m3["_k"]==k]
    has_cell = bool(mr["B_has_cellline_data"].iloc[0]) if len(mr) and not pd.isna(mr["B_has_cellline_data"].iloc[0]) else False
    gdsc = mr["B_gdsc_median_AUC"].iloc[0] if len(mr) else np.nan
    prism= mr["B_prism_median_AUC"].iloc[0] if len(mr) else np.nan
    in_lincs = k in lincs_map.index
    ncs = lincs_map.loc[k,"NCS_all_best"] if in_lincs else np.nan
    reverses = bool(lincs_map.loc[k,"reverses_HT29"]) if in_lincs else False
    orth=[]
    if has_cell: orth.append("cell-line")
    if in_lincs and (pd.notna(ncs) and ncs<0): orth.append("LINCS-reversal")
    indep = "orthogonal ("+"+".join(orth)+")" if orth else "target-link only (shares resistance signature)"
    annex.append({"drug":r["drug"],"convergence_type":r["convergence_type"],
                  "kinase_primary_targets":r["kinase_primary_targets"],
                  "pathway_LEtargets":r["pathway_LEtargets"],
                  "convergence_note":r["convergence_note"],
                  "engineB_has_cellline":has_cell,"gdsc_AUC":gdsc,"prism_AUC":prism,
                  "in_LINCS":in_lincs,"LINCS_NCS_best":ncs,"LINCS_reverses_HT29":reverses,
                  "independence_grade":indep})
annex=pd.DataFrame(annex).sort_values(["convergence_type","independence_grade","drug"])
annex.to_csv("convergence_annex.csv",index=False)
