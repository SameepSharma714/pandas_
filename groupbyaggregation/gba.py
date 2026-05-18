import numpy as np
import pandas as pd

store_sales = {
    "category": ["Electronics", "Groceries", "Clothing"],
    "store": ["Store A", "Store B", "Store C"],
    "sales": [50000, 30000, 45000],
    "quantity": [120, 250, 180],
    "date": ["2025-01-10", "2025-01-11", "2025-01-12"]
}

dp=pd.DataFrame(store_sales)
#Group by single columns
cat_=dp.groupby("category")["sales"].sum()#for total sales of different category
print(cat_)#It adds (sums) all the sales that belong to the same category and gives the output.

#group by multiple columns
cat_1=dp.groupby(["category","store"])["sales"].sum()
print(cat_1)
#It adds the sales for each store inside each category, and prints the totals.
#aggreagation
mea_=dp["sales"].std()
print(mea_)
agg_=dp["sales"].agg(['mean','min','max','std','median'])
print(agg_)