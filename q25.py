import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler,LabelEncoder

df = pd.DataFrame({
    'name': ['John', 'Sara', 'Mike', 'Lisa', 'Tom', 'Sara', np.nan],
    'age': [25, 30, np.nan, 28, 35, 30, 40],
    'city': ['NYC', 'LA', 'NYC', np.nan, 'LA', 'LA', 'NYC'],
    'salary': [50000, 60000, np.nan, 55000, 70000, 60000, 65000]
})

# print(df)

# print(df.isnull().sum())
print(df.dtypes)


df['age']=df['age'].fillna(df['age'].mean())
#
df['city']=df['city'].fillna(df['city'].mode()[0])

df['salary']=df['salary'].fillna(df['salary'].median())
df['name']=df['name'].fillna("Unknown")
#
df=df.drop_duplicates()  # rows ko hatana
#
df['salary']=df['salary'].astype('int32')

print(df)

le=LabelEncoder()
df['name_encoded']=le.fit_transform(df['name'])
df['city_encoded']=le.fit_transform(df['city'])

scaler=MinMaxScaler()
df[['age_scaled','salary_scaled']]=scaler.fit_transform(df[['age','salary']])



print(df)
print(df.dtypes)


