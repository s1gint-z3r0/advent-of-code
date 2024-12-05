import re, sys
data = sys.stdin.read()
print(sum(int(a) * int(b) for a, b in re.findall(r"mul\((\d+),(\d+)\)", data)))
