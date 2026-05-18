import numpy as np
import pandas as pd
data = {
    "name": ["Samip", "Ram", "Sita"],
    "age": [20, None, 22],        
    "salary": [50000, 60000, None], 
    "city": ["Kathmandu", None, "Lalitpur"]  
}
dp=pd.DataFrame(data)
counsum_=dp.isna().sum()
print(counsum_)

dropres=dp.dropna(thresh=2)
print(dropres)

fillit=dp.fillna(1)
print(fillit)

data={"name":2,"age":23,"salary":90,"city":"bhw"}
plotit=dp.fillna(data)
print(plotit)