import matplotlib.pyplot as plt
import numpy as np

criteria = ["Price", "Quality", "Delivery"]

# Put your computed values here (example values)
D = np.array([2.256, 1.442, 0.977])
R = np.array([0.628, 2.140, 1.907])

D_minus_R = D - R
D_plus_R = D + R

plt.figure(figsize=(8,6))
plt.axvline(0, linestyle='--')
plt.axhline(np.mean(D_plus_R), linestyle='--')

plt.scatter(D_minus_R, D_plus_R)

for i, crt in enumerate(criteria):
    plt.text(D_minus_R[i] + 0.02, D_plus_R[i] + 0.02, crt)

plt.xlabel("D - R (Cause / Effect)")
plt.ylabel("D + R (Total Importance)")
plt.title("DEMATEL Reason-Result Diagram")

plt.grid(True)
plt.show()
