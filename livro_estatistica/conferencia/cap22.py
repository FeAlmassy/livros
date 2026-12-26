import numpy as np
from statsmodels.stats.multitest import multipletests
assert round(1-0.95**20,2)==0.64
assert round(0.045/(0.08+0.045),2)==0.36
p=[0.001,0.008,0.012,0.04,0.2,0.6]
assert multipletests(p,0.05,"bonferroni")[0].sum()==2 and multipletests(p,0.05,"fdr_bh")[0].sum()==3
assert round(1-0.95**50,3)==0.923
print("OK")
