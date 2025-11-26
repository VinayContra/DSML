import numpy as np
import pandas as pd
import math
from sklearn.datasets import load_iris


iris=load_iris()
df=pd.DataFrame(iris.data,columns=iris.feature_names)
X=iris.data

#or

# df = pd.read_csv("IRIS.csv")
# # Remove label column (species)
# df = df.iloc[:, :-1]
# # Convert all values to float
# df = df.astype(float)
# X = df.values


K=4
np.random.seed(10)

indices=np.random.choice(len(X),K,replace=False)
centroids=[X[i] for i in indices]

def distance(a,b):
    s=0
    for i in range(len(a)):
        s+=(a[i]-b[i])**2
    return math.sqrt(s)

for i in range(10):
    C1=[]
    C2=[]
    C3=[]
    C4=[]
    clusters=[C1,C2,C3,C4]

    for point in X:
        d1=distance(point,centroids[0])
        d2=distance(point,centroids[1])
        d3=distance(point, centroids[2])
        d4=distance(point, centroids[3])
        d=[d1,d2,d3,d4]
        nearest=d.index(min(d))
        clusters[nearest].append(point)


    for i in range(K):
        if len(clusters[i])>0:
            new_centroid=[]
            for feature in range(4):
                mean_val=sum(p[feature] for p in clusters[i])/len(clusters[i])
                new_centroid.append(mean_val)
            centroids[i]=new_centroid


for i in range(K):
    print(f"Cluster{i+1}")
    print(f"Sepal Length:{centroids[i][0]}")
    print(f"Sepal Width:{centroids[i][1]}")
    print(f"Petal Length: {centroids[i][2]:.2f} cm")
    print(f"Petal Width:  {centroids[i][3]:.2f} cm")
    print(f"Population: {len(clusters[i])}")


