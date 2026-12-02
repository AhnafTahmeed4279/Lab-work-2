#Problem 1: The Bakery Packaging Calculator
#A local bakery sells cupcakes in boxes of 6. Write a Python program that asks the baker to enter the number of boxes ordered (as an integer) and the price of a single cupcake (as a float). The program should calculate the total number of cupcakes needed and the final bill amount, then print both values clearly.
#• Test inputs to trace: (4, 50.0), (10, 35.5), (2, 60.0)
boxes=int(input("Enter the number of boxes ordered: "))
price=float(input("Enter the price of a single cupcake: "))
total_cupcakes = boxes*6
total_bill = total_cupcakes*price
print("Total number of cupcakes needed:", total_cupcakes)
print("Final bill amount: ", total_bill)


