import pandas as pd
df = pd.read_csv("qrup3_telebeler.csv", encoding="utf-8")

print("Ölçü (sətir, sütun):", df.shape)
print("\nSütun tipləri:\n", df.dtypes)
print("\nBoş dəyərlər:\n", df.isna().sum())
print("\nTəkrar sətirlərin sayı:", df.duplicated().sum())
print("\nStatistika:\n", df.describe())
print("\nQruplar:", df["qrup"].unique())
