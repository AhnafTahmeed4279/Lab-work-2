#Problem 3: The Submarine Depth Warning

#A deep-sea research submarine has a hull that can only handle pressure up to a certain limit. Write a Python program that asks the captain to enter the submarine's current depth in meters (as an integer). If the submarine dives deeper than 400 meters, the hull is at risk and the computer must print "WARNING: Ascend Immediately". Otherwise, print "Depth Safe".

#• Test inputs to trace: 250, 400, 401, 550Problem 3: The Submarine Depth Warning

#A deep-sea research submarine has a hull that can only handle pressure up to a certain limit. Write a Python program that asks the captain to enter the submarine's current depth in meters (as an integer). If the submarine dives deeper than 400 meters, the hull is at risk and the computer must print "WARNING: Ascend Immediately". Otherwise, print "Depth Safe".

#• Test inputs to trace: 250, 400, 401, 550




depth=int(input("Enter the submarine's current depth in meters: "))
if depth>400:
    print("WARNING: Ascend Immediately")
else:
    print("Depth Safe")