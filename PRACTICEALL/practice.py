# #data creation
import pandas as pd
# data={"name":["alice","bob"],"age":[25,50]}
# df=pd.DataFrame(data,index=None,columns=None,dtype=None,copy=False)
# print(df)

# #2 pd.series
# s=pd.Series([10,20,30],index=["a","b","c"])
# print(s)

# #3 data input/output
# df=pd.read_csv("order.csv")
# print(df)

# #4 df.head()
# df=pd.read_csv("order.csv")
# print(df.head())

# #5 df.to_csv
# data={"name":["alice","bob"],"age":[25,50]}
# df=pd.DataFrame(data,index=None,columns=None,dtype=None,copy=False)
# df.to_csv("out.csv")
# print(df)


#6 df.to_excel
# data={"name":["alice","bob"],"age":[25,50]}
# df=pd.DataFrame(data,index=None,columns=None,dtype=None,copy=False)
# df.to_csv("out.xlsx")
# print(df)
# df=pd.read_excel("out.xlsx")
# print(df)

# #7 pd.read_json()
# df=pd.read_json("student.json")
# print(df)
# data={"name":["alice","bob"],"age":[25,50]}
# df=pd.DataFrame(data,index=None,columns=None,dtype=None,copy=False)
# df.to_json("out.json")
# print(df)

# #8pd.sql_sql()
# pd.read_sql("sql")

# #9 head(),tail()
# df=pd.read_csv("order.csv")

# print(df.head(3))
# print(df.tail(3))

# #10 dataframe.info()
# df=pd.read_csv("order.csv")
# print(df.info())

# #11 dataframe.describe()
# df=pd.read_csv("order.csv")
# print(df.describe())

# #12shape/columns/index/dtypes
# df=pd.read_csv("order.csv")
# print(df.shape)
# print(df.columns)
# print(df.dtypes)

# #13 loc[]
# df=pd.read_csv("order.csv")
# print(df)
# print(df.loc[0,"order_id"])

# #14 iloc[]
# df=pd.read_csv("order.csv")
# print(df.iloc[0:3])

# #15 at/iat
# df=pd.read_csv("order.csv")
# print(df)
# print(df.at[2,"order_id"])
# print(df.iat[2,2])

# #16 dataframe.get()/series.get()
# print(df.get("order_id",default=None))


# #17 query()
# import pandas as pd

# df = pd.DataFrame({
#     "order_id": [1001, 1002, 1003],
#     "city": ["Hyderabad", "Chennai", "Hyderabad"],
#     "amount": [500, 600, 700]
# })

# # Using query
# print(df.query("city == 'Hyderabad' and order_id == 1001"))


# #18 filtering & masking

# data = {
#     'Name': ['John', 'Alice', 'Bob', 'David', 'Eva'],
#     'Age': [22, 30, 25, 28, 35],
#     'City': ['NY', 'LA', 'NY', 'NY', 'Chicago']
# }

# df = pd.DataFrame(data)

# # Create a mask
# mask = (df['Age'] > 25) & (df['City'] == 'NY')

# # Apply the mask
# filtered_df = df[mask]
# print(filtered_df)

# #19 isin()


# data = {
#     'Name': ['John', 'Alice', 'Bob', 'David', 'Eva'],
#     'Age': [22, 30, 25, 28, 35],
#     'City': ['NY', 'LA', 'NY', 'NY', 'Chicago']
# }

# df = pd.DataFrame(data)
# print(df[df['Name'].isin(['John','Alice'])])

# #20 between()
# print(df[df["Age"].between(20,30)])

# #21 isnull()
# print(df[df["Age"].isnull()])


#22 datacleaning dropna()
# data = {
#     'Name': ['Alice', 'Bob', None, 'David'],
#     'Age': [25, None, 30, 22],
#     'City': ['NY', 'LA', None, 'NY']
# }
# df = pd.DataFrame(data)
# print(df)

#23 dropna()
# print(df.dropna())

#24 fullna()
# print(df.fillna(value="nani", method=None, axis=None, inplace=False))

#25 replace()
# df.replace(to_replace="tharun", value="Alice", inplace=False)

#26drop_duplicates()
# print(df.drop_duplicates(inplace=True))

# #27astype()
# df['Age'] = df['Age'].astype(float)
# print(df)


# #28 rename()

# data = {
#     'fname': ['Alice', 'Bob', 'Charlie'],
#     'lname': ['Smith', 'Jones', 'Brown'],
#     'age': [25, 30, 35]
# }

# df = pd.DataFrame(data)

# # Rename specific columns
# renamed_df = df.rename(columns={'fname': 'First_Name', 'lname': 'Last_Name'})
# print("\nAfter Renaming Columns:\n", renamed_df)


##29 applymap()
# df = df.applymap(lambda x: x.strip() if isinstance(x,str) else x)

# #30 soring and ranking
df=pd.read_csv("order.csv")
# print(df.sort_values(by="order_id",ascending=False))

# # 31 sort index()
# print(df.sort_index(axis=0,level=None,ascending=True))

# #32 Rank()
# print(df["order_id"].rank(ascending=False))

# #33 Aggregation and statastics

# #34 sum/mean/std
# print(df["order_id"].sum())
# print(df["order_id"].mean())
# print(df["order_id"].std())

# #35  value_count()
# print(df['City'].value_counts())

# #36 groupby()
# print(df.groupby('City')['order_id'].sum())

# #37 agg()
# print(df.agg({'order_id':['mean','min','max']}))

# #38 pivot table()

# data = {
#     'City': ['Hyderabad', 'Hyderabad', 'Chennai', 'Chennai', 'Mumbai', 'Mumbai'],
#     'Category': ['Electronics', 'Clothing', 'Electronics', 'Clothing', 'Electronics', 'Clothing'],
#     'Sales': [20000, 15000, 18000, 12000, 22000, 17000]
# }

# df = pd.DataFrame(data)
# print( df)

# # Create pivot table
# pivot = pd.pivot_table(df, values='Sales', index='City', columns='Category', aggfunc='sum')
# print( pivot)

# #39 cobining and merging
# #39 concat()


# df1 = pd.DataFrame({'ID': [1, 2], 'Name': ['A', 'B']})
# df2 = pd.DataFrame({'ID': [3, 4], 'Name': ['C', 'D']})

# result = pd.concat([df1, df2], ignore_index=True)
# print(result)

# #40 merge
# df1 = pd.DataFrame({'ID': [1, 2, 3], 'Name': ['A', 'B', 'C']})
# df2 = pd.DataFrame({'ID': [2, 3, 4], 'Marks': [80, 90, 70]})

# result = pd.merge(df1, df2, on='ID', how='inner')
# print(result)




# # 41 join()

# df1 = pd.DataFrame({'Name': ['A', 'B', 'C']}, index=[1, 2, 3])
# df2 = pd.DataFrame({'Marks': [85, 90, 75]}, index=[1, 2, 4])

# result = df1.join(df2, how='outer')
# print(result)

# #42   combine firts()
# df1 = pd.DataFrame({'Name': ['A', 'B', 'C']}, index=[1, 2, 3])
# df2 = pd.DataFrame({'Marks': [85, 90, 75]}, index=[1, 2, 4])

# result = df1.combine_first(df2)
# print(result)


#Reshaping/Pivoting

# #43 pivot()
# long = pd.DataFrame({
#     'id': [1,1,2,2],
#     'metric': ['A','B','A','B'],
#     'value': [10, 100, 20, 200]
# })

# # pivot (must be unique for index/columns)
# wide = long.pivot(index='id', columns='metric', values='value')
# print(wide)


# #44 melt()


# df = pd.DataFrame({
#     'id': [1, 2, 3],
#     'year_2023': [10, 20, 30],
#     'year_2024': [15, 25, 35]
# })
# print(df)
# #    id  year_2023  year_2024

# long = df.melt(id_vars='id', var_name='year', value_name='value')
# print(long)

# #45 stack/unstack
# df = pd.DataFrame({
#     'city': ['X','Y'],
#     'temp_morn': [20, 22],
#     'temp_night': [12, 14]
# }).set_index('city')

# print(df)


# st = df.stack()
# print(st)

# print(st.unstack())


# #46transpose()
# df = pd.DataFrame({'A':[1,2], 'B':[3,4]}, index=['r1','r2'])
# print(df)
# #     A  B
# # r1  1  3
# # r2  2  4

# print(df.T)
# #    r1  r2
# # A   1   2
# # B   3   4
# index operations()
# #47 set_index()
# print(df)
# print(df.set_index("City",inplace=True))
# df = pd.DataFrame({
#     'ID': [101, 102, 103],
#     'Name': ['A', 'B', 'C'],
#     'Marks': [85, 90, 95]
# })
# df2 = df.set_index('ID')
# print(df2)

# #48 reset_index()
# print(df2.reset_index())

# #49 reindex()
# print(df2.reindex([2,1,0]))

# #50  sort_index()
# print(df2.sort_index())

## time Series
# #51 to_dateTime()
# df = pd.DataFrame({
#     'date': ['2025-10-20', '2025-10-21', '2025-10-22'],
#     'sales': [200, 220, 210]
# })

# df['date'] = pd.to_datetime(df['date'])
# print(df)

# #52 set_index with datetime 
# df.set_index('date', inplace=True)
# print(df)

# #53 resample()
# # daily to 2-day sum
# df_resample = df.resample('2D').sum()
# print(df_resample)

# #54 shift()

# df['prev_day'] = df['sales'].shift(1)
# print(df)

# #55 rolling()/expanding()
# df['rolling_avg'] = df['sales'].rolling(window=2).mean()
# print(df)

# # Apply and Transformations
# #56 apply()
# print(df)
# print(df["order_id"].apply(lambda x:x+1))

# #57 map()
# import pandas as pd

# s = pd.Series([1, 2, 3, 4, 5])
# squared = s.map(lambda x: x**2)
# print(squared)

#  #58 transform()
# import pandas as pd

# s = pd.Series([1, 2, 3, 4, 5])

# # square each element (shape stays same)
# s_transformed = s.transform(lambda x: x**2)
# print(s_transformed)

# df = pd.DataFrame({
#     'A': [1, 2, 3],
#     'B': [4, 5, 6]
# })

# # apply multiple functions to each column
# df_transformed = df.transform(['sqrt', 'log'])
# print(df_transformed)

# #59 pipe()
# df = pd.DataFrame({'A': [1, 2, 3]})

# def add_one(x):
#     return x + 1

# df2 = df.pipe(add_one)
# print(df2)

# # String and Text Operations
# #60 .str accessor


# # Sample DataFrame
# df = pd.DataFrame({
#     'Name': [' Alice ', 'bob', 'CHARLIE', 'David123', 'eve eve', ' Frank '],
#     'City': ['New York', 'los angeles', 'Chicago', 'Houston', 'Phoenix', 'Dallas']
# })
# print("\nUppercase:\n", df['Name'].str.upper())
# print("Lowercase:\n", df['Name'].str.lower())
# print("Title Case:\n", df['Name'].str.title())
# print("Capitalize:\n", df['Name'].str.capitalize())

# print("\nStrip spaces:\n", df['Name'].str.strip())
# print("Left strip:\n", df['Name'].str.lstrip())
# print("Right strip:\n", df['Name'].str.rstrip())


# print("\nContains 'a':\n", df['Name'].str.contains('a', case=False))
# print("Starts with 'A':\n", df['Name'].str.startswith('A'))
# print("Ends with 'e':\n", df['Name'].str.endswith('e'))

# print("\nReplace 'a' with 'X':\n", df['Name'].str.replace('a','X', regex=True))

# print("\nSplit by space:\n", df['Name'].str.split(' '))
# print("Split right once:\n", df['Name'].str.rsplit(' ', n=1))

# print("\nFind first 'e':\n", df['Name'].str.find('e'))
# print("Regex extract letters only:\n", df['Name'].str.extract(r'([A-Za-z]+)'))

# print("\nLength of strings:\n", df['Name'].str.len())
# print("Count of 'e':\n", df['Name'].str.count('e'))

# #61 Duplicates and missing detection

# #1 is null/notnull
# print(df["order_id"].isnull())

# # 62duplicated()
# df.duplicated(subset=None, keep='first')
# print(df.duplicated())

# #63 copy()

# # Original DataFrame
# data = {'Name': ['Alice', 'Bob', 'Charlie'],
#         'Age': [25, 30, 35]}
# df = pd.DataFrame(data)

# # Deep copy
# df2 = df.copy(deep=True)

# # Modify df2
# df2['Age'][0] = 99

# print("Original DataFrame:\n", df)
# print("\nDeep Copied DataFrame:\n", df2)

# # Shallow copy
# df3 = df.copy(deep=False)

# # Modify df3
# df3['Age'][1] = 88

# print("Original DataFrame after shallow copy modification:\n", df)

# #64 memory_usage()
# print(df.memory_usage(deep=False))
# print(df.memory_usage(deep=True))

# #65 to_numpy()
# # Sample DataFrame
# data = {'Name': ['Alice', 'Bob', 'Charlie'],
#         'Age': [25, 30, 35],
#         'Score': [85, 90, 95]}
# df = pd.DataFrame(data)

# # Convert selected columns to NumPy array
# arr = df[['Age', 'Score']].to_numpy()

# print(arr)
# print("Shape:", arr.shape)

# #66 eval()
# # Sample DataFrame
# data = {'Price': [100, 200, 150],
#         'Qty': [2, 3, 1]}
# df = pd.DataFrame(data)

# # Compute Total using eval
# df['Total'] = df.eval('Price * Qty')

# print(df)

# #67 query()
# # Sample DataFrame
# data = {'Name': ['Alice', 'Bob', 'Charlie', 'David'],
#         'Age': [25, 30, 35, 22],
#         'City': ['NY', 'LA', 'NY', 'LA']}
# df = pd.DataFrame(data)# Filter rows where Age > 25
# result = df.query('Age > 25')

# print(result)























