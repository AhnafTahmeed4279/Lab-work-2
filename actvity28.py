
# Question 5: Lift Overload Sensor
# Problem Statement:
# A building lift refuses to move when it is overloaded. Write a Python program that
# asks the user to enter the number of people inside (as an integer) and the total
# weight in kg (as a float). The lift is overloaded if there are more than 8 people
# OR the total weight is above 630.0 kg. If either condition is met, print
# "Overload: Please Step Out". Otherwise, print "Doors Closing".

people = int(input("Enter number of people: "))
weight = float(input("Enter total weight in kg: "))

if people > 8 or weight > 630.0:
    print("Overload: Please Step Out")
else:
    print("Doors Closing")