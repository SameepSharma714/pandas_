import numpy as np
import pandas as pd

#Selection and indexing of columns
data = {
    "name": ["Samip", "Ram", "Sita"],
    "age": [20, 25, 22],
    "salary": [50000, 60000, 55000],
    "city": ["Kathmandu", "Pokhara", "Lalitpur"]
}
dat_=pd.DataFrame(data)
print(dat_[["name","age"]])# for targeting both columns

#for creating columns
des_=dat_["Designation"]=["softdev","doctor","engineer"]#des_ only contains the data to be added
print(dat_)#added data will be seen on this

#for removing columns  
# dele_=dat_.drop("Designation",axis=1)#dele contains the data after deleted because the drop method is like that to change that the original dictionary then
dele_=dat_.drop("Designation",axis=1)#axis=1 then column
print(dele_)
# print(dele_)
dele_1=dat_.drop(["name","age"],axis=1)
print(dele_1)

#for row
dele_2=dat_.drop(0,axis=0)
print(dele_2)



#selecting rows
row_0=dat_.loc[[0,1]]
print(row_0)

#incase of index is not given
row_0=dat_.iloc[0]
print(row_0)

#selecting subsets of rows and columns
#     name  age  salary       city Designation
# 0  Samip   20   50000  Kathmandu     softdev
# 1    Ram   25   60000    Pokhara      doctor
# 2   Sita   22   55000   Lalitpur    engineer
# sub_0=dat_.loc[[0,1]][["city","Designation"]]
# print(sub_0)
# sub_1=dat_.loc[[1,2]][["name","age"]]
# print(sub_1)
# sub_3=dat_.loc[[0,1]][["name","age"]]
# print(sub_3)

# print(dat_)
# #conditional Selection
meet=dat_[(dat_["age"]>20) & (dat_["city"]=="Pokhara")]
print(meet)

# city2=dat_[((dat_["age"])>20) &( dat_["city"]== "Pokhara")]
# print(city2)