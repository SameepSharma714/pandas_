import numpy as np
import pandas as pd

df=pd.read_csv(r'StudentsPerformance.csv')
boy_=df[(df['gender']=='male')&(df['math score']>90)]
count_=boy_[boy_['test preparation course']=='none']

print(count_.count())