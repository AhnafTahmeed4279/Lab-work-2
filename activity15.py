# # 
# Problem: The Smart Aquarium Heater

# A marine biology lab uses an automated heater to keep a tropical coral tank at the right temperature. Write a Python program that asks the scientist to enter the current water temperature in Celsius (as a float).

# • If the temperature drops below 24.0 degrees, the water is too cold, so print "Action: Turn Heater ON".

# • Otherwise, if the temperature is between 24.0 and 27.0 degrees (inclusive), the water is ideal, so print "Action: Temperature Optimal".

# • Otherwise (above 27.0 degrees), the water is too warm, so print "Action: Turn Cooler ON".

# • Test inputs to trace: 22.5, 24.0, 26.8, 27.0, 29.1


water_temp=float(input("Current water temperature in Celsius as decimals: "))
if water_temp < 24.0:
    print("Action:Turn Heater ON")
elif 24.0<=water_temp<=27.0:
    print("Action: Temperature Optimal")
else:
    print("Action: Turn Cooler ON")
    
