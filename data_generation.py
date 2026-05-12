import random


N = 10_000
filename = "numbers.txt"
data = [random.randint(1, 100_000) for _ in range(N)]

with open(filename, 'w') as f:
    for num in data:
        f.write(str(num) + '\n')
    