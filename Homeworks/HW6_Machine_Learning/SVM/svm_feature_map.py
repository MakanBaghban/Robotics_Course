import numpy as np
import matplotlib.pyplot as plt
from sklearn.svm import SVC

x = np.array([-9,-8,-7, -5,-3, -1,0,1, 3,5, 7,8,9])
y = np.array([1,1,1, -1,-1, 1,1,1, -1,-1, 1,1,1])

def phi(x):
    return np.array([np.cos(np.pi / 4 * x), np.sin(np.pi / 4 * x)]).T

transformed_data = phi(x)

plt.scatter(transformed_data[:, 0], transformed_data[:, 1], c=y, cmap='bwr')
plt.xlabel('cos(π/4 * x)')
plt.ylabel('sin(π/4 * x)')
plt.title('Transformed Data')
plt.vlines(x=[np.cos(np.pi / 4 * 5), np.cos(np.pi / 4 * 7)], ymin=[-0.8, -0.8], ymax=[0.8, 0.8], colors='teal', ls='--', lw=2)
plt.vlines(x=0, ymin=-0.8, ymax=0.8, colors='orange', lw=2)
plt.show()
