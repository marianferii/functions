revenue = 500000
fixed_costs = 350000

def profit(revenue : float, fixed_costs : float |int, tax_rate = 18):
    profit = ((revenue - fixed_costs) - (revenue - fixed_costs)*tax_rate/100)
    if revenue < fixed_costs:
        profit = (revenue - fixed_costs)
    return profit

data = [[15000, 10000], [10000,7000], [30000,40000], [50000,70000]]

for month in data:
    print(profit(month[0], month[1]), (profit(month[0], month[1], 20)))

