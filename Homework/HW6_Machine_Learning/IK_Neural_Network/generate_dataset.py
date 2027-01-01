import numpy as np
import pandas as pd

L1, L2, L3 = 1.0, 1.0, 1.0
data = []
theta1_vals = np.linspace(-np.pi, np.pi, 20)
theta2_vals = np.linspace(-np.pi, np.pi, 20)
theta3_vals = np.linspace(-np.pi, np.pi, 20)

for theta1 in theta1_vals:
    for theta2 in theta2_vals:
        for theta3 in theta3_vals:
            x = L1 * np.cos(theta1) + L2 * np.cos(theta1 + theta2) + L3 * np.cos(theta1 + theta2 + theta3)
            y = L1 * np.sin(theta1) + L2 * np.sin(theta1 + theta2) + L3 * np.sin(theta1 + theta2 + theta3)
            phi = theta1 + theta2 + theta3
            data.append([x, y, phi, theta1, theta2, theta3])

df = pd.DataFrame(data, columns=['x', 'y', 'phi', 'theta1', 'theta2', 'theta3'])
df.to_csv('dataset.csv', index=False)
