
# Question 4: Football Team Trials
# Problem Statement:
# The school football coach selects players for the under-14 trials. Write a Python
# program that asks the coach to enter the player's age in years (as an integer) and
# their 100-metre sprint time in seconds (as a float). A player is selected only if
# the age is between 11 and 13 (both inclusive) AND the sprint time is less than
# 14.5 seconds. If the conditions are met, print "Selected for Trials".
# Otherwise, print "Not Selected This Year".

age = int(input("Enter player's age: "))
time = float(input("Enter 100m sprint time in seconds: "))

if age >= 11 and age <= 13 and time < 14.5:
    print("Selected for Trials")
else:
    print("Not Selected This Year")