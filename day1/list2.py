f = open("/Users/jq22/Desktop/advent of code 2026/day1/input.txt", "r")
line = f.readline().strip()
dict = {}
amount = 0
while line:
    if line in dict:
        dict[line] += 1
    else:
        dict[line] = 1
    line = f.readline().strip()
    amount += 1

value1st = 0
value2nd = 0
value3rd = 0
amount1st = amount
amount2nd = amount
amount3rd = amount

for x, y in dict.items():

    if y < amount1st:

        value3rd, amount3rd = value2nd, amount2nd
        value2nd, amount2nd = value1st, amount1st
        value1st, amount1st = x, y
    elif y < amount2nd:

        value3rd, amount3rd = value2nd, amount2nd
        value2nd, amount2nd = x, y
    elif y < amount3rd:
        value3rd, amount3rd = x, y

print (value3rd, value2nd, value1st)
print (amount3rd, amount2nd, amount1st)
output = int(value3rd) * int(value2nd) * int(value1st)
print (output)