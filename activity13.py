#Problem 4: The E-Sports Tournament Qualifier

#An online gaming platform automatically checks if a player qualifies for the weekend finals. Write a Python program that asks the player to enter their total match wins (as an integer) and their average accuracy percentage (as a float). To qualify, a player must have at least 15 wins AND an accuracy higher than 65.5 percent. If both requirements are met, print "Result: Qualified for Finals". Otherwise, print "Result: Eliminated".

wins=int(input("Total match wins: "))
accuracy=float(input("Average accuracy percentage: "))
if wins >=15 and accuracy > 65.5:
    print("Result: Qualified for Finals")
else:
    print("Result: Eliminated")