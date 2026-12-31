import pandas as pd

data = {
  "name": ["Emil", "Tobias", "Linus", "Lene"],
  "age": [32, 28, 45, 39],
  "duration": [60, 45, 30, 60],
  "calories": [409, 282, 195, 374]
}

df = pd.DataFrame(data)
def level(mintues):
    if mintues>=60:
        return"long"
    return "shorts"
#df["level"]=df["duration"].apply(level)
df["initial"]=df["name"].apply(lambda x: x[0])
print(df)