import numpy as np
import pandas as pd

data = {
    "A": [10, 20, 30],
    "B": [5, 15, 25],
    "C": [100, 200, 300],
    "D": [1, 2, 3]
}
dp=pd.DataFrame(data) 
print(dp)
sh_=dp.shape
print(sh_)

col=dp.columns
print(col)

inf=dp.info()
print(inf)


des=dp.describe()
print(des)

#change or add or make change of number 
chan_=dp["A"]+20
print(chan_)


#dataframes applying function

def sqaure(x):
    return x**2

dp["A"]=dp["A"].apply(sqaure)
print(dp)

dp["E"]=dp["A"].apply(sqaure)
print(dp)