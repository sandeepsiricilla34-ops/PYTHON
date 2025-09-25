#numpy
import array
a=array.array('i',[1,2,3])
b=array.array('i',[4,5,6])
result=array.array('i',[a[i]+b[i] for i in range(len(a))])
print(result)

#2
import numpy as np
a=np.array([1,2,3])
b=np.array([4,5,6])
result=a+b
print(result)

#3 a basic array information
arr=np.array([1,2,3,4,5])
print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.dtype)