"""
Step 05 — Attach the deliverability annotation (route/modality — can the agent reach a rectal tumor).

OUTPUT : REVISION_master_candidate_table_deliverability.csv
ENGINE ENV : python
INPUTS :
#   - master_candidate_table_final.csv (artifact dee9d69c-b866-4c10-a644-01d4bf9a1a06)

Reconstructed from Claude Science artifact lineage (version b09ec8ee-1e92-4860-b652-9396e9a08774).
Part of: Resistance-Anchored Drug Repurposing for pMMR LARC (two-engine study).
"""

import pandas as pd

master = pd.read_csv("data/master_candidate_table_final.csv")

route_table = {
 "Nedosiran":("SC, GalNAc-siRNA","NO","hepatocyte-targeted RNAi (Rivfloza), silences hepatic LDHA"),
 "Givosiran":("SC, GalNAc-siRNA","NO","hepatocyte-targeted RNAi (Givlaari), silences hepatic ALAS1"),
 "Brolucizumab":("intravitreal","NO","ocular anti-VEGF (Beovu)"),
 "Faricimab":("intravitreal","NO","ocular bispecific anti-VEGF/Ang2 (Vabysmo)"),
 "Ranibizumab":("intravitreal","NO","ocular anti-VEGF (Lucentis)"),
 "Abicipar Pegol":("intravitreal","NO","ocular anti-VEGF DARPin (late clinical)"),
 "Bevasiranib":("intravitreal","NO","ocular anti-VEGF siRNA"),
 "Conbercept":("intravitreal","NO","ocular anti-VEGF fusion (China)"),
 "Tofersen":("intrathecal","NO","CNS antisense (Qalsody, SOD1-ALS)"),
 "Oportuzumab Monatox":("intravesical","NO","bladder instillation (NMIBC)"),
 "Edifoligide":("ex vivo graft","NO","ex vivo vein-graft treatment"),
 "Muparfostat":("SC","NO","no evidence of solid-tumor delivery; borderline excluded"),
 "Pabinafusp Alfa":("IV, anti-TfR","NO","engineered for CNS delivery (MPS II); borderline excluded"),
 "Pegaptanib":("intravitreal","NO","ocular anti-VEGF pegylated aptamer (Macugen)"),
 "Olumacostat Glasaretil":("topical","NO","topical acne (ACC inhibitor); no systemic form"),
 "Carfilzomib":("IV","YES","systemic proteasome inhibitor (Kyprolis)"),
 "Telisotuzumab Vedotin":("IV","YES","systemic ADC (Emrelis)"),
 "Aflibercept":("IV (ziv-aflibercept)","YES","IV oncology form (Zaltrap, mCRC)"),
 "Bevacizumab":("IV","YES","systemic anti-VEGF (Avastin), used in CRC"),
 "Metformin":("oral","YES","systemic"),"Trilaciclib":("IV","YES","systemic CDK4/6i"),
 "Atorvastatin":("oral","YES","systemic"),"Bempedoic Acid":("oral","YES","systemic"),
 "Eflornithine":("oral/IV","YES","systemic (neuroblastoma oral, IV HAT); topical Vaniqa separate"),
 "Lithium":("oral","YES","systemic"),"Lovastatin":("oral","YES","systemic"),
 "Pentostatin":("IV","YES","systemic"),"Pomalidomide":("oral","YES","systemic"),
 "Pravastatin":("oral","YES","systemic"),"Rosuvastatin":("oral","YES","systemic"),
 "Simvastatin":("oral","YES","systemic"),"Abemaciclib":("oral","YES","systemic"),
 "Bortezomib":("IV/SC","YES","systemic"),"Clofarabine":("IV","YES","systemic"),
 "Cytarabine":("IV/SC/IT","YES","systemic IV (also IT option)"),"Fludarabine":("IV/oral","YES","systemic"),
 "Gemcitabine":("IV","YES","systemic"),"Ixazomib":("oral","YES","systemic"),
 "Palbociclib":("oral","YES","systemic"),"Ribociclib":("oral","YES","systemic"),
 "Crizotinib":("oral","YES","systemic"),"Ceritinib":("oral","YES","systemic"),
 "Arsenic Trioxide":("IV","YES","systemic"),"Fluvastatin":("oral","YES","systemic"),
 "Lenalidomide":("oral","YES","systemic"),"Mycophenolate":("oral/IV","YES","systemic"),
 "Mycophenolic Acid":("oral","YES","systemic"),"Pitavastatin":("oral","YES","systemic"),
 "Thalidomide":("oral","YES","systemic"),"Thioguanine":("oral","YES","systemic"),
 "Alvocidib":("IV","YES","systemic (flavopiridol)"),"Alisertib":("oral","YES","systemic"),
 "At-9283":("IV","YES","systemic (clinical Aurora inhibitor)"),
 "Motexafin":("IV","YES","motexafin gadolinium IV radiosensitizer"),
 "Ataluren":("oral","YES","systemic"),"Dinaciclib":("IV","YES","systemic"),
 "Mizoribine":("oral","YES","systemic (immunosuppressant, Japan)"),
 "Aurothioglucose":("IM","YES","systemic gold salt (RA)"),
 "Cerivastatin":("oral","YES","systemic (withdrawn but oral)"),
 "Iberdomide":("oral","YES","systemic"),"Lapaquistat":("oral","YES","systemic"),
 "Obefazimod":("oral","YES","systemic (ABX464)"),"Tideglusib":("oral","YES","systemic"),
}

src_map = {
    "Nedosiran":"FDA label (Rivfloza)","Givosiran":"FDA label (Givlaari)","Brolucizumab":"FDA label (Beovu)",
    "Faricimab":"FDA label (Vabysmo)","Ranibizumab":"FDA label (Lucentis)","Abicipar Pegol":"primary lit (CEDAR/SEQUOIA)",
    "Bevasiranib":"primary lit (COBALT)","Conbercept":"NMPA label / primary lit","Tofersen":"FDA label (Qalsody)",
    "Oportuzumab Monatox":"primary lit (VISTA)","Edifoligide":"primary lit (PREVENT)","Muparfostat":"primary lit (PI-88)",
    "Pabinafusp Alfa":"approved Japan (Izcargo)","Pegaptanib":"FDA label (Macugen)","Olumacostat Glasaretil":"primary lit (acne phase II)",
    "Carfilzomib":"FDA label (Kyprolis)","Telisotuzumab Vedotin":"FDA label (Emrelis)","Aflibercept":"FDA label (Zaltrap)","Bevacizumab":"FDA label (Avastin)"
}

deliv_map = {d: route_table[d][1] for d in route_table}
route_full = {d: route_table[d][0] for d in route_table}

m = master.copy()

def call3(r):
    if r['drug'] in deliv_map: return deliv_map[r['drug']]
    if r['A_drug_type'] == "Small molecule": return "YES"
    if r['provenance'] in ('Engine B (kinase)', 'both'): return "YES"
    return "not_adjudicated"

m['deliverable'] = m.apply(call3, axis=1)
m['deliverability_route'] = m['drug'].map(route_full)
m['deliverability_source'] = m['drug'].map(src_map)

m.to_csv("REVISION_master_candidate_table_deliverability.csv", index=False)
