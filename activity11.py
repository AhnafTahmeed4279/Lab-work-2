total_flight_distance=int(input("Enter the total flight distance in kilometers: "))

battery_used=(total_flight_distance*3)+10
if battery_used>100:
    print("Not enough battery for the trip")
else:
    battery_left=100-battery_used
    print("Battery used: ",battery_used      , " Battery left: " , battery_left)