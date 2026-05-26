import numpy as np 

a=np.array([[1], [2], [3]])
b=np.array([[1], [2], [3]])

waights=np.random.rand(1)
bias=np.random.rand(1)

for epoch in range(1000000):

    k =a*waights+bias
    error=b-k

    waights+=0.001*np.mean(error)
    bias+=0.001*np.mean(error)

print(a*waights+bias)
