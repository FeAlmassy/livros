from scipy import stats
assert round(stats.binomtest(60,100).pvalue,3)==0.057 and round(stats.binom.sf(59,100,.5),3)==0.028
assert round(1-.95**20,2)==0.64
assert round(stats.norm.sf(5),8)<3e-7
t=(970-1000)/(80/30**.5); assert round(t,2)==-2.05
assert round(stats.chi2.sf(45.31,1),12)<2e-11
print("OK")
