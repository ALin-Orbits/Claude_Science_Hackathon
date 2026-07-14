"""
Step 02 — Annotate each candidate drug with its mechanism/target class.

OUTPUT : master_with_mechanism.csv
ENGINE ENV : python
INPUTS :
#   - master_candidate_table_final.csv (artifact dee9d69c-b866-4c10-a644-01d4bf9a1a06)
#   - pathway_nominated_drugs_raw.csv (artifact 144427a0-49a8-4f6e-8d13-c454e7b74947)
#   - overlapping_kinase_inhibitors.csv (artifact 3788a34f-08b2-4283-9b0a-9c373bced0d5)
#   - master_candidate_table_v1.csv (artifact 67d6bc0f-fa29-4c2e-a998-1407e3ed4aad)
#   - ranked_monotherapy.csv (artifact 9618359e-8168-43ed-b0dc-815d768e6f41)
#   - pathway_nominated_expansion_list.csv (artifact 98720dec-18bb-436e-8582-f7a1895190e2)
#   - lincs_reversal_universe.csv (artifact d7a516de-c49f-4453-8383-022ab7e9a335)

Reconstructed from Claude Science artifact lineage (version a36f1cdb-f139-4771-8457-eb99dbbc4402).
Part of: Resistance-Anchored Drug Repurposing for pMMR LARC (two-engine study).
"""

import pandas as pd
import numpy as np

m = pd.read_csv("data/master_candidate_table_final.csv")

def base_mech(r):
    if r["in_engineB_kinase"]==True and pd.notna(r["B_drug_class"]):
        return ("kinase", r["B_drug_class"])
    hc = r["A_headline_class"]
    tc = r["A_target_class"]
    if pd.isna(hc): return ("unknown","Unclassified")
    kind = "kinase" if tc=="kinase-class" else "non-kinase"
    return (kind, hc)

m[["mech_kind","mech_raw"]] = m.apply(lambda r: pd.Series(base_mech(r)), axis=1)

harmonize = {
    "VEGFR/multi-TKI":"VEGFR / multi-TKI", "KRAS":"KRAS", "JAK":"JAK",
    "PI3K":"PI3K / mTOR", "mTOR":"PI3K / mTOR", "BCR-ABL":"BCR-ABL / SRC",
    "ALK/ROS1":"ALK / ROS1", "EGFR/HER (HER2)":"EGFR / HER2", "EGFR":"EGFR / HER2",
    "BTK":"BTK", "FGFR":"FGFR", "MEK":"MEK / RAF", "BRAF":"MEK / RAF", "RAF":"MEK / RAF",
    "CDK4/6":"CDK4/6", "FLT3":"FLT3", "MET":"MET", "Other/multi":"Other kinase",
    "Other kinase-class":"Other kinase", "Other kinase":"Other kinase",
    "Tubulin / ADC-payload":"Tubulin / ADC-payload",
    "Antimetabolite / DNA-pol":"Antimetabolite / DNA-pol",
    "Topoisomerase-I":"Topoisomerase",
    "Cholesterol synth (statin)":"Statin / lipid",
    "Anti-VEGF":"Anti-VEGF (biologic)",
    "HDAC":"HDAC / epigenetic", "p53-pathway (misc)":"p53 / MDM2",
    "Antibody/ADC (surface)":"Antibody / ADC (surface)",
    "HSP90":"HSP90 / proteostasis", "Proteasome":"Proteasome",
    "Cullin-RING/DDB1":"Cullin-RING / IMiD",
    "Other/uncurated":"Other / uncurated",
}
def clean(r):
    lab = harmonize.get(r["mech_raw"], r["mech_raw"])
    return lab
m["mechanism"] = m.apply(clean, axis=1)

consolidate = {
    "BRAF/RAF":"MEK / RAF", "CDK (cell-cycle)":"CDK4/6",
    "Glycolysis (LDHA)":"Metabolic (OXPHOS/glycolysis)", "OXPHOS / complex-I":"Metabolic (OXPHOS/glycolysis)",
    "Lipogenesis (ACC/ACLY)":"Statin / lipid",
    "DNMT":"HDAC / epigenetic",
    "IDH2":"Other / metabolic-misc", "Thioredoxin-reductase":"Other / metabolic-misc",
    "Heme (ALAS1)":"Other / metabolic-misc", "XPO1 (export)":"Other / metabolic-misc",
    "mTOR/Raptor":"PI3K / mTOR",
    "AKT":"PI3K / mTOR", "Aurora-A":"Other kinase", "KIT/PDGFR":"Other kinase",
    "RET":"Other kinase", "TRK":"Other kinase",
}
m["mechanism2"] = m["mechanism"].replace(consolidate)
m.loc[(m["mech_kind"]=="kinase")&(m["mechanism2"]=="Tubulin / ADC-payload"),"mechanism2"]="Other kinase"

m.to_csv("master_with_mechanism.csv",index=False)
