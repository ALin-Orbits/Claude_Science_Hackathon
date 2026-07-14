"""
Step 06 — Derive the ordinal safety tiers used to rank candidates within each track.

OUTPUT : REVISION_safety_tiers.csv
ENGINE ENV : python
INPUTS :
#   - REVISION_safety_coverage_probe.csv (artifact e7392b48-0097-4262-8623-71c1dbfb1223)
#   - safety_drug_universe.json (artifact bac67a2c-1ec5-40eb-9865-0096dd3759f2)
#   - ribociclib_rescue.json (artifact 61284f84-9278-485d-8368-f3e3ed181f9f)
#   - leadingedge_druggable_targets.csv (artifact 1e92eb26-a983-4eed-8a70-8b62644087aa)
#   - Table_S4.csv (artifact 21e000bc-46b0-4697-81c1-03c5cd8e5ec7)
#   - kinase_functional_annotation_v2.csv (artifact 266a732b-0816-4ce5-b89f-36beefdadd24)
#   - candidate_kinases_crc_history_v2.csv (artifact 51ee2774-8bb8-47c0-8aa2-17c9114c8344)
#   - 41586_2019_1186_MOESM10_ESM.xlsx (artifact 6c78d74f-a25f-4fd1-8146-581d7ed73e19)
#   - CRISPRGeneEffect.csv (artifact 72d5851a-02d6-4366-80a7-911a92cf0402)
#   - kinase_driver_frequency_v2.csv (artifact 747ec34b-cf9f-41b1-b530-bdac5a0d4837)
#   - fgsea_hallmark_GSE209746_MSSonly.csv (artifact 816e536d-61fd-4f32-9796-171d29b90f9b)
#   - kinase_alteration_frequency.csv (artifact 9191b830-7aba-41fb-b11f-b72cd79dd9e1)
#   - nullmodel_results_v2.json (artifact 98f667e9-4614-4c3c-91c1-7ad63638c86d)
#   - Model.csv (artifact 9ec116ea-a2cc-4164-851a-e5ed962a6cc9)
#   - kinase_coverage_v2.csv (artifact a61f93b3-1e8c-4adb-af28-0bdaa3ee09ff)
#   - pMMR_LARC_two_engine_manuscript.html (artifact cd7c783a-8ca7-47bc-8724-f0f1c2063b29)
#   - metaPCNA_venet2011_129genes.csv (artifact e3de5a17-2cee-416e-a2e4-9c702aa7c3f4)
#   - drug_label_sections.json (artifact 08df49f8-559a-4145-b66b-50d48407f54f)
#   - boxed_organ_systems.json (artifact 99aa3f79-cdeb-4c4a-8d52-36dddcb64e87)

Reconstructed from Claude Science artifact lineage (version 4c1050f0-05d5-4996-bd6a-44b8c8030d72).
Part of: Resistance-Anchored Drug Repurposing for pMMR LARC (two-engine study).
"""

import json
import re
import pandas as pd

# Load required data
data = json.load(open("data/drug_label_sections.json"))
box_sys = json.load(open("data/boxed_organ_systems.json"))
cov = pd.read_csv("data/REVISION_safety_coverage_probe.csv")
u = json.load(open("data/safety_drug_universe.json"))
s1 = set(u["track1"])
s2 = set(u["track2"])
CRT_OVERLAP = {"gastrointestinal", "hematologic", "dermatologic", "cardiac", "hepatic", "renal", "genitourinary"}
no_label = set(cov[~cov.label_found].drug)
rb = json.load(open("data/ribociclib_rescue.json"))

# Fix box_sys for metformin and lithium
box_sys["Metformin"] = ["metabolic"]
box_sys["Lithium"] = ["neurologic"]

def boxed(d):
    return rb["boxed"] if d == "Ribociclib" else data.get(d, {}).get("has_boxed")

def systems(d):
    return [] if d == "Ribociclib" else box_sys.get(d, [])

def tier_t1(d):
    if d in no_label:
        return ("Tier 3", "Insufficient data", "no recoverable FDA label")
    if boxed(d):
        ov = sorted(set(systems(d)) & CRT_OVERLAP)
        if ov:
            return ("Tier 4", "Danger in combination", f"boxed warning in CRT-overlapping system(s): {','.join(ov)}")
        return ("Tier 2", "Caution", f"boxed warning, non-overlapping ({','.join(systems(d))})")
    return ("Tier 1", "Acceptable", "no boxed warning")

def tier_t2(d):
    if d in no_label:
        return ("Tier 3", "Insufficient data", "no recoverable FDA label")
    if boxed(d):
        return ("Tier 2", "Caution", f"boxed warning ({','.join(systems(d))}) — monotherapy, heavy downgrade")
    return ("Tier 1", "Acceptable", "no boxed warning")

rows = []
for d in sorted(s1 | s2):
    src = "DailyMed:" + rb["setid"] if d == "Ribociclib" else ("openFDA:" + str(data.get(d, {}).get("set_id")) if d in data else "no_label")
    if d in s1:
        t = tier_t1(d)
        rows.append(dict(drug=d, track="Track 1", tier=t[0], tier_name=t[1], basis=t[2],
                         boxed=boxed(d), boxed_systems=",".join(systems(d)), source=src))
    if d in s2:
        t = tier_t2(d)
        rows.append(dict(drug=d, track="Track 2", tier=t[0], tier_name=t[1], basis=t[2],
                         boxed=boxed(d), boxed_systems=",".join(systems(d)), source=src))

tt = pd.DataFrame(rows)
tt.to_csv("REVISION_safety_tiers.csv", index=False)
