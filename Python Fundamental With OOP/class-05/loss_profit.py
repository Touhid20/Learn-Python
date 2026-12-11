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

# Assignment-1, problem-03
# ---------------------------------------------------
print()
print()
print("Display the selling price before discount per pound")
print("---------------------------------------------------")

selling_price_before_discount_bf = 780
selling_price_before_discount_vc = 600
selling_price_before_discount_rv = 800
selling_price_before_discount_ls = 650
selling_price_before_discount_cc = 660

print("Black forest cake selling price before discount: ",selling_price_before_discount_bf)
print("Vanilla cake selling price before discount: ",selling_price_before_discount_vc)
print("Red velvet cake selling price before discount: ",selling_price_before_discount_rv)
print("Lemon sponges cake selling price before discount: ",selling_price_before_discount_ls)
print("Chocklet cake selling price before discount: ",selling_price_before_discount_cc)

# Assignment-1, problem-04
# ---------------------------------------------------
print()
print()
print("Display the selling price after discount per pound")
print("---------------------------------------------------")

discount_price_for_bf = selling_price_before_discount_bf -(selling_price_before_discount_bf * 5) / 100 
discount_price_for_vc = selling_price_before_discount_vc - (selling_price_before_discount_vc * 5) / 100
discount_price_for_rv = selling_price_before_discount_rv - (selling_price_before_discount_rv * 5) / 100
discount_price_for_ls = selling_price_before_discount_ls - (selling_price_before_discount_ls * 7) / 100
discount_price_for_cc = selling_price_before_discount_cc - (selling_price_before_discount_cc * 7) / 100

print("Black forest cake selling price after discount: "    ,discount_price_for_bf)
print("Vanilla cake selling price after discount: "         ,discount_price_for_vc)
print("Red velvet cake selling after before discount: "     ,discount_price_for_rv)
print("Lemon sponges cake selling after before discount: "  ,discount_price_for_ls)
print("Chocklet cake selling price after discount: "        ,discount_price_for_cc)

# Assignment-1, problem-05
# ---------------------------------------------------
print()
print()
print("Display total profit after sell per pound")
print("---------------------------------------------------")

after_selling_total_profit_for_bf = discount_price_for_bf - total_inventory_cost_bf
after_selling_total_profit_for_vc = discount_price_for_vc - total_inventory_cost_vc
after_selling_total_profit_for_rv = discount_price_for_rv - total_inventory_cost_rv
after_selling_total_profit_for_ls = discount_price_for_ls - total_inventory_cost_ls
after_selling_total_profit_for_cc = discount_price_for_cc - total_inventory_cost_cc

print("Black forest total profit: "          ,after_selling_total_profit_for_bf)
print("Vanilla cake toal profit: "           ,after_selling_total_profit_for_vc)
print("Red velvet cake total profit: "       ,after_selling_total_profit_for_rv)
print("Lemon sponges cake total profit: "    ,after_selling_total_profit_for_ls)
print("Chocklet cake total profit: "         ,after_selling_total_profit_for_cc)

# Assignment-1, problem-06
# ---------------------------------------------------
print()
print()
print("Display total profit/loss after sell per pound in percetance")
print("---------------------------------------------------")

calculate_total_profit_in_percentage_for_bf = (after_selling_total_profit_for_bf / total_inventory_cost_bf) * 100
calculate_total_profit_in_percentage_for_vc = (after_selling_total_profit_for_vc / total_inventory_cost_vc) * 100
calculate_total_profit_in_percentage_for_rv = (after_selling_total_profit_for_rv / total_inventory_cost_rv) * 100
calculate_total_profit_in_percentage_for_ls = (after_selling_total_profit_for_ls / total_inventory_cost_ls) * 100
calculate_total_profit_in_percentage_for_cc = (after_selling_total_profit_for_cc / total_inventory_cost_cc) * 100

print(f"Total profit in percentage for Black forest cake: {calculate_total_profit_in_percentage_for_bf:.2f}%")
print(f"Total profit in percentage for Vanilla cake: {calculate_total_profit_in_percentage_for_vc:.2f}%")
print(f"Total profit in percentage for Red velvet cake: {calculate_total_profit_in_percentage_for_rv:.2f}%")
print(f"Total profit in percentage for Lemon sponges cake: {calculate_total_profit_in_percentage_for_ls:.2f}%")
print(f"Total profit in percentage for Chocolate cake: {calculate_total_profit_in_percentage_for_cc:.2f}%")

