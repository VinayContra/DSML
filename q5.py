import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier

df=pd.read_csv("Q5.csv")

label_encoders={}

for col in df.columns:
    le=LabelEncoder()
    df[col]=le.fit_transform(df[col])
    label_encoders[col]=le

X=df.drop("Buys",axis=1)
y=df["Buys"]

model=DecisionTreeClassifier(criterion="entropy",random_state=42)

model.fit(X,y)

test=pd.DataFrame({
    "Age":["Young"],
    "Income":["Low"],
    "Gender":["Female"],
    "MaritalStatus":["Married"]
})

for col in test.columns:
    test[col]=label_encoders[col].transform(test[col])

prediction=model.predict(test)

if prediction[0]==1:
    print("Buys")
else:
    print("No Buys")

