import numpy as np
s=lambda e:1/(1+np.exp(-e))
assert round(s(-9.9092+0.2287*22+0.0414*90),2)==0.24 and round(s(-9.9092+0.2287*32+0.0414*90),3)==0.757
assert round(np.exp(0.2287),3)==1.257
assert round((157+160)/442,3)==0.717
assert round(s(-3),3)==0.047 and -(-3)/0.5==6
print("OK")
