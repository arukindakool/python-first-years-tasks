
# Arunima Sudhir

# Initializing Variables
Guests = 0
Boerewors = 0
leftovers = 0

# Input
Boerewors = int(input("Enter the total number of boerewors pieces:"))
Guests = int(input("Enter the number of guests:"))

# Processing
leftovers = Boerewors % Guests

# Output
print("Pieces of boerewors left:" + str(leftovers))
