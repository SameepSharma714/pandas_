import numpy as np
import pandas as pd
data = {
    "name": ["Samip", "Ram", "Sita"],
    "age": [20, 25, 22],
    "salary": [50000, 60000, 55000],
    "city": ["Kathmandu", "Pokhara", "Lalitpur"]
}
dat_=pd.DataFrame(data)
print(dat_)# in dictionary the key-value value presents in vertically and key horizontally


#data frame using the list

people_values = [
    ["Samip", 20, 50000, "Kathmandu"],
    ["Ram", 25, 60000, "Pokhara"],
    ["Sita", 22, 55000, "Lalitpur"]
]

print(people_values)

dat_0=pd.DataFrame(people_values)
print(dat_0)# in list the data prints horizontally 