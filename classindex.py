#panel--pane+data analysis
import pandas as pd
details={"names":["laxman","tharun","nani","bargav"],
         "marks":[0,100,23,54]}

#its represents
#1d---row ,col------this is known as Series
#2d--both rows and columns-----Dataframe


#creating a dataframe
df=pd.DataFrame(details)
print(df)
print(type(df))#---type checking

#creating series like 1d array
df2=pd.Series([1,2,3,4])
print(df2)
print(type(df2))

#types of storing data---json excel csv(comma seperated value)
df = pd.read_csv('order_details.csv')

print(df)

#headings are not yet
df=pd.read_csv('order_details.csv',header=None)
print(df)


#head()--method--it returns top most rows in the data frame
df = pd.read_csv('order_details.csv')
print(df.head())#--default it will take 5 rows
print(df.head(8))#parameters also

#tail()--it returns bottom most in the dataframe
print(df.tail())#--default bottom 5
print(df.tail(6))


#info()---data summery of dataframe
print(df.info())

#describe()--it access the stastistacle data like int float only
print(df.describe())

#shape()--returns the row and col of count it is a property
print(df.shape)

#coulumns()--return columns in a list
print(df.columns)

#dtype--returns the datatypes
print(df.dtypes)

#dataselection--like slicing 