import numpy as np
import pandas as pd


df=pd.read_csv(r'Titanic-Dataset.csv')
sur=df['Survived'].sum()
# sur_=sur/891*100
# print(sur_)
# print(sur)

# Sc=df["Embarked"]
# print(Sc)
# print(df['Embarked'].nunique())
# print(df['Embarked'].value_counts())

# na_=df["Cabin"].fillna("VIp",inplace=True)
# print(na_)
# print(df)
# fill_=df["Age"].fillna(1)

# print(df[df["Survived"] == 0]["Age"].max())
# avg_=df["Age"].sum()/892
# print(avg_)








print(df[["Name","Parch","Ticket",'SibSp']].head(20))
print(df['SibSp'].sum())


