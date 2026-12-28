import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt


def inspect_data(df):
    #testing the data and checking the columns and rows and types and missing values
    print("First 5 rows of the dataset:")
    print (df.head())
    print("Shape of the dataset:" )
    print(df.shape)
    print("Data types of the columns:")
    print(df.dtypes)
    print("Missing values in the dataset:")
    print(df.isnull().sum())
    print("Duplicate rows:", df.duplicated().sum())
    return df


def clean_data(df):
    time_cols = ["Main Story", "Main + Extras", "Completionist", "All Styles"]
    for col in time_cols:
        # converting the time columns to numeric values and coercing errors to NaN
        df[col] = pd.to_numeric(df[col], errors="coerce")
    #i dropped this two columns because they include 99% missing values 
    df = df.drop(columns=["Co-Op", "Vs."])
    #i dropped the rows that dont have titles because i couldnt use games without titles
    df = df.dropna(subset=["title", "Main Story"])
    # i filled the missing values because i want to keep the rows and not lose data just for the name of edition or the type
    df["Type"] = df["Type"].fillna("Base Game")
    text_cols = ["Developers", "Publishers", "Playable On", "Genres", "NA", "EU", "JP"]
    for col in text_cols:
        df[col] = df[col].fillna("Unknown")
    # i filled the missing values with meadian not mean because the data is skewed and the median is more robust to outliers
    for col in ["Main + Extras", "Completionist", "All Styles"]:
        df[col] = df[col].fillna(df[col].median())
    # testing the data after cleaning and checking the columns and rows and types and missing values
    print("\n Shape After Cleaning Data:")
    print(df.shape)
    print("\n Missing Values After Cleaning Data:")
    print(df.isna().sum())
    df = df.reset_index(drop=True)
    os.makedirs("results", exist_ok=True)
    df.to_csv("results/cleaned_games.csv", index=False)
    return df


def pandas_analysis(df):
    print("\n Selection with loc (by label/name) ")
    print(df.loc[0:4, ["title", "Main Story", "Completionist", "Type"]])
    print("\n Selection with iloc (by integer position) ")
    print(df.iloc[0:5, 1:5])
    long_games = df[(df["Main Story"] > 20) & (df["Completionist"] > 50)]
    print(f"\n Long Games (Main Story > 20h AND Completionist > 50h): {len(long_games)} games ")
    print(long_games[["title", "Main Story", "Completionist"]].head(5))
    df["Extra_Hours"] = df["Completionist"] - df["Main Story"]
    print("\nNew Column (Extra_Hours) Sample")
    print(df[["title", "Main Story", "Completionist", "Extra_Hours"]].head(5))
    top_5 = df.sort_values(by="Main Story", ascending=False)[["title", "Main Story", "Type"]].head(5)
    print("\n Top 5 Longest Main Story Games ")
    print(top_5)
    print("\n Stats Grouped by Game Type ")
    type_stats = df.groupby("Type")["Main Story"].agg(["count", "mean", "median"])
    print(type_stats.round(2))
    os.makedirs("results", exist_ok=True)
    type_stats.round(2).to_csv("results/summary.csv")
    return df


def numpy_analysis(df):
    main_story = df["Main Story"].to_numpy()
    np_mean = main_story.mean()
    np_std = main_story.std()
    np_max = main_story.max()
    max_idx = main_story.argmax()
    print("\n NumPy Stats (Main Story)")
    print(f"Mean: {np_mean:.2f} hours")
    print(f"Std (NumPy, ddof=0): {np_std:.4f}")
    print(f"Std (Pandas, ddof=1): {df['Main Story'].std():.4f}")
    print(f"Max: {np_max:.2f} hours at index {max_idx} -> {df.loc[max_idx, 'title']}")
    length_label = np.where(main_story > 20, "Long", "Short/Medium")
    long_count = np.sum(length_label == "Long")
    print(f"\n Threshold Labeling (np.where, > 20h) ")
    print(f"Long games: {long_count} | Short/Medium games: {len(length_label) - long_count}")
    normalized_story = (main_story - np_mean) / np_std
    df["Main_Story_Zscore"] = normalized_story
    print(df[["title", "Main Story", "Main_Story_Zscore"]].head(5))
    print("\n Normalized Main Story (first 5 values) ")
    print(np.round(normalized_story[:5], 3))
    print(f"Normalized mean: {normalized_story.mean():.4f} | std: {normalized_story.std():.4f}")

def create_pie_chart(df):
    main = df["Main Story"].to_numpy()
    counts = [
        np.sum(main <= 5),
        np.sum((main > 5) & (main <= 10)),
        np.sum((main > 10) & (main <= 20)),
        np.sum(main > 20),
    ]
    labels = ["Short (<=5h)", "Medium (5-10h)", "Long (10-20h)", "Very Long (>20h)"]
    colors = ["#4C9F70", "#3B82F6", "#F59E0B", "#EF4444"]

    plt.pie(counts, labels=labels, colors=colors, autopct="%1.1f%%",
            startangle=90, wedgeprops={"width": 0.45, "edgecolor": "white"})
    plt.title(f"Main Story Length ({len(df)} games, avg {main.mean():.1f}h)")
    plt.savefig("results/playtime_pie_chart.png", bbox_inches="tight")
    plt.close()

df = pd.read_csv("data/all-games.csv")
df = inspect_data(df)
df = clean_data(df)
df = pandas_analysis(df)
numpy_analysis(df)
create_pie_chart(df)