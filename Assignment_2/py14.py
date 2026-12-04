# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 2 | Question 14: Divisible by both 3 and 5
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

n = int(input("Enter a number: "))
if n % 3 == 0 and n % 5 == 0:
    print(n, "is divisible by both 3 and 5")
else:
    print(n, "is not divisible by both 3 and 5")
