head_count=5

bill_amount=237

#individual_split=bill_amount/head_count

#8%gst

gst_amt=(8/100)*bill_amount


bill_amount=bill_amount+gst_amt

individual_split=bill_amount/head_count

print(individual_split)