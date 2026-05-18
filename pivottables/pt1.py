import numpy as np
import pandas as pd
#pivot tables
data = {
    "date": ["2025-01-10", "2025-01-11", "2025-01-12"],
    "product": ["Laptop", "Mobile", "Headphones"],
    "region": ["East", "West", "South"],
    "sales": [50000, 30000, 15000],
    "units": [10, 25, 40],
    "rep": ["Samip", "Ram", "Sita"],
    "month": ["January", "January", "January"],
    "quarter": ["Q1", "Q1", "Q1"]
}
dp=pd.DataFrame(data)
print(dp)
pt=dp.pivot_table(dp,values="sales")
print(pt)
