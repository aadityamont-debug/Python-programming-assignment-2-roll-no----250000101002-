# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 2 | Question 13: Number between 10 and 100
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

n = int(input("Enter a number: "))
if n > 10 and n < 100:
    print(n, "lies between 10 and 100")
else:
    print(n, "does not lie between 10 and 100")
