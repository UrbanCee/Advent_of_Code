charMap = {c:i for i,c in enumerate("roygbv")}

with open("inputs/day02.txt") as fp:
    input=fp.read().strip()


digits = [charMap[c] for c in input]
distpos = (0,0)
for d in digits:
    distpos = (distpos[0]+(d-distpos[1])+(0 if d>distpos[1] else 6),d)

counts = [digits.count(d) for d in range(6)]

print("Task 1:",distpos[0])
print("Task 2:",sum(counts)*6-5)

