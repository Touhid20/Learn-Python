#  Example of 2D list
# -----------------------

demo_2D_list = [[1,2,3],[4,5,6,0],[7,8,9]]

# print(len(demo_2D_list))
# print(demo_2D_list[2][2])

# Iterate 2D list
# for row in range(len(demo_2D_list)):
#     for col in range(len(demo_2D_list[row])):
#         print(demo_2D_list[row][col],end=" ")
#     print()

for row in demo_2D_list:
    for col in row:
        print(col,end=" ")
    print()   
