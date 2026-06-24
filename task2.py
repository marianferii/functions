amount = 1000
rate = 41.5
fee_percentage = 0.02

def USD_to_UAH(amount : float, rate : float, fee_percentage : float = 0):
    return amount*rate*(1-fee_percentage/100)

def UAH_to_USD(amount : float, rate : float, fee_percentage : float = 0):
    return amount/rate*(1-fee_percentage/100)

print(UAH_to_USD(1000, 42))
print(USD_to_UAH(50, 44.5,10))
