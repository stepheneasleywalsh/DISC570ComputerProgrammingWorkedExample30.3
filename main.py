U = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}
A = {2, 5, 8, 11}
B = {2, 4, 8, 10, 12}
C = {2, 3, 5, 7, 11, 13}

print(A.intersection(B))
print(A.union(B))
print(C.difference(B))
print(U.difference(A))
print(U.difference(A))
print(A.intersection(C))
print(A.intersection(B).intersection(C))
print(U.difference(B.union(C)))
print(A.intersection(U.difference(B.union(C))))
print(A.union(B).union(C))