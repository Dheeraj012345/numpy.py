# filtering and conditions in python
import numpy as np
a = np.array([10, 20, 30, 40, 50, 60, 70])
# print(a[a > 50])#the output will be [60 70] because these are the elements in the array that are greater than 50
# print(a[a<60])
# print(a[a == 30])#this will return the elements in the array that are equal to 30
# print(a[a != 30])#this will return the elements in the array that are not equal to 30print(a[(a > 30) & (a < 60)])#the output will be [40 50] because these are the elements in the array that are greater than 30 and less than 60

# multipule conditions can be applied using logical operators like & (and), | (or), and ~ (not). For example, we can filter the array to get elements that are either greater than 30 or less than 60 using the | operator. Similarly, we can use the ~ operator to get elements that are not equal to a certain value.
# &=and
print(a[(a > 30) & (a < 60)])  # Elements greater than 30 or less than 60
# or=|
print(a[(a < 20) | (a > 60)])  # Elements less than 20 or greater than 60


#                         real world example
marks = np.array([35, 78, 45, 90, 22, 67, 55])
print(marks[marks > 50])
print(marks[marks > 40])
print(marks[marks >= 40])

#           these all are the importnat opretor 
# >   greater than
# <   less than
# >=  greater than or equal
# <=  less than or equal
# ==  equal
# !=  not equal
# &   AND
# |   OR