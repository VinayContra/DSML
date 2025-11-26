import math

points={
    "P1":[0.1,0.6],
    "P2":[0.15,0.71],
    "P3":[0.08,0.9],
    "P4":[0.16,0.85],
    "P5":[0.2,0.3],
    "P6":[0.25,0.5],
    "P7":[0.24,0.1],
    "P8":[0.3,0.2]
}

m1=points["P1"]
m2=points["P8"]

def distance(a,b):
    return math.sqrt((a[0]-b[0])**2+(a[1]-b[1])**2)

C1=[]
C2=[]


for name,p in points.items():
    d1=distance(p,m1)
    d2=distance(p,m2)

    if d1<d2:
        C1.append(name)
    else:
        C2.append(name)

print("Cluster 1",C1)
print("Cluster 2",C2)

if "P6" in C1:
    print("Belongs to C1")
else:
    print("Belongs to C2")

print(len(C2))

def compute_mean(C):
    x=sum(points[p][0] for p in C)/len(C)
    y=sum(points[p][1] for p in C)/len(C)
    return [x,y]

new_m1=compute_mean(C1)
new_m2=compute_mean(C2)

print(new_m1)
print(new_m2)





