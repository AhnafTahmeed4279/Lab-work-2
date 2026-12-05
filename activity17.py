moisture=int(input("Enter the moisture content of the soil moisture percentage (0-100): "))
temperature=float(input("Enter the temperature in Celsius: "))
if moisture<30 and temperature>25.0:
    print("Action:Turn Sprinklers ON")
else:
    print("Action:Keep Sprinklers OFF")