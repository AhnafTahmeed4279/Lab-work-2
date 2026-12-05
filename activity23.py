vehicle_speed=float(input("Enter the vehicle speed in km/h: "))
vehicle_weight=int(input("Enter the vehicle weight in kg: "))
if vehicle_speed>110.0 or vehicle_weight>3500:
    print("Traffic Control:ISSUE FINE")
else:
    print("Traffic Control:CLEAR TO PASS")
    