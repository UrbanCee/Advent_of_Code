with open("inputs/day01.txt") as fp:
    input=[int(s) for s in fp.readlines()]

counts = [(i,input.count(i)) for i in set(input)]
counts.sort(key=lambda x: x[1],reverse=True)

print("Task1 =",counts[0][0]*counts[1][0]*counts[2][0])
counts.sort(key=lambda x: x[1])
print("Task2 =",counts[0][0]*counts[1][0]*counts[2][0])


