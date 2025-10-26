import pandas as pd
#read csv take
df=pd.read_csv("orders.csv")
print(df)

# #show the dataypes
# print(df.info())
# #astype--is used to change datatype for the column
# #astype--- change the float to integer
# df["sales"]=df["sales"].astype(int)
# print(df)

# #show the dataypes
# print(df.info())

#rename()--
# new_df = df.rename(columns={"order_date": "ord_date"})#--its change the coloumn and name 
# #used seperated dataframe --original is there only  #print(df)
# print(new_df)

# df.rename(columns={"order_date": "ord_date"},inplace=True)#--its change the coloumn and name #--inplace true means there is changed in original
# #used seperated dataframe --original is there only  #print(df)
# print(df)


# #sortvalues()
# new_df=df.sort_values(by="sales",ascending=False)
# print(new_df)


# new_df2=df.sort_values(by="profit",ascending=True)
# print(new_df2)

#value_counts()---occurances showend by value count
# print(df["ship_mode"].value_counts())

# #groupby()--some as groupby and particular 
# print(df.groupby("region")["quantity"].sum())

#join()
df2=pd.read_csv("orders_copy.csv")
print(df2)

#merging
print(df.merge(df2,on="order_id"))
print(pd.merge(df,df2,on="order_id",how="right"))
print(pd.merge(df,df2,on="order_id",how="inner"))
print(pd.merge(df,df2,on="order_id",how="left"))
print(pd.merge(df,df2,on="order_id",how="cross"))

# #concat
# print(pd.concat([df,df2])) #for horizentally
# print(pd.concat([df,df2],axis=1))


#pivot table
#star schema
#snowflake schema