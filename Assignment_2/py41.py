# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 2 | Question 41: Star pattern
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

for i in range(1, 6):
    for j in range(i):
        print("*", end="")
    print()
