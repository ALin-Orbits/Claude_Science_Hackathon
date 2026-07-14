"""
Step 10 — Engine B provenance — the 51 colorectal-relevant kinases and measured-engagement thresholds.

OUTPUT : REVISION_engineB_51kinase_panel_provenance.csv
ENGINE ENV : python
INPUTS :
#   - master_candidate_table_final.csv (artifact dee9d69c-b866-4c10-a644-01d4bf9a1a06)
#   - resistance_leadingedge_genes.csv (artifact 334f03df-2f09-486e-bd84-06457d35d99e)
#   - Table_S4.csv (artifact 21e000bc-46b0-4697-81c1-03c5cd8e5ec7)
#   - leadingedge_druggable_targets.csv (artifact 1e92eb26-a983-4eed-8a70-8b62644087aa)
#   - kinase_functional_annotation_v2.csv (artifact 266a732b-0816-4ce5-b89f-36beefdadd24)
#   - candidate_kinases_crc_history_v2.csv (artifact 51ee2774-8bb8-47c0-8aa2-17c9114c8344)
#   - kinase_driver_frequency_v2.csv (artifact 747ec34b-cf9f-41b1-b530-bdac5a0d4837)
#   - fgsea_hallmark_GSE209746_MSSonly.csv (artifact 816e536d-61fd-4f32-9796-171d29b90f9b)
#   - kinase_coverage_v2.csv (artifact a61f93b3-1e8c-4adb-af28-0bdaa3ee09ff)
#   - pMMR_LARC_two_engine_manuscript.html (artifact cd7c783a-8ca7-47bc-8724-f0f1c2063b29)

Reconstructed from Claude Science artifact lineage (version 951c3fba-7190-4538-9faa-9096eb4dc4fb).
Part of: Resistance-Anchored Drug Repurposing for pMMR LARC (two-engine study).
"""

import pandas as pd
import re
import numpy as np

let = pd.read_csv("data/leadingedge_druggable_targets.csv")
master = pd.read_csv("data/master_candidate_table_final.csv")
s4 = pd.read_csv("data/Table_S4.csv")

engB = master[master["provenance"].isin(["Engine B (kinase)", "both"])].copy()
s4cols_upper = {c.upper(): c for c in s4.columns[1:]}

def canon(col):
    c = col.upper()
    c = re.sub(r"_CYCLIN.*", "", c)
    for a, b in [("ABL2_ARG", "ABL2"), ("ERBB2_HER2", "ERBB2"), ("ERBB4_HER4", "ERBB4"), ("C_MET", "MET"),
                 ("C_KIT", "KIT"), ("FLT1_VEGFR1", "VEGFR1"), ("KDR_VEGFR2", "VEGFR2"), ("FLT4_VEGFR3", "VEGFR3"),
                 ("MTOR_FRAP1", "MTOR"), ("FAK_PTK2", "FAK"), ("CHK1", "CHEK1"), ("MEK1", "MAP2K1"), ("MEK2", "MAP2K2")]:
        c = c.replace(a, b)
    return c

def find_s4(tok):
    t = tok.upper()
    aliases = {"HER2": "ERBB2", "HER4": "ERBB4", "C-MET": "C_MET", "MET": "C_MET", "C-KIT": "C_KIT", "KIT": "C_KIT",
               "ABL": "ABL1", "BCR-ABL": "ABL1", "FLT-3": "FLT3", "ROS1": "ROS_ROS1", "TRKA": "NTRK1"}
    for cand in [t, aliases.get(t, t)]:
        if cand in s4cols_upper:
            return s4cols_upper[cand]
    return None

le_kin = set(let[let["is_kinase"] == True]["target_gene"].str.upper())
prim_all = set()
for s in engB["B_primary_targets"].dropna():
    for t in str(s).replace("/", ",").replace(";", ",").split(","):
        t = t.strip().upper()
        if t:
            prim_all.add(t)

resolved = {t: find_s4(t) for t in sorted(prim_all | le_kin) if find_s4(t)}
cols_use = sorted(set(resolved.values()))
s4_index_up = {r.upper(): r for r in s4["Compound"]}
present = [d for d in engB["drug"].tolist() if d.upper() in s4_index_up]
canon_map = {}
for oc in cols_use:
    canon_map.setdefault(canon(oc), []).append(oc)

H = pd.DataFrame(index=present, columns=sorted(canon_map), dtype=float)
for d in present:
    row = s4[s4["Compound"] == s4_index_up[d.upper()]].iloc[0]
    for ck, ocs in canon_map.items():
        vals = [100 - row[o] for o in ocs if o in row.index and pd.notna(row[o])]
        if vals:
            H.loc[d, ck] = max(vals)

keep = [c for c in H.columns if (H[c] >= 70).sum() >= 2]

le_kin_canon = {canon(x) for x in le_kin}
prim_canon = {canon(x) for x in prim_all}

recs = []
for k in sorted(keep):
    recs.append(dict(kinase=k,
        n_drugs_engage_ge70=int((H[k] >= 70).sum()),
        max_inhibition=float(H[k].max()),
        is_leadingedge_kinase=k in le_kin_canon,
        is_engineB_primary_target=k in prim_canon))

panel = pd.DataFrame(recs).sort_values("n_drugs_engage_ge70", ascending=False)
panel.to_csv("REVISION_engineB_51kinase_panel_provenance.csv", index=False)
