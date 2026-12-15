import pandas as pd
data = {
    "duration" :[2.5,0.4,1.8],
    "packets" : [20,500,15],
    "bytes" : [1500,45000,900],
    "label" : ["benign","ddos","benign"]
}
df=pd.DataFrame(data)
print("DataFrame : ",df)
print("Shape : ",df.shape)
print("Head : ",df.head(1))
print("Tail : ",df.tail(1))
print("Columns : ",df.columns)
print("Describe : ",df.describe())
print("Information : ",df.info())
print(df.isnull())
print(df.isnull().sum())
print(df.isnull().sum().sum())
print(df["label"].value_counts())