# indexing and slicing
import numpy as np
#        #             indexing 
# a = np.array([
#     [10, 20, 30],
#     [40, 50, 60],
#     [70, 80, 90]
# ])
# print(a[1, 2])  # Output: 60
# print(a[0, 1])  # Output: 20
# print(a[1,:])  # Output: [40 50 60]
# print(a[:,2])  # Output: [30 60 90]
# print(a[0,:])  # Output: [10 20 30]
# print(a[:,:])  

#           #             slicing

# a = np.array([
#     [10, 20, 30],
#     [40, 50, 60],
#     [70, 80, 90]
# ])
# print(a[0:2, 0:2])#0:2=rows 0:2=columns
# print(a[0:3,1:3])#0:3=rows 1:3=columns


#         #                    numpy array operations


# a = np.array([
#     [10, 20, 30],
#     [40, 50, 60],
#     [70, 80, 90]
#  ])

# print(a+10)
# print(a-10)
# print(a*10)
# print(a/10)

# b=np.array([
#     [10, 20, 30],
#     [40, 50, 60],
#     [70, 80, 90]
# ])
# print(b)
# print(a+b)



#       #      shape & dimension of array
import numpy as np

a = np.array([
    [10, 20, 30],
    [40, 50, 60]
])
print(a.ndim) #demension of arrya 
print(a.shape)# shape of the array= 2=rows 3=columns
print(a.size)#total number of elements in the array


