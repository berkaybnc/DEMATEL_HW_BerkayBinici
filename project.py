import numpy as np

# Criteria names
criteria = ['Price', 'Quality', 'Delivery']

# A Matrix (Direct Relation Matrix)
A = np.array([[0.0, 3.0, 2.0], [1.0, 0.0, 2.0], [0.0, 2.0, 0.0]], dtype=float)
print(A)

# Row/column sums and normalization coefficient s
row_sums = A.sum(axis=1)
col_sums = A.sum(axis=0)

# s is coefficient used to calculate X matrix (normalized matrix)
s = 1 / max(row_sums.max(), col_sums.max())
print(s)

# X Matrix (normalized direct relation matrix)
X = s * A
print(X)

# I is identity matrix
I = np.eye(A.shape[0])
print(I)

# T Matrix (total relation matrix)
T = X @ np.linalg.inv(I - X)

# D and R values
D = T.sum(axis=1)  # row totals (dispatching power)
R = T.sum(axis=0)  # column totals (receiving power)

print("results based on Critera for D-R:")
for i in range(len(criteria)):
    print(f"{criteria[i]} -> D: {D[i]:.3f}, R: {R[i]:.3f}, D-R: {(D[i]-R[i]):.3f}")

print("results based on Critera for D+R:")
for i in range(len(criteria)):
    print(f"{criteria[i]} -> D: {D[i]:.3f}, R: {R[i]:.3f}, D+R: {(D[i]+R[i]):.3f}")
