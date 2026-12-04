# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 2 | Question 23: Greatest of two numbers
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
if a > b:
    print(a, "is greater")
elif b > a:
    print(b, "is greater")
else:
    print("Both are equal")
