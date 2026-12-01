f = open("/Users/jq22/Desktop/advent of code 2026/day1/input.txt", "r")
line = f.readline().strip()
dict = {}
while line:
    if line in dict:
        dict[line] += 1
    else:
        dict[line] = 1
    line = f.readline().strip()

value1st = 0
value2nd = 0
value3rd = 0
amount1st = 0
amount2nd = 0
amount3rd = 0

for x, y in dict.items():
    print(x, y)
    if y > amount1st:
        value1st = x
        amount1st = y
    elif y > amount2nd:
        value2nd = x
        amount2nd = y
    elif y > amount3rd:
        value3rd = x
        amount3rd = y

print (value3rd, value2nd, value1st)
output = int(value3rd) * int(value2nd) * int(value1st)
print (output)