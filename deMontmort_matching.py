import math
import random

n = int(input("Enter a number: "))
elements = list(range(1, n + 1))
print(elements)

calc_prob = 0

for i in range(1, n + 1):
    calc_prob += pow(-1, i + 1) * math.comb(n, i) / ((math.factorial(n)) / math.factorial(n - i))

print("Calculated probability:", calc_prob)

trials = int(input("Enter the number of trials: "))
successes = 0
for _ in range(trials):
    shuffled = elements[:]
    random.shuffle(shuffled)
    if any(shuffled[i] == elements[i] for i in range(n)):
        successes += 1

print("Number of successes:", successes)
print("-----------------")
print("Calculated probability:", calc_prob)
print("-----------------")
print("Experiment probability result:", successes / trials)
