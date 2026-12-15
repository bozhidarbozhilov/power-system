import math

start_demand = 100
target_demand = 2 * 100
years_diff = 10
growth_rate = math.log(target_demand/start_demand, math.e)/years_diff
print(round(growth_rate*100,2))