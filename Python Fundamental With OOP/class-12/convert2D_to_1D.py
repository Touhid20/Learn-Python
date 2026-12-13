two_d_list = [[1,2,3],[4,5,6],[7,8,9]]

one_d_list = [values for row in two_d_list for values in row ]

print(one_d_list)