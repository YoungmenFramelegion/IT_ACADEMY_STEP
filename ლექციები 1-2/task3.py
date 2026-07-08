# the user enters the number of meters
meters = float(input("Enter the number of meters: "))

# convert meters to other units
centimeters = meters * 100 
decimeters = meters * 10
milimeters = meters * 1000
miles = meters * 0.000621371

# print the results
print(f"{meters} meters is equal to:")
print(f"{centimeters} centimeters")
print(f"{decimeters} decimeters")
print(f"{milimeters} millimeters")
print(f"{miles} miles") 