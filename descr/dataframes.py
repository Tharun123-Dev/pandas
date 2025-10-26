import numpy as np
import pandas as pd

#creating and accessing dataframe
#--indexing
#---adding and deleting rows and columns
#---subsetting dataframe

# In Python, especially when using the Pandas library, a Series is a one-dimensional labeled array — like a column in an Excel sheet or a single list of data with labels (indexes).

# Let’s break it down clearly 

# 🔹 Definition:

# A Series is a 1D array that can hold data of any type (integers, strings, floats, objects, etc.), with labels (indexes) for each element.

#data frame--one more combination of series
import numpy as np
import pandas as pd

# set seed for reproducibility
np.random.seed(101)

# create random 5x4 matrix
matrix_data = np.random.randn(5, 4)

# define row and column labels
row_labels = ["a", "b", "c", "d", "e"]
column_headings = ["w", "x", "y", "z"]

# create DataFrame
df = pd.DataFrame(data=matrix_data, index=row_labels, columns=column_headings)

print(df)


#indexing slicing by dataframe
#---by bracket method
#---By dot method
print(df["x"]) #one columnn
print(df[["x", "z"]])# for multiple column
print(type(df[["x", "z"]]))

#dot method for this directly accessed 
print(df.x)


#creating and deleting new columns or row
#sum
df["new"]=df["x"]+df["z"]
print(df) #lastlly showned seperate column wise

#deleting row or coloumn

df=df.drop("new",axis=1)
print(df)

#delete row number wise
#           w         x         y         z
# a  2.706850  0.628133  0.907969  0.503826
# b  0.651118 -0.319318 -0.848077  0.605965
# c -2.018168  0.740122  0.528813 -0.589001
# d  0.188695 -0.758872 -0.933237  0.955057
# e  0.190794  1.978757  2.605967  0.683509

df1=df.drop("a")
print(df1)#if not dropped inplace=True take by this


#---selecting rows
#by loc----label based
#iloc---index numeric number purpose

print(df.loc["c"]) #selecting c row only
print(df.loc[["b","c"]]) #selecting two rows
print(df.iloc[2]) #2 columns
print(df.iloc[[1,2]]) #multiple columns purpose



#subsetting dataframe
np.random.seed(101)
matrix_data=np.random.randn(5,4)
# define row and column labels
row_labels = ["a", "b", "c", "d", "e"]
column_headings = ["w", "x", "y", "z"]

# create DataFrame
df = pd.DataFrame(data=matrix_data, index=row_labels, columns=column_headings)

print(df)

print(df.loc["b","y"])
#subsetting

print(df.loc[["b","d"],["w","y"]])#comprising b and d and w nd y meeting values are there in thisbw dw dy by like this






