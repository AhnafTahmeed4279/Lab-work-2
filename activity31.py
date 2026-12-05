# Question 8: Rooftop Water Pump
# Problem Statement:
# An automatic controller switches on the water pump for a rooftop tank. Write a
# Python program that asks the caretaker to enter the water level in the tank as a
# percentage (as an integer) and the supply voltage (as a float). The pump runs only
# if the water level is below 20 percent AND the voltage is at least 200.0 volts.
# If both conditions are met, print "Pump ON: Filling Tank". Otherwise, print
# "Pump OFF".

level = int(input("Enter water level percentage: "))
voltage = float(input("Enter supply voltage: "))

if level < 20 and voltage >= 200.0:
    print("Pump ON: Filling Tank")
else:
    print("Pump OFF")

