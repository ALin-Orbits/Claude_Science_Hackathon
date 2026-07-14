"""
Step 12 — Grade >=3 organ-system toxicity coverage probe across the shortlist drugs.

OUTPUT : REVISION_safety_coverage_probe.csv
ENGINE ENV : python
INPUTS :
#   - master_candidate_table_final.csv (artifact dee9d69c-b866-4c10-a644-01d4bf9a1a06)
#   - track1_monotherapy_selection.csv (artifact 3d2b0ef0-3726-4946-842a-9d45479099cd)
#   - track2_combination_selection.csv (artifact a7149c99-b9ad-430e-9e88-d419a7ffbdc8)
#   - label_probe_boxed.json (artifact a2a87e45-faee-467c-b112-3890c472fe50)
#   - label_probe_retry.json (artifact f0d0b06c-78f0-43cd-af4e-0a5e055737bf)
#   - safety_drug_universe.json (artifact bac67a2c-1ec5-40eb-9865-0096dd3759f2)
#   - REVISION_track1_NATsensitizers_deliverable_n48.csv (artifact 297c85ab-a5bc-452a-9e0e-5f4dabf19261)
#   - leadingedge_druggable_targets.csv (artifact 1e92eb26-a983-4eed-8a70-8b62644087aa)
#   - Table_S4.csv (artifact 21e000bc-46b0-4697-81c1-03c5cd8e5ec7)
#   - kinase_functional_annotation_v2.csv (artifact 266a732b-0816-4ce5-b89f-36beefdadd24)
#   - candidate_kinases_crc_history_v2.csv (artifact 51ee2774-8bb8-47c0-8aa2-17c9114c8344)
#   - CRISPRGeneEffect.csv (artifact 72d5851a-02d6-4366-80a7-911a92cf0402)
#   - kinase_driver_frequency_v2.csv (artifact 747ec34b-cf9f-41b1-b530-bdac5a0d4837)
#   - fgsea_hallmark_GSE209746_MSSonly.csv (artifact 816e536d-61fd-4f32-9796-171d29b90f9b)
#   - nullmodel_results_v2.json (artifact 98f667e9-4614-4c3c-91c1-7ad63638c86d)
#   - kinase_coverage_v2.csv (artifact a61f93b3-1e8c-4adb-af28-0bdaa3ee09ff)
#   - pMMR_LARC_two_engine_manuscript.html (artifact cd7c783a-8ca7-47bc-8724-f0f1c2063b29)
#   - metaPCNA_venet2011_129genes.csv (artifact e3de5a17-2cee-416e-a2e4-9c702aa7c3f4)
#   - ribociclib_rescue.json (artifact 61284f84-9278-485d-8368-f3e3ed181f9f)

Reconstructed from Claude Science artifact lineage (version e7392b48-0097-4262-8623-71c1dbfb1223).
Part of: Resistance-Anchored Drug Repurposing for pMMR LARC (two-engine study).
"""

import json
import pandas as pd

# Load data
out = json.load(open('data/label_probe_boxed.json'))
retry = json.load(open('data/label_probe_retry.json'))
u = json.load(open('data/safety_drug_universe.json'))

s1 = set(u["track1"])
s2 = set(u["track2"])

# merge retry recoveries
for d, v in retry.items():
    if v.get("via"):
        out[d] = {"total": 1, "boxed": v["boxed"], "has_AR_section": "adverse_reactions" in v["sections"],
                  "has_CI_section": "contraindications" in v["sections"], "warning_sections": v["sections"], "recovered_via": v["via"]}

rows = []
for d in u["union"]:
    o = out[d]
    found = o.get("total", 0) > 0
    rows.append({"drug": d, "track": "both" if d in s1 & s2 else ("T1" if d in s1 else "T2"),
                 "label_found": found, "boxed": o.get("boxed") if found else None,
                 "has_AR": o.get("has_AR_section") if found else False})

df = pd.DataFrame(rows)

# Rescue ribociclib from DailyMed data
rb = json.load(open('data/ribociclib_rescue.json'))
m = df.drug == "Ribociclib"
df.loc[m, "label_found"] = True
df.loc[m, "boxed"] = rb["boxed"]
df.loc[m, "has_AR"] = rb["has_AR"]
df.loc[m, "label_source"] = "DailyMed (openFDA index gap)"
df["label_source"] = df.get("label_source", "openFDA")
df.loc[df["label_source"].isna(), "label_source"] = "openFDA"

df.to_csv("REVISION_safety_coverage_probe.csv", index=False)
