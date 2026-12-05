# Question 10: Smart Door Lock
# Problem Statement:
# A smart lock on the computer lab door stays locked after hours. Write a Python
# program that asks the user to enter the 4-digit door code (as an integer) and the
# current hour in 24-hour format (as an integer). The door must stay locked if the
# code is not equal to 4567 OR the hour is 18 or later. If either condition is met,
# print "Door Stays Locked". Otherwise, print "Door Unlocked: Welcome".
# Hint: use the operator != for "not equal to".

code = int(input("Enter 4-digit door code: "))
hour = int(input("Enter current hour (24-hour format): "))

if code != 4567 or hour >= 18:
    print("Door Stays Locked")
else:
    print("Door Unlocked: Welcome")