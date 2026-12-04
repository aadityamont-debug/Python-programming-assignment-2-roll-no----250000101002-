# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 2 | Question 43: Table 1 to 10 using nested loops
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

for i in range(1, 11):
    for j in range(1, 11):
        print(f"{i * j:4}", end="")
    print()
