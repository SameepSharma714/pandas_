import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv(r'events.csv')
plt.plot(data=df,x='event_id',y='product_id')
plt.show()