import pandas as pd
import numpy as np

df = pd.DataFrame({
    'name': ['John', 'Sara', 'Mike', 'Lisa', 'Tom', 'Anna'],
    'age': [25, 30, np.nan, 28, 35, np.nan],
    'city': ['NYC', 'LA', 'NYC', np.nan, 'LA', 'NYC'],
    'salary': [50000, 60000, 55000, np.nan, 70000, 52000]
})

print(df)

# print(df.nunique())
#
print(df['city'].dtypes)
df['city']=df['city'].astype('category')
# print(df['city'].dtypes)
#
# print(df.isnull().sum())

df['age']=df['age'].fillna(df['age'].mean())
df['city']=df['city'].fillna(df['city'].mode()[0])

print(df.dtypes)
