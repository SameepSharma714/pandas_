import numpy as np
import pandas as pd
data = {
    "name": ["Samip", "Ram", "Sita"],
    "age": [20, 25, 22],
    "salary": [50000, 60000, 55000],
    "city": ["Kathmandu", "Pokhara", "Lalitpur"]
}
dp=pd.DataFrame(data)
lo=dp.loc[[0,1]][["name","age"]]
print(lo)
addment=dp["Designation"]=["sofwaredev","doctor","engineer"]
print(dp)
remove_0=dp.drop("Designation",axis=1)
print(remove_0)
remove=dp.drop(0,axis=0)
print(remove)
