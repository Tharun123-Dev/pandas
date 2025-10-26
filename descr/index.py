#import first
import numpy as np
import pandas as pd

labels=["a","b","c"]
my_data=[10,20,30]
arr=np.array(my_data)
d={"a":10,"b":20,"c":30}

# print(labels)
# print(my_data)
# print(d)

#creating a series
#from numerical data only
#form numerical data and corresponding index(row labels)
#from numpy arrray as the source of numerical data
#just using a pre_defined dictionary

print(pd.Series(data=my_data)) #series type printing

#labels are index

print(pd.Series(data=my_data,index=labels))

print(pd.Series(arr,labels))

#also dictionary
print(pd.Series(d)) #it can key are index and values are data stored

###########what type of values can a pandas Series hold
#numerical data
print(pd.Series("holding nhumerical data: ",arr))
#text data
print(pd.Series("holding text data: ",labels)) #object
#functions of data
print(pd.Series(data=[sum,print,len]))#object data type
#dictionary data
print(pd.Series(data=[d.keys,d.items,d.values]))#object


#indexing slicing
ser1=pd.Series([1,4,5],["ca","or","op"])
ser2=pd.Series([1,2],["ca","or"])
print(ser1["ca"]) #1--ca
print(ser1["or"])#4--or
print(ser1[0])#0--1
print(ser2[0:2])#range between there


#adding and merging two series with common indices
ser3=ser1+ser2
print(ser3) #adding for same number #and alphabatical order is there for that
#only common indeces adding otherwise nan
