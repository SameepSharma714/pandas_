import numpy as np
import pandas as pd


#finding missing data
data = {
    "name": ["Samip", "Ram", "Sita"],
    "age": [20, None, 22],        
    "salary": [50000, 60000, None], 
    "city": ["Kathmandu", None, "Lalitpur"]  
}

df=pd.DataFrame(data)
boo_=df.isna().sum()
print(boo_)

#now removing the missing data
removednull=df.dropna()#it will only print the data which contain 0 null value
print(removednull)

removednull_1=df.dropna(thresh=2)#it will also print the data which has up to 2 null value
print(removednull_1)


#filling the missing data
fill_1=df.fillna(1)
print(fill_1)

#for filling different values for each column 
data={"name":5,"age":34,"salary":12222,"city":23}
done_1=df.fillna(data)
print(done_1)
