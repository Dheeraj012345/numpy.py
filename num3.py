#                     Reshape in array
import numpy as np

# a = np.array([1, 2, 3, 4, 5, 6])

#  print(a)
#  print(a.shape)

# # # Reshape the array to 2 rows and 3 columns

# b = a.reshape(2, 3)
# print(b)
# print(b.shape)


#                      1D----------->3D

# a = np.array([1, 2, 3, 4, 5, 6, 7, 8])
# b = a.reshape(2, 2, 2)
# print(b)

#    #               1D------------->4D
# a=np.arange(24)
# print(a)
# b=a.reshape(2,3,2,2)
# print(b)
# print(b.ndim)




#  #  zeros(),ones()arange(),random(),ect
import numpy as np
a = np.zeros(5)
print(a)

# 2D array of zeros
b = np.zeros((2, 3))
print(b)
# 3D array of zeros
c=np.zeros((2,2,2))
print(c)

#     ones()function
d = np.ones((5))
print(d)# this is use for the one in the array
d1=np.ones((2,3))
print(d1)

# arange() function
e = np.arange(10)
print(e)# this is use for the range in the array

e1= np.arange(1, 10 )
print(e1)

# random() function
f = np.random.rand(3, 2)
print(f)# this is use for the random number in the array every time the output is change

# random.randint() function
g = np.random.randint(1, 100,5)
print(g)# this is use for the random number in the array every time the output is change and the numbervwwq