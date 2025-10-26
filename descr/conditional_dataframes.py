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

#with condition
print(df>0) #true and false wise showned
#with multiple loc select and condition
print(df.loc[["a","b","c"]]>0)

#missing values
#set a nan values
df=pd.DataFrame({"a":[1,2,np.nan],"b":[5,np.nan,np.nan],"c":[1,2,3]})
df["states"]="ca in az".split()
df.set_index("states",inplace=True)
print(df)

#dropna method for removing nan values
print(df.dropna(axis=0)) #rows purpose
print(df.dropna(axis=1))#any column wise
print(df.dropna(axis=0,thresh=2))#dropping a roe with a 2 nam values using thresh parameter


#fill in null values---fillna
print(df.fillna(value=2)) #all nan values taken a 2 for replace this


import pandas as pd

data = {
    "company": ["google", "acc", "infosys", "fb", "wt", "nani"],
    "person": ["nan", "raj", "mith", "viv", "man", "lal"],
    "sales": [200, 120, 340, 124, 243, 350]
}

df = pd.DataFrame(data)
print("Original DataFrame:\n", df, "\n")

# Group by company
bycom = df.groupby("company")

# Mean of each company
print("Mean Sales by Company:\n", bycom["sales"].mean())




# merging and concatenate
# ChatGPT said:
# Perfect 👍 — let’s clearly understand merging and concatenation in Pandas, since both combine DataFrames but in different ways.

# 🧩 1️⃣ Concatenation (pd.concat)
# Used to stack DataFrames vertically (rows) or horizontally (columns).

# Example:
# import pandas as pd

# Two simple DataFrames
df1 = pd.DataFrame({
    "A": ["A0", "A1", "A2"],
    "B": ["B0", "B1", "B2"]
})

df2 = pd.DataFrame({
    "A": ["A3", "A4", "A5"],
    "B": ["B3", "B4", "B5"]
})

# Concatenate vertically (default axis=0)
result = pd.concat([df1, df2])
print("Vertical Concatenation:\n", result, "\n")

# # Concatenate horizontally (axis=1)
# result2 = pd.concat([df1, df2], axis=1)
# print("Horizontal Concatenation:\n", result2)
# 📘 Output:
# Vertical Concatenation:
#     A   B
# 0  A0  B0
# 1  A1  B1
# 2  A2  B2
# 0  A3  B3
# 1  A4  B4
# 2  A5  B5

# Horizontal Concatenation:
#      A   B   A   B
# 0  A0  B0  A3  B3
# 1  A1  B1  A4  B4
# 2  A2  B2  A5  B5
# 🧩 2️⃣ Merging (pd.merge)
# Used to combine DataFrames based on a common column or key (like SQL joins).

# Example:
# Employee Data
df1 = pd.DataFrame({
    "emp_id": [101, 102, 103, 104],
    "name": ["Raj", "Ravi", "Lal", "Mith"]
})

# Salary Data
df2 = pd.DataFrame({
    "emp_id": [101, 102, 103, 105],
    "salary": [50000, 60000, 55000, 70000]
})

# Merge based on emp_id
result = pd.merge(df1, df2, on="emp_id")
print("Inner Merge:\n", result, "\n")

# Left Merge
result_left = pd.merge(df1, df2, on="emp_id", how="left")
print("Left Merge:\n", result_left)
# 📘 Output:
# Inner Merge:
#    emp_id  name  salary
# 0     101   Raj   50000
# 1     102  Ravi   60000
# 2     103   Lal   55000

# Left Merge:
#    emp_id  name   salary
# 0     101   Raj  50000.0
# 1     102  Ravi  60000.0
# 2     103   Lal  55000.0
# 3     104  Mith      NaN
# ⚙️ Difference Summary
# Feature	pd.concat()	pd.merge()
# Combines	Along rows or columns	Based on common column(s)
# Similar to	Stack or append	SQL JOIN
# Key column needed?	❌ No	✅ Yes
# Typical use	Add new rows/columns	Match data by key
# Would you like a real-world example combining both (e.g., merging employee data and concatenating department data)?


