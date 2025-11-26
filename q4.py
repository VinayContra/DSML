from math import log2
from collections import Counter
import pandas as pd

# Load data
df = pd.read_csv("Cosmeticshop.csv")
print(df)
data = df.to_dict(orient="records")


def entropy(values):
    total = len(values)
    counts = Counter(values)
    ent = 0.0
    for c in counts.values():
        p = c / total
        ent -= p * log2(p)
    return ent


def info_gain(dataset, attribute, target="Buys"):
    total = len(dataset)
    base_entropy = entropy([row[target] for row in dataset])

    groups = {}
    for row in dataset:
        key = row[attribute]
        groups.setdefault(key, []).append(row)

    weighted_entropy = 0.0
    for val, subset in groups.items():
        w = len(subset) / total
        ent = entropy([row[target] for row in subset])
        weighted_entropy += w * ent
    return base_entropy - weighted_entropy


# def build_tree(dataset, attributes):
#     # Get all target values
#     targets = [row["Buys"] for row in dataset]
#
#     # Base case 1: All same class
#     if len(set(targets)) == 1:
#         return targets[0]
#
#     # Base case 2: No more attributes
#     if len(attributes) == 0:
#         return Counter(targets).most_common(1)[0][0]
#
#     # Find best attribute
#     best_attr = max(attributes, key=lambda a: info_gain(dataset, a))
#
#     # Create tree node
#     tree = {best_attr: {}}
#
#     # Group data by best attribute
#     groups = {}
#     for row in dataset:
#         val = row[best_attr]
#         groups.setdefault(val, []).append(row)
#
#     # Recursively build subtrees
#     remaining_attrs = [a for a in attributes if a != best_attr]
#
#     for value, subset in groups.items():
#         tree[best_attr][value] = build_tree(subset, remaining_attrs)
#
#     return tree



attrs = ["Gender", "Age", "Income", "Student", "Prev"]
gains={}
for attr in attrs:
    ig = info_gain(data, attr)
    gains[attr]=ig



print(f"Entropy(Buys) = {entropy(df['Buys'])}")
print(max(gains,key=gains.get))

# Build decision tree
# tree = build_tree(data, attrs)
# print(tree)
# print(f"\nROOT NODE: {list(tree.keys())[0]}")