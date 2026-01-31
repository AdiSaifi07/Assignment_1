def power(x, y):
    return x ** y

pairs = [[5,2], [3,-1], [4,3], [2,0]]

poweredNumber = []

for x, y in pairs:
    if y < 0:
        continue
    poweredNumber.append(power(x, y))

print(poweredNumber)