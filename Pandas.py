import pandas as pd


s = pd.Series([10, 20, 30])
print(s)


data = {
    "Name": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L"],
    "Marks": [90, 80, 70, 60, 50, 40, 30, 20, 10, 100, 110, 120]
}
df = pd.DataFrame(data)
print(df)


# df = pd.read_csv("data.csv")


print(df.head())   # first 5 rows
print(df.tail())   # last 5 rows
print(df.info())   # structure
print(df.describe()) # statistics


print(df["Marks"])        # column
print(df.loc[0])          # row by index
print(df.iloc[1:3])       # slicing


df.dropna(inplace=True)   # remove missing values
df.fillna(0, inplace=True) # replace missing values


df["Grade"] = ["A", "B", "A", "B", "A", "B", "A", "B", "A", "B", "A", "B"]   # new column
print(df)
df["Marks"] = df["Marks"] + 5  # update values
print(df["Marks"])

print(df[df["Marks"] > 80])


print(df.sort_values(by="Marks", ascending=False))