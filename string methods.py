import pandas as pd

data = {
  "name": [" Emil", "TOBIAS ", "linus", "Lene"],
  "sport": ["Run", "run", "Swim", "Bike"],
  "time": ["60 min", "45 min", "30 min", "60 min"]
}
df=pd.DataFrame(data)
#print(df["name"].str.lower())
#print(df["name"].str.title())
#print(df["name"].str.upper())
#print(df["name"].str.strip())
#df["name"]=df["name"].str.strip().str.title()
#print(df)
print(df[df["sport"].str.contains("run")])
print(df[df["sport"].str.contains("Swim")])
x=df["sport"].str.contains("run", case=False)
print(df[x])
print("#"*50)
print(df["time"].str.replace("min","ssss"))
print(df["time"].str.replace("min",""))
mint=df["time"].str.replace("min","")
df["time"]=mint.astype(int)
print(df["time"].sum())
print(df["name"].str.len())