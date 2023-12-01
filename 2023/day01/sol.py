import re, sys
words = "one two three four five six seven eight nine".split()
total = 0
for line in sys.stdin:
    ds = re.findall(r"\d", line)
    if ds:
        total += int(ds[0] + ds[-1])
print(total)
