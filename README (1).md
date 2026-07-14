"""
Step 07 — Deliverability gate — flag agents that cannot reach a rectal tumor (ocular, hepatic-siRNA, etc.).

OUTPUT : REVISION_deliverability_annotation.csv
ENGINE ENV : python
INPUTS :
#   - master_candidate_table_final.csv (artifact dee9d69c-b866-4c10-a644-01d4bf9a1a06)

Reconstructed from Claude Science artifact lineage (version bc05120e-972c-47de-81b3-48b4f69275f5).
Part of: Resistance-Anchored Drug Repurposing for pMMR LARC (two-engine study).
"""

import pandas as pd

master = pd.read_csv("data/master_candidate_table_final.csv")

A = "data/"  # base dir for input tables (originally an absolute artifact path)
t1_63 = pd.read_csv(A + "5db9bb72-2100-4cbd-a8b3-5fc7293f6f2b/va7149c99_track2_combination_selection.csv")

route_table = {
    "Nedosiran": ("SC, GalNAc-siRNA", "NO", "hepatocyte-targeted RNAi (Rivfloza), silences hepatic LDHA"),
    "Givosiran": ("SC, GalNAc-siRNA", "NO", "hepatocyte-targeted RNAi (Givlaari), silences hepatic ALAS1"),
    "Brolucizumab": ("intravitreal", "NO", "ocular anti-VEGF (Beovu)"),
    "Faricimab": ("intravitreal", "NO", "ocular bispecific anti-VEGF/Ang2 (Vabysmo)"),
    "Ranibizumab": ("intravitreal", "NO", "ocular anti-VEGF (Lucentis)"),
    "Abicipar Pegol": ("intravitreal", "NO", "ocular anti-VEGF DARPin (late clinical)"),
    "Bevasiranib": ("intravitreal", "NO", "ocular anti-VEGF siRNA"),
    "Conbercept": ("intravitreal", "NO", "ocular anti-VEGF fusion (China)"),
    "Tofersen": ("intrathecal", "NO", "CNS antisense (Qalsody, SOD1-ALS)"),
    "Oportuzumab Monatox": ("intravesical", "NO", "bladder instillation (NMIBC)"),
    "Edifoligide": ("ex vivo graft", "NO", "ex vivo vein-graft treatment"),
    "Muparfostat": ("SC", "NO", "no evidence of solid-tumor delivery; borderline excluded"),
    "Pabinafusp Alfa": ("IV, anti-TfR", "NO", "engineered for CNS delivery (MPS II); borderline excluded"),
    "Pegaptanib": ("intravitreal", "NO", "ocular anti-VEGF pegylated aptamer (Macugen)"),
    "Olumacostat Glasaretil": ("topical", "NO", "topical acne (ACC inhibitor); no systemic form"),
    "Carfilzomib": ("IV", "YES", "systemic proteasome inhibitor (Kyprolis)"),
    "Telisotuzumab Vedotin": ("IV", "YES", "systemic ADC (Emrelis)"),
    "Aflibercept": ("IV (ziv-aflibercept)", "YES", "IV oncology form (Zaltrap, mCRC)"),
    "Bevacizumab": ("IV", "YES", "systemic anti-VEGF (Avastin), used in CRC"),
}

src_map = {
    "Nedosiran": "FDA label (Rivfloza)",
    "Givosiran": "FDA label (Givlaari)",
    "Brolucizumab": "FDA label (Beovu)",
    "Faricimab": "FDA label (Vabysmo)",
    "Ranibizumab": "FDA label (Lucentis)",
    "Abicipar Pegol": "primary lit (CEDAR/SEQUOIA)",
    "Bevasiranib": "primary lit (COBALT)",
    "Conbercept": "NMPA label / primary lit",
    "Tofersen": "FDA label (Qalsody)",
    "Oportuzumab Monatox": "primary lit (VISTA)",
    "Edifoligide": "primary lit (PREVENT)",
    "Muparfostat": "primary lit (PI-88)",
    "Pabinafusp Alfa": "approved Japan (Izcargo)",
    "Pegaptanib": "FDA label (Macugen)",
    "Olumacostat Glasaretil": "primary lit (acne phase II)",
    "Carfilzomib": "FDA label (Kyprolis)",
    "Telisotuzumab Vedotin": "FDA label (Emrelis)",
    "Aflibercept": "FDA label (Zaltrap)",
    "Bevacizumab": "FDA label (Avastin)",
}

rank_map = dict(zip(t1_63['drug'], t1_63['rank']))

rows = []
for d in src_map:
    route, call, reason = route_table[d]
    rows.append((d, int(rank_map[d]), route, call, reason, src_map[d]))

d19 = pd.DataFrame(rows, columns=["drug", "track1_rank", "route", "deliverable", "reason", "source"]).sort_values("track1_rank")
d19.to_csv("REVISION_deliverability_annotation.csv", index=False)
print("annotation rows:", len(d19), "| NO:", (d19.deliverable == 'NO').sum(), "| YES:", (d19.deliverable == 'YES').sum())
