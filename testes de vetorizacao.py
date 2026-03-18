import numpy as np

x = np.array([1 , 2, 3, 4, 5, 6, 7])

y = x[x%2==0].size

print(y)
