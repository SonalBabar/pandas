import pandas as pd
# data=[10,20,30,40]
# s=pd.Series(data,
#             index=["HTML","Java","Python","Css"])
# print(s)
data={
    "name":["Sonal","Anushka","Priya","Shweta","Neha","Pooja","Anuja","Tanvi"],
    "Age":[22,28,23,24,22,33,18,19],
    "city":["Solapur","Pune","Satara","Sangali","Mumbai","Pune","Solapur","Delhi"],
    "Salary":[30000,40000,50000,60000,30000,40000,50000,50000]
}
df=pd.DataFrame(data)
#print(df.head())               #prints starting 5 values default
#print(df.head(2))              #prints particular values
#print(df.tail())               #prints last 5 values default
#print(df.tail(2))              #prints particular values
#print(df.shape)                #prints rows and column values
#print(df.columns)              #prints column names
#print(df.info())               #prints dataframe information
#print(df.describe())           #describes statistical summary of numerical values 
#print(df.size)                 #display total no of elements
#print(df.dtypes)               #data types of wholw object/dictionary
