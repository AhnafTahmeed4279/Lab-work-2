# Question 2: Vaccine Fridge Alarm
# Problem Statement:
# A clinic stores vaccines in a fridge that must stay between 2.0 and 8.0 degrees
# Celsius. Write a Python program that asks the nurse to enter the fridge temperature
# (as a float). The alarm must sound if the temperature is below 2.0 OR above 8.0.
# If either condition is met, print "Alarm: Fridge Temperature Out of Range".
# Otherwise, print "Fridge Temperature Normal".

temp = float(input("Enter fridge temperature: "))

if temp < 2.0 or temp > 8.0:
    print("Alarm: Fridge Temperature Out of Range")
else:
    print("Fridge Temperature Normal")