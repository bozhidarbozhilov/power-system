import math

given_demand = 480
target_year = 1999
start_year = 1984
growth_rate = 0.034

exponent = growth_rate * (target_year - start_year)
target_demand = given_demand * math.pow(math.e, exponent)

print(round(target_demand, 4))