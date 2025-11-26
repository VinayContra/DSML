import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("Housing.csv")

print("\n Std")
print(df.std(numeric_only=True))

print("\n Var")
print(df.var(numeric_only=True))


# nums=df.select_dtypes(include=['int64','float64']).columns
#
#
# for col in nums:
#     plt.figure()
#     plt.hist(df[col].dropna(),bins=20)
#     plt.title(f"Histogram of {col}")
#     plt.xlabel(col)
#     plt.ylabel("Freq")
#     plt.show()


# nums=df.select_dtypes(include=['int64','float64']).columns
#
# for col in nums:
#     plt.figure()
#     plt.hist(df[col].dropna(),bins=20)
#     plt.title(f"Histogram of {col}")
#     plt.xlabel(col)
#     plt.ylabel("Freq")
#     plt.show()
#





