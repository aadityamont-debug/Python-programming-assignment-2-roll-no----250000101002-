# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 2 | Question 48: else clause of for loop
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

for i in range(1, 6):
    print(i)
else:
    print("for loop completed without break")
for i in range(1, 6):
    if i == 3:
        break
else:
    print("This will not print because of break")
