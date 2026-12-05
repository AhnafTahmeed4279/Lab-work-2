# Question 6: Online Quiz Retake
# Problem Statement:
# An online learning portal lets students retake a quiz under certain rules. Write a
# Python program that asks the student to enter their quiz score out of 100 (as an
# integer) and the number of attempts already used (as an integer). A retake is
# allowed only if the score is below 40 AND fewer than 3 attempts have been used.
# If both conditions are met, print "Retake Allowed". Otherwise, print
# "No More Retakes".

score = int(input("Enter quiz score out of 100: "))
attempts = int(input("Enter attempts already used: "))

if score < 40 and attempts < 3:
    print("Retake Allowed")
else:
    print("No More Retakes")