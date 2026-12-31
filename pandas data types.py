import pandas as pd
#data = {
  #"name": ["Emil", "Tobias", "Linus", "Lene"],
  #"age": ["32", "28", "45", "39"],
  #"duration": [60, 45, 30, 60],
 # "calories": [409.1, 282.4, 195.1, 374.0]
#}
df=pd.read_csv("data.csv")
#df=pd.DataFrame(data)
print(df.dtypes)
#df["age"]=df["age"].astype(int)
#print(df["age"].sum())
#ages= pd.Series(["32","28","unknown","39"])
#print(pd.to_numeric(ages, errors="coerce"))