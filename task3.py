# def analyse_branches(goal, *data):
#     suma=sum(data)
#     good = 0
#     for i in data:
#         if i > goal:
#             good += 1
#     return [good, suma]
#
# print(analyse_branches(50000, 45000, 52000, 60000))

def apply_discount(discount=0.1, price):
    return price - (price * discount)

print(apply_discount(1000))