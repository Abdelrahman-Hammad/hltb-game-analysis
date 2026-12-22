import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df=pd.read_csv("data/all-games.csv")
#إختبار البيانات ومعرفة الأعمدة والصفوف والأنواع والقيم المفقودة
#print("First 5 rows of the dataset:")
#print (df.head())
#print("Shape of the dataset:" )
#print(df.shape)
#print("Data types of the columns:")
#print(df.dtypes)
#print("Missing values in the dataset:")
#print(df.isnull().sum())
#بدنا نحول الأعمدة اللي فيها أوقات اللعب لأرقام عشان نقدر نعمل عليها تحليلات
time_cols = ["Main Story", "Main + Extras", "Completionist", "All Styles"]
for col in time_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")
#حذف الأعمدة اللي مش محتاجينها
df = df.drop(columns=["Co-Op", "Vs."])    

df = df.dropna(subset=["title", "Main Story"])
df["Type"] = df["Type"].fillna("Base Game")
text_cols = ["Developers", "Publishers", "Playable On", "Genres", "NA", "EU", "JP"]
for col in text_cols:
    df[col] = df[col].fillna("Unknown")

for col in ["Main + Extras", "Completionist", "All Styles"]:
    df[col] = df[col].fillna(df[col].median())    
# إختبار البيانات بعد التنظيف ومعرفة الأعمدة والصفوف والأنواع والقيم المفقودة
#print("\n Shape After Cleaning Data:")
#print(df.shape)
#print("\n Missing Values After Cleaning Data:")
#print(df.isna().sum())
df = df.reset_index(drop=True)
print("\n Selection with loc (by label/name) ")
print(df.loc[0:4, ["title", "Main Story", "Completionist", "Type"]])
print("\n Selection with iloc (by integer position) ")
print(df.iloc[0:5, 1:5])
long_games = df[(df["Main Story"] > 20) & (df["Completionist"] > 50)]
print(f"\n Long Games (Main Story > 20h AND Completionist > 50h): {len(long_games)} games ")
print(long_games[["title", "Main Story", "Completionist"]].head(5))
print("\n Top 5 Longest Main Story Games ")
top_5 = df.sort_values(by="Main Story", ascending=False)[["title", "Main Story", "Type"]].head(5)
print(top_5)
print("\n Stats Grouped by Game Type ")
type_stats = df.groupby("Type")["Main Story"].agg(["count", "mean", "median"])
print(type_stats.round(2))