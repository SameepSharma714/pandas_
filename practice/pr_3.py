import numpy as np
import pandas as pd
data = {
    "name": ["Samip", "Ram", "Sita"],
    "age": [20, None, 22],        
    "salary": [50000, 60000, None], 
    "city": ["Kathmandu", None, "Lalitpur"]  
}
df=pd.DataFrame(data)
# cou=df.fillna(1,inplace=True)
# mean_age=df["age"].sum()/3
# print(mean_age)

# check_=df[(df["age"]>=20) & (df["salary"]>=20000)]
# print(check_)

# add_=df["Gender"]=["Male","Male","Female"]
# print(df)

# delete1=df.drop("name",axis=1)
# print(df)
# delete2=df.drop(["name","age"],axis=1)
# print(delete2)

take=df.loc[[0,1]][["salary","city"]]
print(take)