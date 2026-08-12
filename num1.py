# introduction of arrays in python

import numpy as np
# marks=np.array([90,85,74,33,23])
# print(marks)
# print(marks[0])#these all the indexes of the array
# print(marks[3])
# print(marks[2])


# #                             1D array=the array go only one site 


# import numpy as np
# marks1=np.array([90,85,74,33,23])
# print(marks1)
# print(marks1[0])#these all the indexes of the array
# print(marks1[3])
# print(marks1[2])
# print(len(marks1))#length of the array

# print(marks1.ndim)#dimension of array
# print(marks1.shape)#shape of the array=total number of elements in the array


# #                    2D array=the array go two site

# marks2=np.array([[90,85,66], 
                #  [74,33,23], 
                #  [23,10,5]])
# print(marks2)
# print(marks2[0,0])#these all the indexes of the array
# print(marks2[1,2])# 1=row 2=column 
# print(marks2.ndim)#dimension of array
# print(marks2.shape)#shape of the array=total number of elements in the array


#             # 3D array=the array go three site

marks3=np.array([[[1,2,3], 
                   [4,5,6]], 
                  [[7,8,9], 
                   [10,11,12]]])
# print(marks3)
# print(marks3[0,0,0])#these all the indexes of the array
# print(marks3[1,1,2])
# print(marks3[1,0,1])
# print(marks3.ndim)#dimension of array
print(marks3.shape)#shape of the array=total number of elements in the array 2=table 2=rows 3=columns


#   # 4D array=the array go four site
marks4=np.array([[[[1,2,3], 
                   [4,5,6]],
                    [[7,8,9], 
                     [10,11,12]]],
                     [[ [13,14,15], 
                       [16,17,18]],
                      [[19,20,21], 
                       [22,23,24]]]])
print(marks4)
print(marks4[0,0,0,0])#these all the indexes of
print(marks4[1,1,1,2])# 1=table 2=row 3=column 4=depth
print(marks4.ndim)#dimension of array
print(marks4.shape)#shape of the array=total number of elements in the array


