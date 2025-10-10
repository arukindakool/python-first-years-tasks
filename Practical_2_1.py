

# Arunima Sudhir

# Initializing variables
Watts = 0
Hours = 0
EnergyConsumption = 0

# Processing the watts and hours
Watts = int(input("Enter the appliance power in watts (W): "))
Hours = int(input("Enter the duration the appliance is used in hours:"))

# calculating kWh
kWh =(Watts * Hours) / 1000

# Output
print("Energy Consumtion:" + str(kWh))
