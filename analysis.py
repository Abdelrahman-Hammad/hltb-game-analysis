import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df=pd.read_csv("data/all-games.csv")
print("First 5 rows of the dataset:")
print (df.head())
print("Shape of the dataset:" )
print(df.shape)
print("Data types of the columns:")
print(df.dtypes)
print("Missing values in the dataset:")
print(df.isnull().sum())