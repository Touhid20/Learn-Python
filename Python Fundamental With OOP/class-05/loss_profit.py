# Display cake flavor
cake_1 = "bf"
cake_2 = "vc"
cake_3 = "rv"
cake_4 = "ls"
cake_5 = "cc"

print("Here is the name of all cakes: ", cake_1, cake_2, cake_3, cake_4, cake_5)

# raw material cost for per pound
mat_cost_bf = 180
mat_cost_vc = 150
mat_cost_rv = 220
mat_cost_ls = 165
mat_cost_cc = 170

# trensportation cost for per pound
trans_cost = 150

mat_trans_cost_bf = 180 + trans_cost
mat_trans_cost_vc = 150 + trans_cost
mat_trans_cost_rv = 220 + trans_cost
mat_trans_cost_ls = 165 + trans_cost
mat_trans_cost_cc = 170 + trans_cost


# trensportation cost for per pound
utilit_cost_bf = (mat_trans_cost_bf * 3)/100
# print("utility cost for black forest",utilit_cost_bf)
utilit_cost_vc = (mat_trans_cost_vc * 3)/100
utilit_cost_rv = (mat_trans_cost_rv * 3)/100
utilit_cost_ls = (mat_trans_cost_ls * 3)/100
utilit_cost_cc = (mat_trans_cost_cc *3 )/100

# space cost for per pound
space_cost = 50

# stuff cost for per pound  
stuff_cost = 60

# Total cost calculation
total_inventory_cost_bf = mat_trans_cost_bf + utilit_cost_bf + space_cost + stuff_cost   
total_inventory_cost_vc = mat_trans_cost_vc + utilit_cost_vc + space_cost + stuff_cost 
total_inventory_cost_rv = mat_trans_cost_rv + utilit_cost_rv + space_cost + stuff_cost 
total_inventory_cost_ls = mat_trans_cost_ls + utilit_cost_ls + space_cost + stuff_cost 
total_inventory_cost_cc = mat_trans_cost_cc + utilit_cost_cc + space_cost + stuff_cost 

print("Total inventory cost for black forest: ",total_inventory_cost_bf)
print("Total inventory cost for vanilla: ",total_inventory_cost_vc)
print("Total inventory cost for red velvet: ",total_inventory_cost_rv)
print("Total inventory cost for lemon sponges cake: ",total_inventory_cost_ls)
print("Total inventory cost for black chocklet cake: ",total_inventory_cost_cc)


