# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 2 | Question 26: Voting eligibility
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

age = int(input("Enter your age: "))
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote. Wait", 18 - age, "more year(s)")
