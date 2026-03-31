# 5. For Loop

import random

# Dice
rolls = [random.randint(1,6) for _ in range(20)]
print("6 count:", rolls.count(6))
print("1 count:", rolls.count(1))

two_six = 0
for i in range(len(rolls)-1):
    if rolls[i] == 6 and rolls[i+1] == 6:
        two_six += 1
print("Two six in row:", two_six)

# Jumping jacks
total = 0
while total < 100:
    total += 10
    ans = input("Are you tired? (yes/no): ")
    if ans.lower() in ['yes','y']:
        break
    print("Remaining:", 100-total)

print("Completed:", total)
