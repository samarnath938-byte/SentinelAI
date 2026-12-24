import pandas as pd
df = pd.read_csv("../dataset/PhiUSIIL_Phishing_URL_Dataset.csv")
print("Dataset shape:", df.shape)
print("\nNumeric columns:")
print(df.select_dtypes(include="number").columns.tolist())
print("\nMissing values:")
print(df.isnull().sum().sum())
print("\nLabel distribution:")
print(df["label"].value_counts())