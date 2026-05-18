import numpy as np 
import pandas as pd

df=pd.read_csv(r'StudentsPerformance.csv')
dis_=df.head(10)
# print(dis_)
# print(df.shape)
# print(df.columns)
# print(type(df))
# missing=df.isna().sum()
# print(missing)

# math=df[df['math score']>80]
# print(math)
print(df.columns)
sele_=df[(df["gender"]=="female")&(df["writing score"]>80)]
print(sele_)


chec_=df[(df["math score"]>80)&(df["reading score"]>80)]
print(chec_)


checfm_=df[(df["gender"]=='female')&(df["writing score"]<50)]
print(checfm_)
# print(df['test preparation course'])
# notcom_=(df["test preparation course"]).count()
# print(notcom_)
c1_=df[(df['test preparation course']=="completed")]
fincnt_=len(c1_)
print(fincnt_)
##for male
# mathscma_=df[(df["gender"]=="male")]
c1=df[df["gender"]=="male"]["math score"].mean()
print(c1)

##for female
c2=df[df["gender"]=="male"]["math score"].mean()
print(c2)

# mathscma_1=df[df['gender']=='female']

# print(len(df[df["gender"]=="female"]))

total=df[df['lunch']]['reading score']
print(total)