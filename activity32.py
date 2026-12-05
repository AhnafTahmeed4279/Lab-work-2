
# Question 9: Vending Machine Note Checker
# Problem Statement:
# A snack vending machine only accepts 10 Taka and 20 Taka notes. Write a Python
# program that asks the customer to enter the value of the note inserted (as an
# integer). The note is accepted if its value is 10 OR 20. If either condition is
# met, print "Note Accepted". Otherwise, print "Note Rejected: Use 10 or 20 Taka".

note = int(input("Enter value of the note: "))

if note == 10 or note == 20:
    print("Note Accepted")
else:
    print("Note Rejected: Use 10 or 20 Taka")
