#panda series
import numpy as np
import pandas as pd
#creating series
labels=['a','b','c','d','e']
l=[1,2,3,4,5]
my_arr=np.array([10,20,30])
dist_1={1:10,2:20,3:30}
# print(pd.Series(l))#vertically with indexing or labels and elements inside list
li_series=pd.Series(l,index=labels)
print(li_series)#labels should be equal to the list elements
arr_se=pd.Series(my_arr)
print(arr_se)
dis_ser=pd.Series(dist_1)
print(dis_ser)#if the key is same for all value last key value will print

l=[[1,2,3,4],[5,6,7,8]]
a1=np.array(l)
print(a1+2)



