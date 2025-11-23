item1 = 50
item2 = 30
item3 = 20

budget = 120

# حساب التكلفة
total_cost = item1 + item2 + item3

# حساب الفرق
difference = budget - total_cost

# لو الفرق موجب → داخل الميزانية
# لو الفرق سالب → فوق الميزانية
# هنستخدم True/False كأرقام (0 أو 1)
msg = ["You exceeded the budget.", "You are within the budget."][difference >= 0]

print("Total cost =", total_cost)
print(msg)
print("Difference =", abs(difference))
