from scipy import stats
assert round(stats.beta(8,4).mean(),3)==0.667 and round(stats.beta(27,23).mean(),3)==0.54
assert round(stats.beta(9,5).mean(),4)==0.6429
lo,hi=stats.beta(8,4).interval(.95); assert (round(lo,3),round(hi,3))==(0.39,0.891)
print("OK")
