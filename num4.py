# ## sum(),min(),max(),len(),mean()
# #  #    sum()=sum of all the elements in the array
# import numpy as np
# # a = np.array([10, 20, 30, 40, 50])
# # print(np.sum(a))

# # #    min()=minimum value in the array
# # print(np.min(a))

# # #           max()=maximum value in the array
# # print(np.max(a))
# # #           len()=length of the array
# # print(len(a))
# # #           mean()=mean value of the array
# # print(np.mean(a))

# # real example of these functions
# marks = np.array([65, 72, 89, 54, 91, 78])
# print(np.sum(marks))     # Total marks
# print(np.min(marks))     # Lowest marks
# print(np.max(marks))     # Highest marks
# print(np.mean(marks))    # Average marks
# # and one important thinks about the these functions is that they can be used on multi-dimensional arrays as well. For example, if we have a 2D array of marks for multiple students, we can use these functions to calculate the total, minimum, maximum, and average marks for each student or for the entire class.



# #                                axis
# # this use in 2D array to calculate the sum, min, max, mean along a specific axis. In a 2D array, axis=0 refers to the columns and axis=1 refers to the rows.
# import numpy as np

# a = np.array([
#     [10, 20, 30],
#     [40, 50, 60],
#     [70, 80, 90]
# ])
# print(np.sum(a, axis=0))  # Sum along columns
# print(np.sum(a, axis=1))  # Sum along rows
# print(np.min(a,axis=0))  # Minimum along columns
# print(np.min(a,axis=1))  # Minimum along rows
# print(np.max(a,axis=0))  # Maximum along columns
# print(np.max(a,axis=1))  # Maximum along rows
# print(np.mean(a,axis=0))  # Mean along columns
# print(np.mean(a,axis=1))  # Mean along rows
# # the real use of the functions with axis in a 2D array can be seen in the following example, where we have a 2D array of marks for multiple students in different subjects. We can use these functions to calculate the total, minimum, maximum, and average marks for each student or for each subject.
# #           Math English Science
# # Student 1  80    70      90
# # Student 2  60    75      85
# # Student 3  90    88      95
# # print(np.sum(student, axis=1))  # Total marks for each student
import numpy as np

marks = np.array([
    [45, 60, 75],
    [80, 35, 90],
    [55, 70, 40],
    [95, 65, 85]
])
print(np.sum(marks))
print(np.mean(marks))
print(np.min(marks))
print(np.max(marks))
print(np.sum(marks,axis=1))
print(np.mean(marks,axis=0))
print(marks[marks>50])
print(marks[marks%2==0])
print(marks.reshape(2,2,3))
print(marks.shape)