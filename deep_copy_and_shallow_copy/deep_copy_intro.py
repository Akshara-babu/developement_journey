
from copy import deepcopy

arun_fvt_foods=[

    {"meal type":"breakfast","meal":"dosa"},
    {"meal type":"lunch","meal":"fish meal"},
    {"meal type":"dinner","meal":"mandhi"},

]

hari_fvt_foods=deepcopy(arun_fvt_foods)

hari_fvt_foods[1]["meal"]="fried rice"  #{"meal type":"lunch","meal":"fish meal"} remove fish meal and replace fried rice

print("arun_fvt",arun_fvt_foods)
print("hari_fvt",hari_fvt_foods)















