import pandas as pd
data= {
  "name": ["Emil", "Tobias", "Linus", "Lene"],
  "age": [32, 28, 45, 39],
  "duration": [60, 45, 30, 60],
  "calories": [409, 282, 195, 374]
}
df=pd.DataFrame(data)
#df=df.set_index("name")
#print(df.loc["Lene"])
#df=df.reset_index()
#print(df)
df=df[df["age"]>30]
df=df.reset_index(drop=True)
print(df)