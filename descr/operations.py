#head(),unique(),nunique(),value_count()
#head()
#  What is head() in Pandas?

# head() is used to display the first few rows of a DataFrame or Series.
# It helps you quickly preview your dataset without printing the entire thing.

#  Syntax:
# DataFrame.head(n)


# n → Number of rows to display (default = 5)

# 💡 Example:
import pandas as pd

data = {
    "company": ["google", "acc", "infosys", "fb", "wt", "nani"],
    "person": ["nan", "raj", "mith", "viv", "man", "lal"],
    "sales": [200, 120, 340, 124, 243, 350]
}

df = pd.DataFrame(data)

# Display first 5 rows
print(df.head())

# Display first 3 rows
print(df.head(3))

#  Output:
#   company  person  sales
# 0  google     nan    200
# 1     acc     raj    120
# 2  infosys    mith    340
# 3      fb     viv    124
# 4      wt     man    243

#   company  person  sales
# 0  google     nan    200
# 1     acc     raj    120
# 2  infosys    mith    340

#  Similar Function

df.tail() #→ shows the last n rows instead of the first.
#  What is unique() in Pandas?

# unique() returns an array of unique (non-duplicate) values from a Series or a specific DataFrame column.

#  Syntax:
# DataFrame["column_name"].unique()

#  Example:
import pandas as pd

data = {
    "company": ["google", "acc", "infosys", "fb", "wt", "google", "acc"],
    "person": ["nan", "raj", "mith", "viv", "man", "lal", "raj"],
    "sales": [200, 120, 340, 124, 243, 200, 120]
}

df = pd.DataFrame(data)

# Get unique company names
print("Unique companies:", df["company"].unique())

# Get unique persons
print("Unique persons:", df["person"].unique())

#  Output:
# Unique companies: ['google' 'acc' 'infosys' 'fb' 'wt']
# Unique persons: ['nan' 'raj' 'mith' 'viv' 'man' 'lal']


#  What is value_counts() in Pandas?

# value_counts() returns the count (frequency) of each unique value in a column (Series) — sorted in descending order by default.

#  Syntax:
# DataFrame["column_name"].value_counts()


# Optional parameters:

# DataFrame["column_name"].value_counts(normalize=False, sort=True, ascending=False)

#  Example:
import pandas as pd

data = {
    "company": ["google", "acc", "infosys", "fb", "wt", "google", "acc"],
    "sales": [200, 120, 340, 124, 243, 200, 120]
}

df = pd.DataFrame(data)

# Count how many times each company appears
print(df["company"].value_counts())

#  Output:
# google     2
# acc        2
# infosys    1
# fb         1
# wt         1
# Name: company, dtype: int64

#  Useful Options
# 1️ normalize=True → Gives percentages instead of counts


# apply() in Pandas

# The apply() function lets you apply a custom function or lambda to a Series (column) or DataFrame (row/column-wise).

#  Syntax

# For Series:

# Series.apply(function)


# For DataFrame:

# DataFrame.apply(function, axis=0)  # Apply to each column (default)
# DataFrame.apply(function, axis=1)  # Apply to each row

#  Examples
# 1️ Apply a function to a single column (Series)
import pandas as pd

data = {
    "company": ["google", "acc", "infosys", "fb", "wt", "google"],
    "sales": [200, 120, 340, 124, 243, 200]
}

df = pd.DataFrame(data)

# Function to double the sales
def double_sales(x):
    return x * 2

# Apply function to 'sales' column
df["double_sales"] = df["sales"].apply(double_sales)
print(df)


# Output:

#    company  sales  double_sales
# 0   google    200           400
# 1      acc    120           240
# 2   infosys   340           680
# 3       fb    124           248
# 4       wt    243           486
# 5   google    200           400


# 2️ Apply a lambda function (inline function)
df["sales_plus_50"] = df["sales"].apply(lambda x: x + 50)
print(df)


# Output:

#    company  sales  double_sales  sales_plus_50
# 0   google    200           400            250
# 1      acc    120           240            170
# 2   infosys   340           680            390
# 3       fb    124           248            174
# 4       wt    243           486            293
# 5   google    200           400            250

# 3️ Apply function row-wise to multiple columns
# Create a function that calculates 10% of sales for bonus
def bonus(row):
    return row["sales"] * 0.1

df["bonus"] = df.apply(bonus, axis=1)
print(df)


# Output:

#    company  sales  double_sales  sales_plus_50  bonus
# 0   google    200           400            250   20.0
# 1      acc    120           240            170   12.0
# 2   infosys   340           680            390   34.0
# 3       fb    124           248            174   12.4
# 4       wt    243           486            293   24.3
# 5   google    200           400            250   20.0


#  isnull() in Pandas

# isnull() checks if each element in a DataFrame or Series is missing (NaN).

# Returns a boolean DataFrame/Series of the same shape: True if missing, False otherwise.

# ✅ Syntax
# DataFrame.isnull()
# Series.isnull()

# 💡 Example
import pandas as pd
import numpy as np

data = {
    "company": ["google", "acc", "infosys", "fb", np.nan, "google"],
    "sales": [200, 120, 340, np.nan, 243, 200]
}

df = pd.DataFrame(data)

# Check for missing values
print(df.isnull())


# Output:

#    company  sales
# 0    False  False
# 1    False  False
# 2    False  False
# 3    False   True
# 4     True  False
# 5    False  False