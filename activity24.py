# Question 1: Library Book Renewal
# The school library system decides whether a borrowed book can be renewed online.
# Write a Python program that asks the student to enter the number of times the book
# has already been renewed (as an integer) and the number of days left before it is
# due (as an integer). The renewal is approved only if the book has been renewed fewer
# than 2 times AND there are 3 or fewer days left. If both conditions are met, print
# "Renewal Approved". Otherwise, print "Renewal Not Allowed".

renewed = int(input("Enter number of times renewed: "))
days = int(input("Enter days left before due: "))

if renewed < 2 and days <= 3:
    print("Renewal Approved")
else:
    print("Renewal Not Allowed")