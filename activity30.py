# Question 7: Storm Day Closure
# Problem Statement:
# The school decides whether to close because of bad weather. Write a Python program
# that asks the principal to enter the expected rainfall in millimetres (as a float)
# and the wind speed in km/h (as an integer). The school closes if the rainfall is
# above 100.0 mm OR the wind speed is 80 km/h or more. If either condition is met,
# print "School Closed: Stay Home". Otherwise, print "School Open as Usual".

rain = float(input("Enter expected rainfall in mm: "))
wind = int(input("Enter wind speed in km/h: "))

if rain > 100.0 or wind >= 80:
    print("School Closed: Stay Home")
else:
    print("School Open as Usual")
