#{house_number: [solar_generation(in KWh), units_consumed(in KWh)]}
houses = {1: [50,200],
         2: [30,450],
         3: [100,550]
}
net_electricity_usage = 0
highest_consumer = -1
highest_usage = 0
for key,house in houses.items():
    net_electricity_usage += house[-1]
    if highest_usage < house[-1]:
        highest_usage = house[-1]
        highest_consumer = key
print("Net Electricity Usage: ",net_electricity_usage," (in kwh)")
print("Highest Consumer is: ",highest_consumer," with usage of ", highest_usage , "(in kwh)")
