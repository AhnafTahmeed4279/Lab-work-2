
#Problem 5: The Zoo Polar Bear Exhibit Cooler

#A zoo keeps its polar bear habitat chilled using an automated cooling system. Write a Python program that asks the zookeeper to enter the water temperature in Celsius (as a float) and the number of visitors inside the viewing tunnel (as an integer). The extra cooling fans must switch on if the water temperature rises above 8.0 degrees OR there are 50 or more visitors crowding the tunnel. If either happens, print "System: Extra Cooling ON". Otherwise, print "System: Normal Mode".

temperature=float(input("Water temperature in Celsius of decimals: "))
visitors=int(input("Number of visitors inside the viewing tunnel: "))
if temperature > 8.0 or visitors >= 50:
    print("System: Extra Cooling ON")
else:
    print("System: Normal Mode")