"""
Step 11 — Permutation null model — test whether the resistance anchor is more CRC-selectively essential than 1,000 size-matched random gene sets (DepMap).

OUTPUT : REVISION_nullmodel_dependency_test.csv
ENGINE ENV : python
INPUTS :
#   - master_candidate_table_final.csv (artifact dee9d69c-b866-4c10-a644-01d4bf9a1a06)
#   - resistance_leadingedge_genes.csv (artifact 334f03df-2f09-486e-bd84-06457d35d99e)
#   - 41586_2019_1186_MOESM10_ESM.xlsx (artifact 6c78d74f-a25f-4fd1-8146-581d7ed73e19)
#   - Model.csv (artifact 9ec116ea-a2cc-4164-851a-e5ed962a6cc9)
#   - metaPCNA_venet2011_129genes.csv (artifact e3de5a17-2cee-416e-a2e4-9c702aa7c3f4)
#   - pMMR_LARC_two_engine_manuscript.html (artifact cd7c783a-8ca7-47bc-8724-f0f1c2063b29)
#   - nullmodel_results_v2.json (artifact 98f667e9-4614-4c3c-91c1-7ad63638c86d)
#   - anchor_mygene.json (artifact fe518ee9-5bbe-4bb1-b921-d76fdd84f164)
#   - metapcna_mygene.json (artifact 6204cb8e-88a7-4990-bf27-6d61b8fe36e0)
#   - CRISPRGeneEffect.csv (artifact f558afe8-0f17-408a-a1f9-86677b6fef3c)

Reconstructed from Claude Science artifact lineage (version 8f8a4bae-f0e8-492a-a777-7cfd93c4088d).
Part of: Resistance-Anchored Drug Repurposing for pMMR LARC (two-engine study).
"""

import json
import pandas as pd
import numpy as np
from scipy import stats

# Load the pre-computed nullmodel results
res = json.load(open('data/nullmodel_results_v2.json'))

rows = []
for m, d in res.items():
    for comp in ["anchor_vs_random", "metapcna_vs_random"]:
        x = d[comp]
        rows.append(dict(metric=m, comparison=comp, gene_set_n=x["k"], observed=round(x["obs"], 4),
            null_mean=round(x["null_mean"], 4), z=round(x["z"], 2), p_perm=round(x["p_greater"], 4),
            percentile=round(x["percentile"], 1)))
    mw = d["anchor_vs_metapcna_MW"]
    rows.append(dict(metric=m, comparison="anchor_vs_metaPCNA(MW)",
        gene_set_n=f'{mw["anchor_n"]}v{mw["metapcna_n"]}',
        observed=f'anc {round(mw["anchor_mean"], 3)} / pcna {round(mw["metapcna_mean"], 3)}',
        null_mean="", z="", p_perm=round(mw["p_greater"], 3), percentile=""))

tab = pd.DataFrame(rows)
tab.to_csv("REVISION_nullmodel_dependency_test.csv", index=False)
print(tab.to_string(index=False))
