import pandas as pd
details={"names":["laxman","tharun","nani","bargav"],
         "marks":[0,100,23,54]}
df=pd.DataFrame(details)
print(df)

df = pd.read_csv('orders.csv')

print(df)

#loc--
# print()



#iloc--position based selection(integer locations)
# print(df.iloc[1,1]) #1 row and 1st colomn matched printed

#at/iat--fast scalar access:at(label) iat (integer)
#df.at[row_lable,col_label]
#df.at[row_pos,col_pos]
# print(df.iat[3,1]) #so index wised its showned in this

#get()--get the values
# print(details.get("names"))

#query()--method
# print(df.query("OrderID==1001 and CustomerName=='TharunNani'" ))


#dropna--
# print(df.dropna(axis=0))#rows showned
# print(df.dropna(axis=1))#column showned

#fillna--filling with example
# print(df.fillna("example"))

#replace()--replace specified values throughout Dataframe
# print(df.replace(to_replace="South",value="nani")["region"])#extracting one only

#dropduplicates()
print(df.drop_duplicates())

